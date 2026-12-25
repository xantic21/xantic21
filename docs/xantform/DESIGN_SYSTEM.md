# xantform design system (public summary)

**Edition 2.0 · 25 November 2026 · updated 23 December 2026.** xantform is the name of this personal product family. This page is the public reference for names, colors and icon rules; the generator, verifier and release-specific notes are kept with the private source.

<img src="../../assets/profile-icon.svg" width="76" alt="xantform icon: geometric interlaced X" align="left">

**Direction:** light, matte and calm; inspired by Samsung One UI and OnePro You, not affiliated with or endorsed by Samsung. Squircle tiles, precise two-tone glyphs, generous spacing, no gradients, gloss, 3D effects or generic icon sets.

<br clear="left">

## Names and palettes

Palette order: light, medium, ink, dark. The icon in the table is the tonal light variant.

| Product | Icon motif | Light | Medium | Ink | Dark |
| --- | --- | --- | --- | --- | --- |
| <img src="../../assets/profile-icon.svg" width="40" alt="xantform icon"><br>**xantform** | geometric interlaced X | `#D9E1F0` | `#9AAEC9` | `#455C7D` | `#202D42` |
| <img src="../../assets/orbit.svg" width="40" alt="Orbit icon"><br>**Orbit** | central core with an orbit and two satellites | `#DCE6F1` | `#9CB5D1` | `#496D98` | `#283E5D` |
| <img src="../../assets/gatevector.svg" width="40" alt="Gatevector icon"><br>**Gatevector** | layered gate with a verification check | `#E0E3E9` | `#A8B0BF` | `#566274` | `#2C3545` |
| <img src="../../assets/cremaflux.svg" width="40" alt="Cremaflux icon"><br>**Cremaflux** | espresso cup with extraction flow | `#DCE7DF` | `#A0BBAA` | `#4B6F5C` | `#243D31` |
| <img src="../../assets/yardphase.svg" width="40" alt="Yardphase icon"><br>**Yardphase** | American football with laces and end bands | `#E5DFF0` | `#B5A5CD` | `#6B5989` | `#382F4E` |
| <img src="../../assets/stride.svg" width="40" alt="Stride icon"><br>**Stride** | letter S inside a segmented performance ring | `#D9E8EA` | `#92B9C0` | `#3F7480` | `#20434A` |
| <img src="../../assets/endurhythm.svg" width="40" alt="Endurhythm icon"><br>**Endurhythm** | periodized performance curve over its training load | `#EFE2D9` | `#C9A68F` | `#94664D` | `#583D2E` |
| <img src="../../assets/axenphase.svg" width="40" alt="Axenphase icon"><br>**Axenphase** | axis letter A crossed by a phase wave around a central core | `#EEE0E7` | `#C5A0B3` | `#865670` | `#482B3B` |
| <img src="../../assets/velodose.svg" width="40" alt="Velodose icon"><br>**Velodose** | chainring with crank arm and pedal | `#EEE6CF` | `#CDB678` | `#6B571A` | `#3B3112` |
| <img src="../../assets/hevy2garmin.svg" width="40" alt="hevy2garmin icon"><br>**hevy2garmin** | dumbbell with a synchronization arrow | `#E6F3EE` | `#A4C7B7` | `#1F5A4D` | `#253F38` |

## Icon variants

| Variant | Tile | Primary glyph | Secondary glyph |
| --- | --- | --- | --- |
| Tonal light (canonical, used on GitHub) | light | ink if it reaches 7 : 1 on the tile, otherwise dark | medium (Orbit: `#637F9D`; Axenphase: `#9B7087`; Velodose: `#977B2C`; hevy2garmin: `#608E7A`) |
| Tonal dark | dark | light | medium |
| Adaptive You (themed-icon preview) | common system tile | common system primary | common system secondary |
| Monochrome layer (Android 13+) | transparent | white | white at 50 % alpha |

Every variant uses the same glyph geometry on a 108 × 108 grid with an organic superellipse squircle. Primary glyphs reach at least 7 : 1 contrast against their tile. Orbit's tonal-light orbit ring uses `#637F9D` instead of its medium tone so that it reaches at least 3 : 1 on its tile (3.29 : 1); its tonal-dark ring keeps the medium tone (5.13 : 1). In the same way, Axenphase's tonal-light phase wave uses `#9B7087` instead of its medium tone (3.25 : 1 on its tile); its tonal-dark wave keeps the medium tone (5.38 : 1), Velodose's tonal-light chainring uses `#977B2C` (3.25 : 1; tonal dark 6.46 : 1), and hevy2garmin's tonal-light arrow uses `#608E7A` (3.26 : 1; tonal dark 6.19 : 1). Icons are checked at 16, 24, 48 and 108 px on light and dark backgrounds.

## README and documentation rules

- Professional US English, short sentences, no filler or emojis; only verified facts — no invented badges, test results, stars, user numbers or features.
- Approved product names in current-facing text. Historical, versioned and evidence documents stay as recorded.
- Landing READMEs follow one order: hero, promise, release line, experience, design, current release, privacy, documentation, license, footer.
- Native app names and launcher icons change only with each product's next regular, separately gated release.

## Profile page

- One header and nine product cards, each in light and dark. Every product has the same card size and weight: icon, name, one sentence, platform.
- Matte surfaces from the product's own palette with superellipse corners; no frames, shadows or gradients.
- From a screen width of 360 px on, sentences are at least 14 px and the smallest line 13 px at the displayed size. Text reaches at least 4.5 : 1 contrast in both modes. A phone shows one column without sideways scrolling.
- Every image carries its full text as alternative text.

[`assets/`](../../assets/) holds the header, the [cards](../../assets/cards/), the xantform icon, the nine product icons, `avatar-460.png` (profile picture) and `social-preview.png`, all generated from the same masters.
