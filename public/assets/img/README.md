# Images

Every file below is referenced by the built pages. Keep the **exact filenames** —
the build reads them from `content.py`, so renaming means editing that file too.

## Status

6 slots carry the real brand assets. The 13 rows below marked **TO REPLACE**
are still temporary stand-ins — the layout renders, but the photographs are not yours.

## Export checklist

| File | Used on | Suggested size | Source |
|---|---|---|---|
| `logo.png` | header + footer | 485×160 | ✅ **real brand logo** |


| `hero-monaco.jpg` | home hero | 2000×1125 | ✅ **real photo** |

| `realty-villa.jpg` | home + /realty/ | 2000×1334 | ✅ **real photo** |

| `watches-chronograph.jpg` | home + /watches/ | 2000×1330 | ✅ **real photo** |

| `events-private-dinner.jpg` | home + /events/ | 2000×1335 | ✅ **real photo** |

| `lifestyle-nice.jpg` | home + /lifestyle/ | 1334×2000 | ✅ **real photo** |

| `society-captain-watch.jpg` | home + /society/ | 2400×1500 | **TO REPLACE** (`MAHXO1r5ID4`) |
| `riviera-dive.jpg` | home media panel | 2400×1600 | **TO REPLACE** (`MAHKEPnfu84`) |
| `worldwide-skyline.jpg` | home | 1200×1540 | **TO REPLACE** (`MAHXRBuX2V0`) |
| `season-spring-garden.jpg` | home seasons | 1500×2000 | TO REPLACE — currently Pexels 2261165 |
| `season-summer-monaco.jpg` | home seasons | 1500×2000 | **TO REPLACE** (`MAHXRFhQZKc`) |
| `season-autumn-collector.jpg` | home seasons | 1500×2000 | TO REPLACE — currently Pexels 19630583 |
| `season-winter-alpine.jpg` | home seasons | 1500×2000 | TO REPLACE — currently Pexels 21255276 |
| `journal-morning-riviera.jpg` | journal | 1600×900 | TO REPLACE — currently Pexels 11956743 |
| `journal-places.jpg` | journal | 1600×900 | TO REPLACE — currently Pexels 2261165 |
| `journal-nice-monaco.jpg` | journal | 1600×900 | TO REPLACE — currently Pexels 21255276 |
| `journal-the-watch.jpg` | journal | 1600×900 | **TO REPLACE** (`MAHXO8xWJIg`) |
| `journal-private-dinner.jpg` | journal | 1600×900 | TO REPLACE — currently Pexels 1503520 |
| `journal-return.jpg` | journal | 1600×900 | **TO REPLACE** (`MAHXRGIhmXA`) |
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
