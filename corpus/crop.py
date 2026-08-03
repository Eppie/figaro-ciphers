#!/usr/bin/env python3
"""Crop and upscale part of a clipping so a doubtful glyph can be read.

These advertisements are wide, short strips, so a horizontal span is almost
always what you want. Coordinates may be fractions of the width (0-1) or
absolute pixels.

    # middle fifth of the strip, 4x
    python3 corpus/crop.py archive/1893/18930514-R.jpg --x0 0.4 --x1 0.6

    # absolute pixels, 6x, with a vertical band
    python3 corpus/crop.py archive/1893/18930514-R.jpg --x0 900 --x1 1050 \\
        --y0 0.3 --y1 0.8 --scale 6

    # slice the whole strip into overlapping tiles for a systematic read
    python3 corpus/crop.py archive/1893/18930514-R.jpg --tiles 5

Output goes to the scratchpad and the path is printed; read it with the Read
tool. Nothing under archive/ is ever modified.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]

SCRATCH = Path(
    os.environ.get("CLAUDE_SCRATCHPAD")
    or os.environ.get("TMPDIR", "/tmp")
) / "figaro-crops"


def resolve(value: float, extent: int) -> int:
    """A value in [0,1] is a fraction of the axis; anything larger is pixels."""
    if value <= 1.0:
        return int(round(value * extent))
    return int(round(value))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--x0", type=float, default=0.0)
    parser.add_argument("--x1", type=float, default=1.0)
    parser.add_argument("--y0", type=float, default=0.0)
    parser.add_argument("--y1", type=float, default=1.0)
    parser.add_argument("--scale", type=float, default=4.0)
    parser.add_argument(
        "--tiles",
        type=int,
        help="instead of one crop, cut the span into N overlapping tiles",
    )
    parser.add_argument("--out", type=Path, help="explicit output path")
    args = parser.parse_args()

    path = args.image if args.image.is_absolute() else ROOT / args.image
    if not path.is_file():
        raise SystemExit(f"no such image: {path}")

    with Image.open(path) as handle:
        image = handle.convert("L")
    width, height = image.size

    left, right = resolve(args.x0, width), resolve(args.x1, width)
    top, bottom = resolve(args.y0, height), resolve(args.y1, height)
    left, right = max(0, min(left, width)), max(0, min(right, width))
    top, bottom = max(0, min(top, height)), max(0, min(bottom, height))
    if right <= left or bottom <= top:
        raise SystemExit(f"empty crop box: x {left}-{right}, y {top}-{bottom}")

    SCRATCH.mkdir(parents=True, exist_ok=True)
    stem = path.stem

    if args.tiles:
        span = right - left
        # A tenth of a tile of overlap keeps glyphs from being cut in half.
        step = span / args.tiles
        overlap = step * 0.1
        for index in range(args.tiles):
            tile_left = int(max(left, left + index * step - overlap))
            tile_right = int(min(right, left + (index + 1) * step + overlap))
            tile = image.crop((tile_left, top, tile_right, bottom))
            tile = tile.resize(
                (int(tile.width * args.scale), int(tile.height * args.scale)),
                Image.LANCZOS,
            )
            out = SCRATCH / f"{stem}-tile{index + 1}of{args.tiles}.png"
            tile.save(out)
            print(f"{out}  x {tile_left}-{tile_right}")
        return

    crop = image.crop((left, top, right, bottom))
    crop = crop.resize(
        (int(crop.width * args.scale), int(crop.height * args.scale)), Image.LANCZOS
    )
    out = args.out or SCRATCH / f"{stem}-{left}_{right}x{args.scale:g}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    crop.save(out)
    print(f"{out}  x {left}-{right}  y {top}-{bottom}  {crop.width}x{crop.height}")


if __name__ == "__main__":
    main()
