#!/usr/bin/env python3
"""Generate placeholder PNG icons (navy ground, champagne "T") with the stdlib.

Replace the output with real exports of the TORRE Society logo before launch.
"""
import struct, zlib
from pathlib import Path

NAVY = (0x10, 0x25, 0x3f)
CHAMP = (0xb8, 0xa5, 0x7a)
OUT = Path(__file__).parent.parent / "public" / "assets" / "img"


def write_png(path: Path, size: int) -> None:
    px = [[NAVY] * size for _ in range(size)]
    bar_y0, bar_y1 = int(size * .28), int(size * .36)
    bar_x0, bar_x1 = int(size * .24), int(size * .76)
    stem_x0, stem_x1 = int(size * .455), int(size * .545)
    stem_y1 = int(size * .74)
    for y in range(size):
        for x in range(size):
            in_bar = bar_y0 <= y < bar_y1 and bar_x0 <= x < bar_x1
            in_stem = bar_y0 <= y < stem_y1 and stem_x0 <= x < stem_x1
            if in_bar or in_stem:
                px[y][x] = CHAMP

    raw = b"".join(b"\x00" + bytes(v for p in row for v in p) for row in px)

    def chunk(tag: bytes, data: bytes) -> bytes:
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))

    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    print(f"  · {path.name} ({size}×{size})")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    # logo.png is the real brand asset - never overwrite it here.
    for name, size in [("apple-touch-icon.png", 180), ("icon-192.png", 192),
                       ("icon-512.png", 512)]:
        write_png(OUT / name, size)
