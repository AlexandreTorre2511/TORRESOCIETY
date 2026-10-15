# Images

Every file below is referenced by the built pages. Keep the **exact filenames** —
the build reads them from `content.py`, so renaming means editing that file too.

## Status

Every slot now carries a real photograph: the brand assets are yours, and the
photographs are free Pexels images of the coast the site is about — Nice,
Monaco, Èze, Menton. No stand-ins are left.

When you swap one, check that the subject still matches the alt text in
`content.py` / `content_fr.py`. An alt describing a scene the photograph does
not show is read by Google and by AI answer engines as a false description of
the page.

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

| `society-port-nice.jpg` | home + /society/ | 1400×933 | ✅ **real photo** — Port Lympia, Nice (Pexels 21255282) |
| `riviera-monaco-day.jpg` | home media panel | 1800×1012 | ✅ **real photo** |
| `how-it-works-old-nice.jpg` | home — what it costs you | 1200×1600 | ✅ **real photo** — old Nice (Pexels 37621245) |
| `season-spring-terrace.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Riviera terrace (Pexels 21255276) |
| `season-summer-monaco.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Monaco from above |
| `season-autumn-yachts.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Port Hercule (Pexels 31383441) |
| `season-winter-menton.jpg` | home seasons | 1500×2000 | ✅ **real photo** — Fête du Citron, Menton (Pexels 15485078) |
| `journal-nice-dawn-beach.jpg` | journal | 1400×933 | ✅ **real photo** — pebble beach, Nice (Pexels 36202514) |
| `journal-eze-rooftops.jpg` | journal | 1400×933 | ✅ **real photo** — rooftops of Èze (Pexels 36287038) |
| `journal-coast-road-nice.jpg` | journal | 1400×933 | ✅ **real photo** — coast road, Nice (Pexels 20841509) |
| `journal-vintage-watch.jpg` | journal | 1400×933 | ✅ **real photo** — vintage watch (Pexels 29300746) |
| `journal-dinner-table.jpg` | journal | 1400×933 | ✅ **real photo** — table laid for twelve (Pexels 19986463) |
| `journal-menton-dusk.jpg` | journal | 1400×933 | ✅ **real photo** — Menton at dusk (Pexels 32568261) |
| `apple-touch-icon.png` | iOS home screen | 180×180 | from the logo |
| `icon-192.png`, `icon-512.png` | web manifest | 192 / 512 | from the logo |

Run `./scripts/fetch-images.sh` to pull the Pexels photographs again. Several
of them are portrait at the source and are cropped on download — the script
carries the crop parameters, so keep them if you edit it.

## Before launch

1. Export the Canva assets listed above as JPEG at the suggested size.
2. Compress everything (Squoosh, ImageOptim or `sips`). Target under 300 KB each,
   under 450 KB for the hero.
3. Optional but worthwhile: ship WebP/AVIF alongside and swap `<img>` for
   `<picture>` in `build.py`'s `picture()` helper.

Alt text is written in `content.py` — update it whenever you change a photograph.
