# Images

Every file below is referenced by the built pages. Keep the **exact filenames** —
the build reads them from `content.py`, so renaming means editing that file too.

## Status

6 slots carry the real brand assets. The 13 rows below marked **TO REPLACE**
are still temporary stand-ins — the layout renders, but the photographs are not yours.

## The four world emblems

| File | Used on | Source |
|---|---|---|
| `world-realty.jpg` | home + world cards | ✅ **brand illustration** |
| `world-watches.jpg` | home + world cards | ✅ **brand illustration** |
| `world-events.jpg` | home + world cards | ✅ **brand illustration** |
| `world-lifestyle.jpg` | home + world cards | ✅ **brand illustration** |

These are flat navy artwork on a `#f6f7e9` ground — the same value as the card
background, so the join is invisible. Keep that ground colour if you replace
them, or update `--card-cream` in `site.css`.

They are **card images only**. Each world also keeps a photograph (`image` in
`content.py`) for the full-bleed banner at the top of its own page and for the
social card, because cream lettering cannot sit on a cream illustration.

## Export checklist

| File | Used on | Suggested size | Source |
|---|---|---|---|
| `logo.png` | header + footer | 485×160 | ✅ **real brand logo** |


| `hero-monaco-dusk.jpg` | home hero | 1400×677 | ✅ **real photo** |

| `realty-villa.jpg` | home + /realty/ | 2000×1334 | ✅ **real photo** |

| `watches-chronograph.jpg` | home + /watches/ | 2000×1330 | ✅ **real photo** |

| `events-private-dinner.jpg` | home + /events/ | 2000×1335 | ✅ **real photo** |

| `lifestyle-nice.jpg` | home + /lifestyle/ | 1334×2000 | ✅ **real photo** |

| `society-captain-watch.jpg` | home + /society/ | 2400×1500 | **TO REPLACE** (`MAHXO1r5ID4`) |
| `riviera-monaco-day.jpg` | home media panel | 1800×1012 | ✅ **real photo** |
| `how-it-works-old-nice.jpg` | home — what it costs you | 1200×1600 | ✅ **real photo** — old Nice (Pexels 37621245) |
| `season-spring-terrace.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Riviera terrace (Pexels 21255276) |
| `season-summer-monaco.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Monaco from above |
| `season-autumn-yachts.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Port Hercule (Pexels 31383441) |
| `season-winter-menton.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Fête du Citron, Menton (Pexels 15485078) |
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
