"""Offline guards for Vencord selector scope; live geometry still needs testing.

These checks inspect this theme's flat CSS rules without third-party dependencies.
They do not simulate Discord's DOM or its virtualized message list.
"""

from pathlib import Path
import re
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]


def declarations(block):
    return dict(re.findall(r"([\w-]+)\s*:\s*([^;]+);", block))


def contrast(foreground, background):
    def luminance(color):
        channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        return sum((c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
                   * weight for c, weight in zip(channels, (0.2126, 0.7152, 0.0722)))
    light, dark = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


class VencordTests(unittest.TestCase):
    def setUp(self):
        css = (ROOT / "vencord.theme.css").read_text()
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        css = re.sub(r"@import\s+[^;]+;", "", css)
        self.rules = [(selector.strip(), declarations(block))
                      for selector, block in re.findall(r"([^{}]+)\{([^{}]*)\}", css)]
        self.variables = {}
        for selector, values in self.rules:
            if ":root" in [part.strip() for part in selector.split(",")]:
                self.variables.update(values)

    def test_midnight_configuration_is_on_body(self):
        expected = {
            "--font": '"IBM Plex Sans"', "--code-font": '"JetBrains Mono"',
            "--gap": "8px", "--divider-thickness": "1px", "--animations": "off",
            "--custom-chatbar": "off", "--small-user-panel": "on",
            "--custom-dms-background": "color", "--custom-window-controls": "on",
            "--radius-md": "4px",
        }
        body = {}
        for selector, values in self.rules:
            if selector == "body":
                body.update(values)
        for name, value in expected.items():
            with self.subTest(variable=name):
                self.assertEqual(body.get(name), value)
                self.assertNotIn(name, self.variables)

    def test_reaction_cleanup_preserves_pill_border(self):
        cleanup = [(selector, values) for selector, values in self.rules
                   if '[class*="reactionInner"]' in selector]
        self.assertEqual(len(cleanup), 1)
        selector, values = cleanup[0]
        self.assertIn('[class*="reactionInner"] > *', selector)
        self.assertNotRegex(selector, r'\[class\*="reactionInner"\](?!\s*>)')
        self.assertEqual(values["border"], "none !important")
        pills = [(selector, values) for selector, values in self.rules
                 if '[class^="reaction_"]' in selector]
        self.assertEqual(len(pills), 3)  # normal, hover, selected
        self.assertEqual(pills[0][1]["border"], "1px solid transparent !important")
        for selector, values in pills:
            self.assertIn('[class*=" reaction_"]', selector)
            self.assertNotEqual(values.get("border"), "none !important")
        self.assertFalse(any(':is([class*="reaction"])' in selector
                             for selector, _ in self.rules))

    def test_voice_fix_only_styles_page_surfaces(self):
        calls = [(selector, values) for selector, values in self.rules
                 if "callContainer" in selector]
        self.assertEqual(len(calls), 1)
        selector, values = calls[0]
        self.assertEqual(re.sub(r"\s+", "", selector),
                         ':is(.page__5e434,.base__5e434,.page_c48ade,.base_c48ade):has('
                         ':is(.callContainer_cb9592,.callContainer__722ff,[class*="callContainer"]))')
        self.assertEqual(set(values), {"background", "background-color",
                                       "background-image", "box-shadow"})
        self.assertEqual(values["background"], "transparent !important")

    def test_fallbacks_do_not_paint_portals_or_global_scrollers(self):
        for selector, values in self.rules:
            if "background" not in values and "background-color" not in values:
                continue
            with self.subTest(selector=selector):
                self.assertNotIn(".layer__960e4", selector)
                self.assertNotIn(".scrollerBase__99f8c", selector)
                # Guild-rail scrollers remain deliberately scoped to that rail.
                if '[class*="scrollerBase"]' in selector:
                    self.assertIn('[class*="guilds"]', selector)
                self.assertNotRegex(selector, r"(?m)^\s*\.theme-dark\s*,")

    def test_inline_code_does_not_restyle_fenced_blocks(self):
        inline = [(selector, values) for selector, values in self.rules
                  if ".inlineCode" in selector]
        self.assertEqual(len(inline), 1)
        selector, values = inline[0]
        self.assertEqual(selector.count(":not(pre *)"), 4)
        self.assertEqual(values["padding"], "0.12em 0.35em !important")
        block = [(selector, values) for selector, values in self.rules
                 if '[class*="markup"] pre code' in selector]
        self.assertEqual(len(block), 1)
        self.assertNotIn("padding", block[0][1])
        self.assertIn("background", block[0][1])
        outer = [(selector, values) for selector, values in self.rules
                 if selector.endswith('[class*="markup"] pre')]
        self.assertEqual(len(outer), 1)
        self.assertEqual(outer[0][1]["background"], "transparent !important")
        self.assertEqual(outer[0][1]["border"], "0 !important")

    def test_surface_roles_are_distinct_and_ordered(self):
        roles = ("--sv-rail", "--sv-conversation", "--sv-navigation",
                 "--sv-raised", "--sv-floating")
        colors = [self.resolve(self.variables[name]) for name in roles]
        self.assertEqual(len(set(colors)), len(roles))
        # These wine surfaces rise monotonically in every sRGB channel.
        for lower, upper in zip(colors, colors[1:]):
            for offset in (1, 3, 5):
                self.assertLess(int(lower[offset:offset + 2], 16),
                                int(upper[offset:offset + 2], 16))
        self.assertEqual(self.variables["--background-floating"], "var(--sv-floating)")
        self.assertEqual(self.variables["--chat-background"], "var(--sv-conversation)")

    def resolve(self, value):
        seen = set()
        while value.startswith("var("):
            name = value[4:-1]
            self.assertNotIn(name, seen, "cyclic color alias")
            seen.add(name)
            value = self.variables[name]
        return value

    def test_button_text_contrast_in_every_authored_state(self):
        for family, prefix in (("brand", "--button-filled-brand"),
                               ("positive", "--button-positive"),
                               ("danger", "--button-danger")):
            foreground = self.resolve(self.variables[prefix + "-text"])
            for state in ("", "-hover", "-active"):
                key = prefix + "-background" + state
                if key not in self.variables:
                    continue
                with self.subTest(button=family, state=state or "normal"):
                    self.assertGreaterEqual(contrast(foreground, self.resolve(self.variables[key])), 4.5)

    def test_current_discord_control_contrast(self):
        for family in ("primary", "secondary", "critical-primary", "critical-secondary"):
            for state in ("default", "hover", "active"):
                prefix = f"--control-{family}"
                background = self.resolve(self.variables[f"{prefix}-background-{state}"])
                for content in ("text", "icon"):
                    with self.subTest(control=family, state=state, content=content):
                        foreground = self.resolve(self.variables[f"{prefix}-{content}-{state}"])
                        self.assertGreaterEqual(contrast(foreground, background), 4.5)
        # Match Midnight's local theme specificity, not just inherited :root.
        semantics = [selector for selector, values in self.rules
                     if "--control-critical-primary-text-default" in values]
        self.assertEqual(len(semantics), 1)
        self.assertIn(".theme-dark:not(.custom-user-profile-theme)", semantics[0])
        self.assertIn("body", semantics[0])

    def test_discord_ansi_palette_matches_canonical_colors(self):
        palette = tomllib.loads((ROOT / "colors.toml").read_text())
        for index in range(16):
            with self.subTest(ansi=index):
                self.assertEqual(self.variables[f"--color{index:02d}"].lower(),
                                 palette[f"color{index}"].lower())

    def test_native_identity_and_attention_signals_survive(self):
        for selector, values in self.rules:
            with self.subTest(selector=selector):
                self.assertNotIn("username", selector)
                self.assertNotIn("appMount", selector)
                self.assertNotEqual(values.get("display"), "none !important")
                self.assertNotEqual(values.get("outline"), "none !important")
                self.assertNotIn("border-left", values)
                self.assertNotIn("text-shadow", values)
                self.assertNotIn("mix-blend-mode", values)
        focus = [values for selector, values in self.rules if ":focus-visible" in selector]
        self.assertEqual(len(focus), 1)
        self.assertEqual(focus[0]["outline"], "2px solid var(--sv-gold) !important")

    def test_button_finishing_rules_exclude_disabled_controls(self):
        rules = [(selector, values) for selector, values in self.rules
                 if ".lookFilled__201d5.colorBrand__201d5" in selector]
        self.assertEqual(len(rules), 3)
        for selector, _ in rules:
            with self.subTest(selector=selector):
                self.assertIn(":not(:disabled)", selector)
                self.assertIn(':not([aria-disabled="true"])', selector)
                self.assertIn(':not([class*="disabled"])', selector)

    def test_single_signature_and_no_ambient_glow(self):
        gradients = [value for _, values in self.rules for value in values.values()
                     if "linear-gradient(" in value]
        self.assertEqual(len(gradients), 1)
        self.assertIn("var(--sv-moon-bright)", gradients[0])
        composer = [values for selector, values in self.rules
                    if selector == ".scrollableContainer__74017"]
        self.assertEqual(len(composer), 1)
        self.assertEqual(composer[0]["background-image"], "var(--sv-seam)")
        for selector, values in self.rules:
            shadow = values.get("box-shadow", "")
            with self.subTest(selector=selector):
                self.assertTrue(not shadow or shadow.startswith("inset ")
                                or shadow in ("none", "none !important", "var(--sv-shadow-floating)"))

    def test_muted_labels_and_comments_are_readable(self):
        palette = tomllib.loads((ROOT / "colors.toml").read_text())
        muted = self.variables["--sv-text-muted"]
        self.assertEqual(muted.lower(), palette["muted"].lower())
        for name in ("--sv-bg", "--sv-panel", "--sv-panel-2", "--sv-panel-3", "--sv-void"):
            with self.subTest(surface=name):
                self.assertGreaterEqual(contrast(muted, self.variables[name]), 4.5)
        self.assertEqual(self.variables["--text-tertiary"], "var(--sv-text-muted)")
        for needle in (".membersGroup_c8ffbb", ".hljs-comment"):
            matches = [values for selector, values in self.rules if needle in selector]
            self.assertEqual(len(matches), 1)
            self.assertEqual(matches[0]["color"], "var(--sv-text-muted) !important")


if __name__ == "__main__":
    unittest.main()
