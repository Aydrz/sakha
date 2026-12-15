# Sakha Brand Identity Guidelines

**Sakha** (*Sanskrit: Sakhā / सखा*, meaning *companion, trusted friend, partner in thought*) is an open-source AI companion skill that lets every user name their own assistant and shape its persona locally.

## 1. Logo System (`Cahaya Kawan`)

Two asymmetrical crescent arcs lean forward together beneath a shared circular orb, representing a human and an AI companion walking side by side under a single spark of clarity.

| File | Variant | Intended Use |
| :--- | :--- | :--- |
| `svg/sakha-symbol.svg` | Full colour (light ground) | Primary app icon, docs, light badges |
| `svg/sakha-symbol-dark.svg` | Full colour (dark ground) | Dark mode UI, dark slides, dark README |
| `svg/sakha-symbol-small.svg` | Small-size optical master | `16 px` to `32 px` favicons and tiny tabs |
| `svg/sakha-symbol-black.svg` | 1-colour monochrome ink | Print, stamps, embossing, single-ink docs |
| `svg/sakha-symbol-white.svg` | 1-colour reversed white | Thinned ~3% for irradiation on dark photo/solid fills |
| `svg/sakha-avatar-dark.svg` | Dark rounded avatar tile | GitHub org/repo avatar, Discord, npm |
| `svg/sakha-lockup.svg` | Horizontal lockup (light) | Website headers, light README hero |
| `svg/sakha-lockup-dark.svg` | Horizontal lockup (dark) | Dark mode headers, dark README hero |
| `svg/sakha-lockup-black.svg` | Horizontal lockup (mono) | Formal monochrome headers and PDFs |
| `banner/sakha-github-banner.png` | `1280 x 640` social banner | GitHub Open Graph social preview & README top banner |

## 2. Colour Palette

### Light Mode (Primary)

| Role | Name | HEX | RGB | CMYK (approx.) | Pantone (approx.) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary | Deep Plum | `#6D214F` | `109, 33, 79` | `0, 70, 28, 57` | `229 C` |
| Accent | Warm Ochre | `#B5651D` | `181, 101, 29` | `0, 44, 84, 29` | `7564 C` |
| Surface | Cream Parchment | `#FAF6F2` | `250, 246, 242` | `0, 2, 3, 2` | `Warm Gray 1 C` |
| Neutral | Ink | `#111111` | `17, 17, 17` | `0, 0, 0, 93` | `Black 6 C` |

### Dark Mode

| Role | Name | HEX | RGB | Use |
| :--- | :--- | :--- | :--- | :--- |
| Primary Dark | Soft Rose Plum | `#D982B5` | `217, 130, 181` | Primary arc on dark backgrounds |
| Accent Dark | Warm Amber Ochre | `#E59A4B` | `229, 154, 75` | Companion arc & orb on dark backgrounds |
| Canvas Dark | Warm Obsidian | `#141019` | `20, 16, 25` | Dark UI ground & avatar container |

## 3. Typography Pairing (Open Font License / Google Fonts)

- **Display:** `Fraunces` (editorial warmth for hero headlines)
- **UI & Documentation:** `Plus Jakarta Sans` (clean geometric legibility across Indonesian & English)
- **Code & Slash Commands:** `JetBrains Mono` (crisp technical blocks, `/sakha`, and config paths)

## 4. Clear Space, Minimum Sizes & Misuses

- **Clear Space:** Keep at least `1x` orb diameter (`44` units on the `256` grid) of unobstructed breathing room on all four sides of the symbol or lockup.
- **Minimum Sizes:** `16 px` screen (`sakha-symbol-small.svg`), `24 px` primary symbol, `80 px` width for horizontal lockup.
- **Do Not:**
  1. Do not apply neon purple-to-cyan gradients, drop shadows, or blur glows over the flat master mark.
  2. Do not rotate, mirror horizontally, or separate the orb from the two crescent arcs.
  3. Do not place the light-mode `#6D214F` symbol directly onto dark `#141019` backgrounds without switching to `sakha-symbol-dark.svg` or `sakha-symbol-white.svg`.
