#!/usr/bin/env python3
"""Regenerate the PNG icons from brand/favicon.svg.

    python3 scripts/make-icons.py

The favicon itself ships as SVG; these PNGs exist for iOS home screens and
for the web app manifest, which cannot use SVG. They are rasterised at their
final size rather than downscaled from one big image, so the thin strokes of
the T and the S stay crisp.

Pure standard library: this machine has no imaging package, so raster.py does
the path flattening, the scanline fill and the PNG writing.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import raster

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "brand" / "favicon.svg"
OUT = ROOT / "public" / "assets" / "img"

NAVY = (0x10, 0x25, 0x3f)
CREAM = (0xfc, 0xfa, 0xf4)
CANVAS = 1500.0
SIZES = {"apple-touch-icon.png": 180, "icon-192.png": 192, "icon-512.png": 512}


def subpaths():
    """Flattened outlines of the mark, in the SVG's own 1500-unit coordinates."""
    svg = SOURCE.read_text()
    out = []
    for transform, d in re.findall(r'<path transform="translate\(([^)]+)\)" d="([^"]+)"', svg):
        ox, oy = (float(v) for v in transform.replace(",", " ").split())
        for sp in raster.parse_path(d):
            out.append([(x + ox, y + oy) for x, y in sp])
    if not out:
        raise SystemExit(f"no translated paths found in {SOURCE}")
    return out


def main() -> None:
    marks = subpaths()
    for name, px in SIZES.items():
        k = px / CANVAS
        scaled = [[(x * k, y * k) for x, y in sp] for sp in marks]
        cov = raster.coverage(scaled, px, px)
        raster.write_png(str(OUT / name), px, px,
                         raster.compose(cov, px, px, NAVY, CREAM))
        print(f"  {name}  {px}x{px}")


if __name__ == "__main__":
    main()
