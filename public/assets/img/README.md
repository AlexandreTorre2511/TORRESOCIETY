# Images

Every file below is referenced by the built pages. Keep the **exact filenames** —
the build reads them from `content.py`, so renaming means editing that file too.

## Export checklist

| File | Used on | Suggested size | Source |
|---|---|---|---|
| `logo.svg` | header + footer | vector | **Canva export** (`MAHWlwtnYUk`) — an SVG placeholder wordmark ships by default |
| `logo.png` | JSON-LD / social | 512×512 | Canva export |
| `hero-nice-riviera.jpg` | home hero | 2400×1600 | **Canva export** (`MAD5q9dgdIU`) |
| `realty-villa.jpg` | home + /realty/ | 1600×2000 | **Canva export** (`MAHXRMWIwbw`) |
| `watches-blue-dial.jpg` | home + /watches/ | 1600×2000 | **Canva export** (`MAHXO4Xyfo0`) |
| `events-fireworks.jpg` | home + /events/ | 1600×2000 | **Canva export** (`MAHXRAjaxoQ`) |
| `lifestyle-riviera.jpg` | home + /lifestyle/ | 1600×2000 | Pexels 2261165 |
| `society-captain-watch.jpg` | home + /society/ | 2400×1500 | **Canva export** (`MAHXO1r5ID4`) |
| `riviera-dive.jpg` | home media panel | 2400×1600 | **Canva export** (`MAHKEPnfu84`) |
| `worldwide-skyline.jpg` | home | 1200×1540 | **Canva export** (`MAHXRBuX2V0`) |
| `season-spring-garden.jpg` | home seasons | 1500×2000 | Pexels 2261165 |
| `season-summer-monaco.jpg` | home seasons | 1500×2000 | **Canva export** (`MAHXRFhQZKc`) |
| `season-autumn-collector.jpg` | home seasons | 1500×2000 | Pexels 19630583 |
| `season-winter-alpine.jpg` | home seasons | 1500×2000 | Pexels 21255276 |
| `journal-morning-riviera.jpg` | journal | 1600×900 | Pexels 11956743 |
| `journal-places.jpg` | journal | 1600×900 | Pexels 2261165 |
| `journal-nice-monaco.jpg` | journal | 1600×900 | Pexels 21255276 |
| `journal-the-watch.jpg` | journal | 1600×900 | **Canva export** (`MAHXO8xWJIg`) |
| `journal-private-dinner.jpg` | journal | 1600×900 | Pexels 1503520 |
| `journal-return.jpg` | journal | 1600×900 | **Canva export** (`MAHXRGIhmXA`) |
| `apple-touch-icon.png` | iOS home screen | 180×180 | from the logo |
| `icon-192.png`, `icon-512.png` | web manifest | 192 / 512 | from the logo |

Run `./scripts/fetch-images.sh` to pull the Pexels photographs automatically and
drop temporary stand-ins into the Canva slots so the layout renders immediately.

## Before launch

1. Export the Canva assets listed above as JPEG at the suggested size.
2. Compress everything (Squoosh, ImageOptim or `sips`). Target under 300 KB each,
   under 450 KB for the hero.
3. Optional but worthwhile: ship WebP/AVIF alongside and swap `<img>` for
   `<picture>` in `build.py`'s `picture()` helper.

Alt text is written in `content.py` — update it whenever you change a photograph.
