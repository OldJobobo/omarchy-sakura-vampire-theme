# Sakura Vampire — Design Notes

## Direction

Sakura Vampire uses wine-black lacquer, blood-red alerts, lacquer-rose focus, bruised orchid, and pale blossom-ivory text, balanced by tarnished moon-cyan and restrained candle gold so night-city and gothic wallpapers stay legible instead of collapsing into flat red.

## Color Roles

- **Surfaces:** `#16060C` (wine lacquer) base background, `#2A0D1A` (plum panel) raised shell/popup cards, `#110509` and `#090206` deeper bar/scrim layers.
- **Borders vs. Muted Text:** `#6A2A3B` is strictly for structural borders and seams; `#A8798B` carries readable muted text and comments (≥ 4.5:1 on `#16060C`).
- **Text:** `#D7BEC7` (blossom ivory) body text, `#E6CFD7` light foreground, `#F0DDE3` pale ivory headings and cursor.
- **Accents:** `#E04B72` (lacquer rose) primary focus and links, `#6A2A3B` (dark plum) selection fill and structural seams, `#BA6492` (bruised orchid) secondary syntax, `#E33B59` / `#F02A4F` blood-red errors, `#73B8AF` / `#5CB8B2` / `#A9E1DA` moon-cyan success and hints, `#C88A3D` / `#E0B15C` candle gold warnings and keyboard focus.

## Surfaces & Integrations

- **Omarchy shell (`shell.toml`):** Deep `#090206` bar (`0.88`), `#2A0D1A` popups/menus/launcher (`0.94`–`0.97`), rose-to-cyan gradient borders, distinct hover (`#F05C7A`), keyboard focus (`#E0B15C`), and frost-cyan selected (`#A9E1DA`) states.
- **Hyprland (`hyprland.lua`):** 6px corners, rose-to-cyan 4-stop active border gradient (`35deg`), translucent lacquer windows (`0.88`/`0.76`) with 3-pass blur and warm plum drop shadows. `colors.toml` mirrors `hyprland_active_border` and `hyprland_inactive_border` for `omarchy theme install`.
- **Discord (`vencord.theme.css`):** Custom Midnight-derived stylesheet pairing wine-black reading panes, plum floating menus, rose actions, cyan navigation, gold keyboard focus, and a rose-to-cyan composer border while preserving native role colors and unread badges.
