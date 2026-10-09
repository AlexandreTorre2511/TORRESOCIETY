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


def parse_transform(text):
    """`translate(...)` and `scale(...)` chains, as a 2x3 affine matrix.

    Returned as (a, b, c, d, e, f): x' = a*x + c*y + e, y' = b*x + d*y + f.
    """
    m = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    for name, args in re.findall(r"(translate|scale)\(([^)]*)\)", text or ""):
        v = [float(n) for n in args.replace(",", " ").split()]
        if name == "translate":
            t = (1.0, 0.0, 0.0, 1.0, v[0], v[1] if len(v) > 1 else 0.0)
        else:
            t = (v[0], 0.0, 0.0, v[1] if len(v) > 1 else v[0], 0.0, 0.0)
        a, b, c, d, e, f = m
        ta, tb, tc, td, te, tf = t
        m = (a*ta + c*tb, b*ta + d*tb,
             a*tc + c*td, b*tc + d*td,
             a*te + c*tf + e, b*te + d*tf + f)
    return m


def apply(m, x, y):
    a, b, c, d, e, f = m
    return (a*x + c*y + e, b*x + d*y + f)


def subpaths():
    """Flattened outlines of the mark, in the SVG's own 1500-unit coordinates.

    The group around the paths carries the framing (how large the mark sits
    inside the square), so its transform has to be composed with each path's
    own, not ignored.
    """
    svg = SOURCE.read_text()
    group = re.search(r'<g[^>]*\btransform="([^"]+)"', svg)
    outer = parse_transform(group.group(1)) if group else parse_transform("")
    out = []
    for attrs, d in re.findall(r'<path([^>]*?)d="([^"]+)"', svg):
        inner = parse_transform(re.search(r'transform="([^"]+)"', attrs).group(1)
                                if 'transform="' in attrs else "")
        a, b, c, dd, e, f = outer
        ia, ib, ic, idd, ie, if_ = inner
        m = (a*ia + c*ib, b*ia + dd*ib,
             a*ic + c*idd, b*ic + dd*idd,
             a*ie + c*if_ + e, b*ie + dd*if_ + f)
        for sp in raster.parse_path(d):
            out.append([apply(m, x, y) for x, y in sp])
    if not out:
        raise SystemExit(f"no paths found in {SOURCE}")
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
