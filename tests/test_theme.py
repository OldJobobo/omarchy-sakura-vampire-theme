"""Offline theme regression checks; never apply or restart the desktop theme."""

import configparser
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]
ANSI_NAMES = ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")
RELEASE_WALLPAPERS = (
    "01-rain-on-glass.jpg",
    "02-candlelit-canal.jpg",
    "03-lantern-bridge.jpg",
    "04-neon-street-corner.jpg",
    "05-naisra-queen.jpg",
    "06-moonlit-throne.jpg",
    "07-moonlit-aristocrat.jpg",
)


def toml(name):
    return tomllib.loads((ROOT / name).read_text())


def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))


def contrast(foreground, background):
    def luminance(color):
        channels = [
            c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
            for c in hex_rgb(color)
        ]
        return sum(c * weight for c, weight in zip(channels, (0.2126, 0.7152, 0.0722)))
    light, dark = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


class ThemeTests(unittest.TestCase):
    def setUp(self):
        self.palette = toml("colors.toml")

    def test_root_toml_and_json_parse(self):
        for file in sorted(ROOT.glob("*.toml")):
            with self.subTest(file=file.name):
                tomllib.loads(file.read_text())
        for file in sorted(ROOT.glob("*.json")):
            with self.subTest(file=file.name):
                json.loads(file.read_text())

    def test_canonical_palette_aliases_and_base24(self):
        p = self.palette
        for name, index in (("background", 0), ("foreground", 7), ("muted", 8),
                            ("bright_foreground", 15)):
            self.assertEqual(p[name], p[f"color{index}"])
        for index, name in enumerate(ANSI_NAMES[1:7], 1):
            self.assertEqual(p[name], p[f"color{index}"])
            self.assertEqual(p[f"bright_{name}"], p[f"color{index + 8}"])
        self.assertNotEqual(p["red"], p["bright_red"])
        self.assertNotEqual(p["muted"], p["border"])

        base24 = dict(re.findall(
            r'^(base[0-9A-Fa-f]{2}):\s*"([0-9A-Fa-f]{6})"',
            (ROOT / "sakura-vampire-base24.yaml").read_text(),
            re.M,
        ))
        self.assertEqual(len(base24), 24)
        mapping = {
            "base00": "background", "base01": "lighter_background", "base02": "border",
            "base03": "muted", "base04": "dark_foreground", "base05": "foreground",
            "base06": "light_foreground", "base07": "bright_foreground",
            "base08": "red", "base09": "orange", "base0A": "yellow", "base0B": "green",
            "base0C": "cyan", "base0D": "blue", "base0E": "magenta", "base0F": "brown",
            "base10": "dark_background", "base11": "darker_background",
            "base12": "bright_red", "base13": "bright_yellow", "base14": "bright_green",
            "base15": "bright_cyan", "base16": "bright_blue", "base17": "bright_magenta",
        }
        for slot, key in mapping.items():
            with self.subTest(slot=slot, key=key):
                self.assertEqual("#" + base24[slot].upper(), p[key].upper())

    def test_readable_muted_text_and_red(self):
        p = self.palette
        self.assertGreaterEqual(contrast(p["muted"], p["background"]), 4.5)
        self.assertGreaterEqual(contrast(p["red"], p["background"]), 4.5)
        self.assertGreaterEqual(contrast(p["foreground"], p["background"]), 7)
        self.assertEqual(p["muted"], "#A8798B")
        self.assertEqual(p["border"], "#6A2A3B")

    def test_readable_rose_and_orchid_roles(self):
        p = self.palette
        for name in ("accent", "blue", "magenta"):
            with self.subTest(role=name):
                self.assertGreaterEqual(contrast(p[name], p["background"]), 4.5)
        self.assertEqual(p["accent"], p["blue"])
        self.assertEqual(p["selection"], p["border"])
        self.assertEqual(p["selection_background"], p["selection"])
        self.assertGreaterEqual(contrast(p["foreground"], p["selection"]), 4.5)
        self.assertGreaterEqual(contrast(p["selection_foreground"], p["selection_background"]), 7)
        self.assertGreaterEqual(contrast(p["bright_blue"], p["background"]),
                                contrast(p["blue"], p["background"]))
        self.assertGreaterEqual(contrast(p["bright_magenta"], p["background"]),
                                contrast(p["magenta"], p["background"]))

    def test_selected_text_contrast(self):
        btop = dict(re.findall(r'^theme\[(\w+)\]="(#[0-9A-Fa-f]{6})"$',
                               (ROOT / "btop.theme").read_text(), re.M))
        self.assertEqual(btop["selected_fg"], self.palette["color15"])
        self.assertGreaterEqual(contrast(btop["selected_fg"], btop["selected_bg"]), 7)

    def test_documentation_assets_and_preview(self):
        readme = (ROOT / "README.md").read_text()
        refs = re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', readme)
        for ref in refs:
            if ref.startswith(("http://", "https://", "#")):
                continue
            with self.subTest(reference=ref):
                self.assertTrue((ROOT / ref).is_file())
        self.assertIn("## Preview", readme)
        self.assertIn("palette-card.png", readme)
        self.assertIn("wallpaper-contact-sheet.jpg", readme)
        self.assertNotIn("frameshot", readme.lower())
        with (ROOT / "preview.png").open("rb") as stream:
            header = stream.read(24)
        self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", header[16:24]), (2560, 1440))
        notes = (ROOT / "docs/wallpapers.md").read_text()
        for file in (ROOT / "backgrounds").iterdir():
            self.assertIn(file.name, notes)
            self.assertIn(f"backgrounds/{file.name}", readme)
        self.assertIn("onkelj", notes)
        self.assertEqual((ROOT / ".omarchy-theme.yml").read_text(),
                         "gallery: true\ncategory: novelty\n")

    def test_wallpaper_provenance_and_renames(self):
        record = json.loads((ROOT / "docs/wallpaper-provenance.json").read_text())
        self.assertEqual(record["schema_version"], 1)
        wallpapers = record["wallpapers"]
        self.assertEqual(len(wallpapers), 16)
        included = [item["filename"] for item in wallpapers
                    if item["distribution_status"] == "included"]
        self.assertEqual(len(set(included)), len(included))
        self.assertEqual(len({item["original_filename"] for item in wallpapers}), 16)
        self.assertEqual(tuple(included), RELEASE_WALLPAPERS)
        self.assertEqual(set(included), {file.name for file in (ROOT / "backgrounds").iterdir()})
        for release_index, name in enumerate(RELEASE_WALLPAPERS, 1):
            self.assertRegex(name, rf"^{release_index:02d}-[a-z0-9-]+\.jpg$")
        self.assertEqual(record["curation"]["included_count"], 7)
        self.assertEqual(record["curation"]["archived_count"], 9)
        self.assertIsNone(record["curation"]["reserve_filename"])
        self.assertEqual([item["filename"] for item in wallpapers
                          if item["distribution_status"] == "reserve"], [])
        notes = (ROOT / "docs/wallpapers.md").read_text()
        for item in wallpapers:
            with self.subTest(wallpaper=item["filename"]):
                self.assertRegex(item["filename"], r"^\d{2}-[a-z0-9-]+\.jpg$")
                self.assertIn(item["distribution_status"], ("included", "archived", "reserve"))
                directory = "backgrounds" if item["distribution_status"] == "included" else ".wallpaper-archive"
                self.assertEqual(item["path"], f"{directory}/{item['filename']}")
                file = ROOT / item["path"]
                if item["distribution_status"] == "included":
                    self.assertTrue(file.is_file())
                else:
                    self.assertFalse((ROOT / "backgrounds" / item["filename"]).exists())
                if file.exists():
                    self.assertEqual(file.stat().st_size, item["bytes"])
                    self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(), item["sha256"])
                self.assertIn(item["original_filename"], notes)
                self.assertIn(item["original_filename"], item["historical_filenames"])
                self.assertFalse((ROOT / "backgrounds" / item["original_filename"]).exists())
                if item["wallhaven"]:
                    self.assertIn(item["wallhaven"]["page_url"], item["source_urls"])
                    self.assertTrue(item["wallhaven"]["uploader"])
                if item["creator"]:
                    self.assertTrue(item["creator"]["evidence"])
                    self.assertIn(item["creator"]["name"], notes)
                if item.get("original_variant"):
                    original = item["original_variant"]
                    self.assertEqual(original["sha256"], item["modification"]["source_sha256"])
                    self.assertNotEqual(original["sha256"], item["sha256"])
                    backup = ROOT / original["path"]
                    if backup.exists():
                        self.assertEqual(backup.stat().st_size, original["bytes"])
                        self.assertEqual(hashlib.sha256(backup.read_bytes()).hexdigest(), original["sha256"])

    def test_omarchy_git_install_staging_and_templates(self):
        """Use native staging functions and templates in a throwaway HOME."""
        omarchy = Path(os.environ.get("OMARCHY_PATH", "/usr/share/omarchy"))
        setter = omarchy / "bin/omarchy-theme-set"
        templates = omarchy / "bin/omarchy-theme-set-templates"
        if not setter.is_file() or not templates.is_file():
            self.skipTest("native Omarchy staging/template commands unavailable")
        source = setter.read_text()
        names = ("is_denied_installed_file", "stage_installed_colors_from_alacritty",
                 "stage_installed_dir", "theme_came_from_a_repo", "stage_installed_theme")
        functions = []
        for name in names:
            match = re.search(r"^" + name + r"\(\) \{\n.*?^\}\n", source, re.M | re.S)
            self.assertIsNotNone(match, f"native function missing: {name}")
            functions.append(match[0])
        denied = re.search(r"^INSTALLED_THEME_DENIED=\([^\n]+\)$", source, re.M)
        self.assertIsNotNone(denied)
        scratch = ROOT / ".verification"
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="install-parity-", dir=scratch) as directory:
            home = Path(directory)
            stage = home / ".local/state/omarchy/current/next-theme"
            stage.mkdir(parents=True)
            environment = dict(os.environ, HOME=str(home), TMPDIR=str(home),
                               OMARCHY_PATH=str(omarchy), SOURCE=str(ROOT),
                               NEXT_THEME_PATH=str(stage),
                               PATH=f"{omarchy / 'bin'}:/usr/bin:/bin")
            script = "set -euo pipefail\n" + denied[0] + "\nIGNORED_THEME_FILES=()\n"
            script += "\n".join(functions)
            script += '\ntheme_came_from_a_repo "$SOURCE"\nstage_installed_theme "$SOURCE"\n'
            subprocess.run(["bash", "-c", script], env=environment, check=True,
                           capture_output=True, text=True)
            for file in ("hyprland.lua", "gum_env.lua", "neovim.lua", "alacritty.toml",
                         "foot.ini", "ghostty.conf", "kitty.conf"):
                self.assertFalse((stage / file).exists(), file)
            for file in ("colors.toml", "shell.toml", "btop.theme"):
                self.assertEqual((stage / file).read_bytes(), (ROOT / file).read_bytes())
            self.assertEqual(sorted(file.name for file in (stage / "backgrounds").iterdir()),
                             list(RELEASE_WALLPAPERS))
            self.assertFalse((stage / ".wallpaper-archive").exists())
            self.assertFalse((stage / ".verification").exists())
            self.assertFalse((stage / ".git").exists())
            subprocess.run(["bash", str(templates)], env=environment, check=True,
                           capture_output=True, text=True)
            for file in ("hyprland.lua", "gum_env.lua", "neovim.lua", "alacritty.toml",
                         "foot.ini", "ghostty.conf", "kitty.conf"):
                self.assertTrue((stage / file).is_file(), file)
                self.assertNotIn("{{", (stage / file).read_text(), file)
            self.assertEqual((stage / "shell.toml").read_bytes(), (ROOT / "shell.toml").read_bytes())
            generated = tomllib.loads((stage / "alacritty.toml").read_text())["colors"]
            for index, name in enumerate(ANSI_NAMES):
                self.assertEqual(generated["normal"][name], self.palette[f"color{index}"])
                self.assertEqual(generated["bright"][name], self.palette[f"color{index + 8}"])
            foot = configparser.ConfigParser()
            foot.read(stage / "foot.ini")
            kitty = dict(re.findall(r"^(color\d+)\s+(#[0-9A-Fa-f]{6})$",
                                    (stage / "kitty.conf").read_text(), re.M))
            ghostty = dict(re.findall(r"^palette\s*=\s*(\d+)=(#[0-9A-Fa-f]{6})$",
                                      (stage / "ghostty.conf").read_text(), re.M))
            for index in range(16):
                expected = self.palette[f"color{index}"].lower()
                foot_key = f"regular{index}" if index < 8 else f"bright{index - 8}"
                self.assertEqual("#" + foot["colors-dark"][foot_key].lower(), expected)
                self.assertEqual(kitty[f"color{index}"].lower(), expected)
                self.assertEqual(ghostty[str(index)].lower(), expected)


if __name__ == "__main__":
    unittest.main()
