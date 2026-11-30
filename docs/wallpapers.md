# Wallpaper provenance

The release ships seven wallpapers numbered **`01`–`07`**, totaling **14.39 MiB**. The other nine remain as local copies in the Git-ignored `.wallpaper-archive/` directory, outside the release assets. Provenance records for all 16 images remain public. Wallpaper `07-moonlit-aristocrat.jpg` (originally audited as #16) was created and selectively color-graded by the theme author (**OldJobobo**); the untouched pre-grade source is preserved locally at `.wallpaper-archive/originals/16-moonlit-aristocrat.jpg`.

Each release image has a sequential `01`–`07` `number-title.jpg` filename, keeping `01-rain-on-glass.jpg` first; the earlier audit numbers are preserved in [wallpaper-provenance.json](wallpaper-provenance.json). These descriptive filenames are local labels, not necessarily the creators' original titles.

Provenance was researched on 2026-10-07 **before renaming** using original filenames, current EXIF, pre-optimization images in Git, the public Wallhaven API, artist portfolios, and visual comparisons. The [machine-readable record](wallpaper-provenance.json) preserves original and historical PNG filenames, SHA-256 hashes, dimensions, uploader identities, source URLs, tags, useful EXIF, and recovered original XMP editing history. Original Git paths and the commit containing those files are recorded as well.

Renaming did not alter any image bytes. The earlier optimization retained dimensions and recorded EXIF/ICC where present, and converted three opaque PNGs to JPEG. Some original XMP was not carried into the optimized images; that text has now been recovered from Git into the provenance record.

**A Wallhaven uploader is not automatically the artist or photographer.** Creator credits below state their evidence. Unknown attribution remains unknown; no Unsplash match has been confirmed.

## Filename mapping

Only entries marked **Included** are in `backgrounds/`. **Archived** entries are local copies in `.wallpaper-archive/`, not present in a fresh clone or a public theme install. Dimensions describe the recorded images, unchanged by archiving.

| Current filename | Original filename before rename | Dimensions | Release status |
| --- | --- | --- | --- |
| `01-rain-on-glass.jpg` | `a_city_in_the_rain_LE_upscale_balanced.jpg` | 6144 × 3456 | Included |
| `02-candlelit-canal.jpg` | `a_narrow_canal_with_boats_and_buildings_at_night.jpg` | 3199 × 2133 | Included |
| `03-lantern-bridge.jpg` | `wallhaven-3qq88d.jpg` | 5120 × 3783 | Included |
| `04-neon-street-corner.jpg` | `wallhaven-5gjlp9.jpg` | 5824 × 3264 | Included |
| `05-naisra-queen.jpg` | `wallhaven-6lw2ll.jpg` | 3840 × 2160 | Included |
| `06-moonlit-throne.jpg` | `wallhaven-vqo1wp.jpg` | 4516 × 2540 | Included |
| `07-moonlit-aristocrat.jpg` | `Moonlit Aristocrat Over Art Deco City_LE_upscale_prime.jpg` | 3837 × 2160 | Included |
| `02-night-skyline.jpg` *(archive)* | `a_city_skyline_at_night.jpg` | 5579 × 2956 | Archived |
| `04-midnight-backstreet.jpg` *(archive)* | `a_road_with_traffic_barriers_on_the_side_of_the_road.jpg` | 6000 × 3376 | Archived |
| `05-vampire-city-panel.jpg` *(archive)* | `sakura-vampire-01.jpg` | 8192 × 4608 | Archived |
| `06-vampire-city-overlay.jpg` *(archive)* | `sakura-vampire-2.jpg` | 5579 × 2956 | Archived |
| `10-deserted-night-road.jpg` *(archive)* | `wallhaven-gw5qq7.jpg` | 6000 × 4000 | Archived |
| `11-midnight-towers.jpg` *(archive)* | `wallhaven-og1qzl.jpg` | 4533 × 3022 | Archived |
| `12-crimson-railway.jpg` *(archive)* | `wallhaven-rqqxx1.jpg` | 2048 × 1365 | Archived |
| `14-odric-blood-cursed.jpg` *(archive)* | `wallhaven-vqw3xm.jpg` | 3840 × 2160 | Archived |
| `15-golden-boulevard.jpg` *(archive)* | `wallhaven-yqql67.jpg` | 5120 × 2880 | Archived |

Historical Git names also include `sakura-vampire-01.png`, `wallhaven-vqo1wp.png`, and `wallhaven-vqw3xm.png`, before their conversion to JPEG.

## Artist and photographer credits

### 04 — Neon street corner

**Embedded creator credit: onkelj.** Both EXIF Artist and the original XMP creator field record this name. Wallhaven uploader: **Alx**; that account is not credited as the creator.

The image description contains a Midjourney-style prompt with `--ar 16:9 --v 6` and Job ID `bf0cd8e7-81b4-4a4b-8a57-a74b219755b5`. This supports an AI-generation origin; the phrase “taken with sony a7siii” is part of the prompt, not reliable camera provenance. The software field records Topaz Photo AI 2.3.0 (Macintosh). No independent creator profile or original generation page was verified.

Wallhaven source:

https://wallhaven.cc/w/5gjlp9

### 05 — Naisra

**Artist: Leandre TEKO.** Original project title: **REALMS: Naisra The aparted Queen**, preserving the artist's spelling. The artist's portfolio says he painted the splash art in Photoshop; its source image visually matches the distributed wallpaper. Wallhaven also supplies this project's ArtStation URL and an artist tag. Wallhaven uploader: **gorzius**.

Artist's project:

https://djasko.artstation.com/projects/GvxDmQ

Source URL recorded by Wallhaven:

https://www.artstation.com/artwork/GvxDmQ

Wallhaven source:

https://wallhaven.cc/w/6lw2ll

### 07 — Moonlit aristocrat

**Creator: OldJobobo** (theme author). Original artwork (originally saved as `Moonlit Aristocrat Over Art Deco City_LE_upscale_prime.jpg`), selectively color-graded for Sakura Vampire: wine-plum sky, dusty-rose architecture and cloak highlights, pale moon, muted-cyan central tower and waterfront, and reduced gold saturation and luminance. Skin was protected with feathered masks; composition and 3837 × 2160 dimensions were retained. The approved grade is revision 2; the provenance record retains both hashes and the processing method, and the untouched original remains in `.wallpaper-archive/originals/16-moonlit-aristocrat.jpg`.

### Archive 12 — Crimson railway

**Photographer attribution: Mina Rhodes, reported by Wallhaven.** The API supplies a Mina Rhodes photographer tag and a source URL on the photographer's website. The website's homepage identifies Mina Rhodes as a filmmaker and photographer, but the linked photo page returned HTTP 404 during this audit, so the original photo could not be visually checked there. Wallhaven uploader: **mxdp1**.

Recorded original source, currently unavailable:

https://minarhodes.com/photo-1

Photographer's website:

https://minarhodes.com/

Wallhaven source:

https://wallhaven.cc/w/rqqxx1

### Archive 14 — Odric, Blood-Cursed

**Artist: Anna Pavleeva.** The wallpaper visually matches the showcase illustration for **Odric, Blood-Cursed**, *Magic: The Gathering — Innistrad: Crimson Vow*, card **#314**. Scryfall's card record credits Anna Pavleeva. The ordinary #243 illustration by Chris Rallis is a different image and is not the credit for this wallpaper. Wallhaven uploader: **mdfirl**.

Matching card and artist credit:

https://scryfall.com/card/vow/314/odric-blood-cursed

Artist's portfolio:

https://annapavleeva.artstation.com/

Wallhaven source:

https://wallhaven.cc/w/vqw3xm

## Partial source relationship

### 06 — Moonlit throne

***V Rising* game art (Stunlock Studios).** Wallhaven tags identify **V Rising**, and the throne, architecture, drapery, and skull visually match the composition of Art Director **Johan Wahlbäck's *V Rising* Key Art**. This version depicts a female vampire with cyan magic in place of the male vampire in Wahlbäck's portfolio piece. **Stunlock Studios** is credited for *V Rising* and **Johan Wahlbäck** for the related base key art; the individual artist of this female variant remains unconfirmed. Wallhaven uploader: **Rensora**; the API has no original-source URL.

Related base artwork:

https://buckster.artstation.com/projects/B1BVZz

Wallhaven source for this variant:

https://wallhaven.cc/w/vqo1wp

Brainbug Design's V Rising portfolio was also checked, but its seven displayed promotional pieces did not match this wallpaper; no Brainbug credit is assigned.

## Other Wallhaven source records

### 03 — Lantern bridge

Night fog photograph looking across a lantern-lit bridge toward Grand Hôtel in Stockholm. Wallhaven uploader: **mxdp1**. Original photographer and original publication remain unresolved; the API source field is empty.

https://wallhaven.cc/w/3qq88d

### 10 — Deserted night road

Wallhaven uploader: **kevezhard**. Original photographer and original source remain unknown; the API source field is empty. Camera and editing metadata are preserved in the provenance record but do not identify a photographer.

https://wallhaven.cc/w/gw5qq7

### 11 — Midnight towers

Wallhaven uploader: **Jingujie**. Original photographer and original source remain unknown; the API source field is empty. Wallhaven tags include Mannheim and Germany, but no independent location or creator verification was obtained.

https://wallhaven.cc/w/og1qzl

### 15 — Golden boulevard

Wallhaven uploader: **mxdp1**. Original photographer and original source remain unknown; the API source field is empty. Tags include both Prague and Rome, so neither city is asserted as a verified location.

https://wallhaven.cc/w/yqql67

## Unresolved non-Wallhaven sources

The six files originally bearing descriptive or Sakura Vampire names contain no useful creator/source credit in either the current files or their pre-optimization Git versions.

- **01 — Rain on glass:** original creator and source unknown. The filename suggests an upscale, but does not establish who created or upscaled it.
- **02 — Candlelit canal:** suspected Unsplash origin is unconfirmed. Similar titles and Venice search results are not sufficient to assign a photographer.
- **Archive 02 — Night skyline:** suspected Unsplash origin is unconfirmed. A title-matching Greg Bollella photo, Unsplash ID `5q_hBB6wlvI`, was visually checked and rejected.
- **Archive 04 — Midnight backstreet:** suspected Unsplash origin is unconfirmed; no matching source was established.
- **Archive 05 — Vampire city panel:** composite creator and the component image sources remain unknown.
- **Archive 06 — Vampire city overlay:** the city background visually matches archived `02-night-skyline.jpg`, but the portrait source and composite creator remain unknown. The shared background does not establish authorship.

For the six unresolved non-Wallhaven images, exact filename searches and broader source searches were inconclusive. Original download links, download records, or the source files' earlier names would help resolve these remaining credits. The preserved filename mapping prevents this uncertainty from being hidden by the rename.
