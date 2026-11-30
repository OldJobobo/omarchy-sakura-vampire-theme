# Omarchy Sakura Vampire Theme

Wine-black lacquer, blood-red highlights, and pale blossom-ivory text. Rose and bruised orchid carry the gothic accents, while tarnished moon-cyan and candle gold keep the night-city wallpapers from turning into a flat wall of red.

## Preview

![Sakura Vampire desktop preview — Neovim, btop, ANSI swatches, terminal status, and Rain on Glass wallpaper](preview.png)

*Captured on Omarchy 4 using `backgrounds/01-rain-on-glass.jpg`. Window layout and applications are for preview only; the theme does not change your window layout.*

## Palette

![Sakura Vampire Base24 palette card — all 24 slots across wine lacquer, rose, orchid, moon-cyan, and candle gold](palette-card.png)

`colors.toml` is the canonical runtime palette, mirrored in `sakura-vampire-base24.yaml`. Readable muted text uses `#A8798B` (≥ 4.5:1 on `#16060C`), while dark plum `#6A2A3B` stays on decorative borders. Lacquer rose (`#E04B72`) and bruised orchid (`#BA6492`) both clear 4.5:1 against the base background, and every bright ANSI slot lifts clearly above its normal pair.

## Install

For **Omarchy 4.5+**, install directly from GitHub:

```bash
omarchy theme install https://github.com/OldJobobo/omarchy-sakura-vampire-theme
```

Switch to it later with:

```bash
omarchy theme set sakura-vampire
```

## Wallpapers

![Sakura Vampire wallpaper contact sheet — seven curated gothic and rainy night-city wallpapers](wallpaper-contact-sheet.jpg)

Seven optimized wallpapers in `backgrounds/` totaling 14.39 MiB, numbered `01`–`07` with `01-rain-on-glass.jpg` as default. Full provenance and historical archive records are in [docs/wallpapers.md](docs/wallpapers.md).

| File | Title | Resolution | Credit / Source |
| :--- | :--- | :--- | :--- |
| `backgrounds/01-rain-on-glass.jpg` | Rain on Glass *(default)* | 6144 × 3456 | Unresolved (suspected Unsplash, unconfirmed) |
| `backgrounds/02-candlelit-canal.jpg` | Candlelit Canal | 3199 × 2133 | Unresolved (Venice canal; suspected Unsplash, unconfirmed) |
| `backgrounds/03-lantern-bridge.jpg` | Lantern Bridge | 5120 × 3783 | Photographer unresolved · [Wallhaven `3qq88d`](https://wallhaven.cc/w/3qq88d) (uploader `mxdp1`) |
| `backgrounds/04-neon-street-corner.jpg` | Neon Street Corner | 5824 × 3264 | `onkelj` (embedded EXIF/XMP; AI-assisted) · [Wallhaven `5gjlp9`](https://wallhaven.cc/w/5gjlp9) |
| `backgrounds/05-naisra-queen.jpg` | Naisra Queen | 3840 × 2160 | **Leandre TEKO**, *REALMS: Naisra The aparted Queen* ([ArtStation](https://djasko.artstation.com/projects/GvxDmQ)) · [Wallhaven `6lw2ll`](https://wallhaven.cc/w/6lw2ll) |
| `backgrounds/06-moonlit-throne.jpg` | Moonlit Throne | 4516 × 2540 | ***V Rising*** (Stunlock Studios; related base key art by [Johan Wahlbäck](https://buckster.artstation.com/projects/B1BVZz), variant artist unconfirmed) · [Wallhaven `vqo1wp`](https://wallhaven.cc/w/vqo1wp) |
| `backgrounds/07-moonlit-aristocrat.jpg` | Moonlit Aristocrat | 3837 × 2160 | **OldJobobo** (original artwork and Sakura Vampire color grade) |

## What's Included

- **Authored Omarchy shell (`shell.toml`):** Deep obsidian bar (`#090206`), plum popup/menu/launcher cards (`#2A0D1A`), rose-to-cyan gradient borders, and separate hover (`#F05C7A`), keyboard focus (`#E0B15C`), and frost-cyan selected (`#A9E1DA`) states.
- **Authored Hyprland styling (`hyprland.lua`):** 6px corners, four-stop rose-to-cyan active borders, translucent lacquer windows (`0.88`/`0.76`) with 3-pass blur, and dark plum shadows.
- **Midnight-derived Discord theme (`vencord.theme.css`):** Wine-black reading surfaces, plum panels, rose actions, cyan navigation, gold keyboard focus, and a rose-to-cyan composer seam, preserving native role colors and unread indicators. Requires Vencord or BetterDiscord (loaded manually; its upstream Midnight stylesheet requires network access).
- **Custom `btop` theme (`btop.theme`)** and **Base24 scheme (`sakura-vampire-base24.yaml`)**.
- **Optional GTK override (`gtk.css`)**, **Chromium tint (`chromium.theme`)**, **keyboard backlight (`keyboard.rgb`)**, and **`Yaru-red-dark` icons (`icons.theme`)**.

## Compatibility and Notes

- **Omarchy 4.5+ target:** Shell surfaces (`shell.toml`), `btop.theme`, wallpapers, and generated terminal/editor palettes derive from `colors.toml`.
- **Git installs vs. local working copies:** `omarchy theme install` ignores theme-supplied `*.lua` files and generates Hyprland borders from `colors.toml`. Sakura Vampire declares `hyprland_active_border` and `hyprland_inactive_border` in `colors.toml` so Git installs preserve the rose-to-cyan border gradient; rounding, blur, shadows, and window opacity in `hyprland.lua` apply only from a local working copy (or via [theme-link](https://github.com/ministry-of-taste/theme-link) for trusted sources).
- Legacy Omarchy 3.8 files (Waybar, Walker, Mako, SwayOSD, Hyprlock) are omitted.
- `gtk.css` and `vencord.theme.css` apply only when loaded by your setup.

### Offline Regression Checks

Run the theme's test suite (Python 3.11+):

```bash
python -B -m unittest discover -s tests -v
```

Checks cover palette parity, Base24 alignment, contrast, Vencord rules, documentation asset paths, wallpaper provenance hashes, and Omarchy's native Git-install staging/template pipeline in a temporary `HOME`.

## Attribution

- **Theme palette, shell styling, Discord adaptation, and `07-moonlit-aristocrat.jpg`:** OldJobobo
- **Discord base stylesheet:** [refact0r/midnight-discord](https://github.com/refact0r/midnight-discord)
- **Third-party wallpapers:** **Leandre TEKO** (`05-naisra-queen.jpg`, [ArtStation](https://djasko.artstation.com/projects/GvxDmQ)), **Stunlock Studios / *V Rising*** (`06-moonlit-throne.jpg`, related base key art by [Johan Wahlbäck](https://buckster.artstation.com/projects/B1BVZz)), and embedded creator credit **`onkelj`** (`04-neon-street-corner.jpg`). Full source URLs, SHA-256 hashes, and unresolved credits are documented in [docs/wallpapers.md](docs/wallpapers.md) and [docs/wallpaper-provenance.json](docs/wallpaper-provenance.json).
