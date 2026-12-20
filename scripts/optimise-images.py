#!/usr/bin/env python3
"""Keep every photograph under its weight budget without touching how it looks.

    python3 scripts/optimise-images.py          # apply
    python3 scripts/optimise-images.py --dry-run

Called by `scripts/optimise-images.sh`. Two passes, in this order:

1. **Repack.** Re-write the JPEG with optimised Huffman tables and a
   progressive scan, reusing the file's own quantisation tables. Nothing is
   re-quantised, so this is free weight: measured at 52–65 dB PSNR against the
   original, where 40 dB is already the threshold for "cannot be told apart".
   Most of the library was written baseline by the Pexels pipeline, so this
   alone takes 2–7 % off each file.

2. **Downscale**, and only if the file is *still* over its budget after the
   repack. The photographs are the only proof of territory the site has; a
   visibly mushy one costs more than the kilobytes it saves. So a file that
   already fits is never re-quantised, and nothing is ever enlarged.

`MAX_SIDE` is the longest side the layout can actually use — read off the
`sizes` attributes in `build.py` and the CSS caps, at 2× for retina. A photo
shown in a quarter-width card has no use for 2000 px.

When a file is over budget *and* already at its useful size, the only dial
left is quality, and the script says so rather than quietly softening it.
Prefer re-downloading it from Pexels at a tighter width — one compression from
the master beats two — which is what `scripts/fetch-images.sh` carries.
"""
import argparse
import io
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Pillow manquant : python3 -m pip install --user Pillow")

DIR = Path(__file__).resolve().parent.parent / "public" / "assets" / "img"

BUDGET = 300 * 1024          # public/assets/img/README.md
HERO_BUDGET = 450 * 1024     # the hero poster is allowed more: it is the LCP

# file -> (longest side the layout can use, budget)
#
# full-bleed  : 100vw banners and the hero poster
# half-width  : world cards (50vw) that double as full-bleed world banners
# inset       : .split__media--inset, capped by `max-width: 28rem` in site.css
# journal     : cards at 1000px, article banner at 1320px
# season      : quarter-width cards, `aspect-ratio: 3 / 4`, object-fit cover
GROUPS = {
    "full-bleed": (1800, [
        ("hero-monaco-dusk.jpg", HERO_BUDGET),
        ("riviera-monaco-day.jpg", BUDGET),
        ("society-port-nice.jpg", BUDGET),
    ]),
    "half-width": (1400, [
        ("realty-villa.jpg", BUDGET),
        ("watches-chronograph.jpg", BUDGET),
        ("events-fireworks.jpg", BUDGET),
        ("lifestyle-dolce-vita.jpg", BUDGET),
    ]),
    "inset": (1200, [
        ("how-it-works-old-nice.jpg", BUDGET),
    ]),
    "journal": (1400, [
        ("journal-nice-dawn-beach.jpg", BUDGET),
        ("journal-eze-rooftops.jpg", BUDGET),
        ("journal-coast-road-nice.jpg", BUDGET),
        ("journal-vintage-watch.jpg", BUDGET),
        ("journal-dinner-table.jpg", BUDGET),
        ("journal-menton-dusk.jpg", BUDGET),
    ]),
    "season": (1200, [
        ("season-spring-terrace.jpg", BUDGET),
        ("season-summer-monaco.jpg", BUDGET),
        ("season-autumn-yachts.jpg", BUDGET),
        ("season-winter-menton.jpg", BUDGET),
    ]),
}

# Downscaling re-quantises, so it only ever runs on a file that is over budget.
DOWNSCALE_QUALITY = 86


def repack(im: Image.Image) -> bytes:
    """Same pixels, same quantisation tables, smaller container."""
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality="keep", optimize=True, progressive=True)
    return buf.getvalue()


def downscale(im: Image.Image, max_side: int) -> bytes:
    scale = max_side / max(im.size)
    size = (round(im.width * scale), round(im.height * scale))
    buf = io.BytesIO()
    im.convert("RGB").resize(size, Image.LANCZOS).save(
        buf, "JPEG", quality=DOWNSCALE_QUALITY, optimize=True,
        progressive=True, subsampling=2)
    return buf.getvalue()


def process(name: str, max_side: int, budget: int, dry_run: bool) -> tuple[int, int, str]:
    path = DIR / name
    if not path.is_file():
        return 0, 0, "absent"

    before = path.stat().st_size
    with Image.open(path) as im:
        im.load()
        best, note = repack(im), ""

        if len(best) > budget and max(im.size) > max_side:
            smaller = downscale(im, max_side)
            if len(smaller) < len(best):
                best = smaller
                note = f"réduit à {max_side} px"

    if len(best) >= before:          # already as tight as it gets
        return before, before, "déjà optimal"
    if len(best) > budget:
        note = (note + " — " if note else "") + "TOUJOURS AU-DESSUS DU BUDGET"
    if not dry_run:
        path.write_bytes(best)
    return before, len(best), note


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true",
                    help="mesure sans réécrire les fichiers")
    args = ap.parse_args()

    total_before = total_after = 0
    over_budget = []

    for group, (max_side, files) in GROUPS.items():
        print(f"{group} (≤ {max_side} px)")
        for name, budget in files:
            before, after, note = process(name, max_side, budget, args.dry_run)
            if not before:
                print(f"  {name:<32} absent")
                continue
            total_before += before
            total_after += after
            suffix = f"    {note}" if note else ""
            print(f"  {name:<32} {before // 1024:5d} Ko -> {after // 1024:4d} Ko{suffix}")
            if after > budget:
                over_budget.append(name)

    saved = total_before - total_after
    print()
    print(f"Total photographies : {total_before // 1024} Ko -> {total_after // 1024} Ko "
          f"({saved // 1024} Ko, {100 * saved / total_before:.1f} %)")
    if args.dry_run:
        print("--dry-run : aucun fichier réécrit.")
    if over_budget:
        print()
        print("Au-dessus de " + str(BUDGET // 1024) + " Ko, à retélécharger plus étroit "
              "(voir scripts/fetch-images.sh) :")
        for name in over_budget:
            print(f"  · {name}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
