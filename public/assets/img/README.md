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

## What ships

Measured, not intended: `Shipped` is what is in the folder today. Every
photograph is under the 300 KB budget; the hero poster is allowed 450 KB
because it is the Largest Contentful Paint on every page.

| File | Used on | Shipped | Weight | Source |
|---|---|---|---|---|
| `logo.png` | header + footer | 485×160 | 11 Ko | ✅ **real brand logo** |
| `hero-monaco-dusk.jpg` | home hero — poster of the hero video | 1400×677 | 216 Ko | ✅ **real photo** |
| `realty-villa.jpg` | home card + /realty/ banner | 736×1051 | 93 Ko | ✅ **real photo** |
| `watches-chronograph.jpg` | home card + /watches/ banner | 736×919 | 131 Ko | ✅ **real photo** |
| `events-fireworks.jpg` | home card + /events/ banner | 853×1280 | 149 Ko | ✅ **real photo** |
| `lifestyle-dolce-vita.jpg` | home card + /lifestyle/ banner | 1080×1350 | 139 Ko | ✅ **real photo** |
| `society-port-nice.jpg` | home + /society/ | 1400×933 | 289 Ko | ✅ **real photo** — Port Lympia, Nice (Pexels 21255282) |
| `riviera-monaco-day.jpg` | home media panel | 1800×1012 | 286 Ko | ✅ **real photo** — supplied, no Pexels source |
| `how-it-works-old-nice.jpg` | home — what it costs you | 900×1200 | 233 Ko | ✅ **real photo** — old Nice (Pexels 37621245) |
| `season-spring-terrace.jpg` | home seasons | 533×800 | 70 Ko | ✅ **real photo** — Riviera terrace (Pexels 21255276) |
| `season-summer-monaco.jpg` | home seasons | 800×449 | 70 Ko | ✅ **real photo** — Monaco from above |
| `season-autumn-yachts.jpg` | home seasons | 1400×937 | 198 Ko | ✅ **real photo** — Port Hercule (Pexels 31383441) |
| `season-winter-menton.jpg` | home seasons | 800×1200 | 198 Ko | ✅ **real photo** — Fête du Citron, Menton (Pexels 15485078) |
| `journal-nice-dawn-beach.jpg` | journal | 1400×933 | 142 Ko | ✅ **real photo** — pebble beach, Nice (Pexels 36202514) |
| `journal-eze-rooftops.jpg` | journal | 1400×933 | 283 Ko | ✅ **real photo** — rooftops of Èze (Pexels 36287038) |
| `journal-coast-road-nice.jpg` | journal | 1400×933 | 268 Ko | ✅ **real photo** — coast road, Nice (Pexels 20841509) |
| `journal-vintage-watch.jpg` | journal | 1400×933 | 117 Ko | ✅ **real photo** — vintage watch (Pexels 29300746) |
| `journal-dinner-table.jpg` | journal | 1400×933 | 187 Ko | ✅ **real photo** — table laid for twelve (Pexels 19986463) |
| `journal-menton-dusk.jpg` | journal | 1400×933 | 123 Ko | ✅ **real photo** — Menton at dusk (Pexels 32568261) |
| `apple-touch-icon.png` | iOS home screen | 180×180 | 2 Ko | from the logo |
| `icon-192.png`, `icon-512.png` | web manifest | 192 / 512 | 2 + 6 Ko | from the logo |

Each world uses **one** photograph for both its card on the home page and the
full-bleed banner at the top of its own page — `card_image` and `image` in
`content.py` point at the same file. There were once four flat navy emblems
(`world-realty.jpg`, `world-watches.jpg`, `world-events.jpg`,
`world-lifestyle.jpg`) for the cards; the photographs replaced them and the
files were deleted. Nothing referenced them any more.

Run `./scripts/fetch-images.sh` to pull the Pexels photographs again. Several
of them are portrait at the source and are cropped on download — the script
carries the crop parameters, so keep them if you edit it.

## Weight

Run `./scripts/optimise-images.sh` after dropping any new image in here. It
repacks each JPEG progressive with optimised Huffman tables, reusing the
file's own quantisation tables, so the picture is untouched — measured at
52–65 dB PSNR, where 40 dB is already past telling apart. It only re-quantises
a file that is still over budget afterwards, and it tells you which ones those
are.

When it reports a file as still over budget, **re-download it narrower rather
than letting anything squeeze it harder**. One compression from the Pexels
master beats two, and these photographs are the only proof of territory the
site has: a visibly mushy one costs more than the kilobytes it saves. The
widths that matter are in `scripts/optimise-images.py`, read off the `sizes`
attributes in `build.py` and the CSS caps at 2× for retina — a photo shown in
a 448 px box has no use for 1600 px.

Optional but still worthwhile: ship WebP/AVIF alongside and swap `<img>` for
`<picture>` in `build.py`'s `picture()` helper.

Alt text is written in `content.py` — update it whenever you change a photograph.
