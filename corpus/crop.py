#!/usr/bin/env python3
"""Render a clipping so its glyphs can actually be read.

These advertisements are wide, short strips. Read at native size a strip wastes
most of the image budget on empty margin and leaves the glyphs small; cut into
separate tiles it costs one image read per tile. ``--fit`` solves both: it
slices the strip into bands, stacks them, and upscales the stack to fill the
image budget, so one read shows the whole advertisement at several times the
apparent size.

    # start here: the whole advertisement, one image, maximum legibility
    python3 corpus/crop.py archive/1893/18930514-R.jpg --fit

    # then zoom a doubtful glyph; coordinates are fractions of width or pixels
    python3 corpus/crop.py archive/1893/18930514-R.jpg --x0 0.4 --x1 0.6
    python3 corpus/crop.py archive/1893/18930514-R.jpg --x0 900 --x1 1050 \\
        --y0 0.3 --y1 0.8 --scale 6

Bands are cut at the whitest column near each boundary, so a cut never falls
through a glyph. ``--fit`` also normalizes contrast and sharpens, which is what
recovers worn and under-inked sorts.

Output goes to the scratchpad and the path is printed; read it with the Read
tool. Nothing under archive/ is ever modified.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

# Room enough to fill the image budget without tripping a downscale that would
# undo the upscaling: the long edge and the total pixel count both bind.
MAX_EDGE = 1500
MAX_PIXELS = 1_100_000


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


def enhance(image: Image.Image) -> Image.Image:
    """Normalize contrast and sharpen: what recovers worn and grey sorts."""
    from PIL import ImageFilter

    image = ImageOps.autocontrast(image, cutoff=1)
    return image.filter(ImageFilter.UnsharpMask(radius=2, percent=140, threshold=2))


def column_ink(image: Image.Image) -> list[int]:
    """Mean brightness of every column, in one resize rather than a loop."""
    strip = image.resize((image.width, 1), Image.BOX)
    return list(strip.convert("L").tobytes())


def row_ink(image: Image.Image) -> list[float]:
    """Fraction of each row that is ink, from 0 to 1.

    Mean brightness misses a sparsely set line — two figures and a dash average
    out to nearly blank paper. The darkest pixel in the row finds that line but
    also fires on a single speck of dirt, and newsprint has plenty. Counting
    dark pixels is robust to both.
    """
    mask = image.point(lambda value: 255 if value < 128 else 0)
    profile = mask.resize((1, image.height), Image.BOX)
    return [value / 255 for value in profile.convert("L").tobytes()]


def printed_lines(image: Image.Image) -> list[tuple[int, int]]:
    """Y-ranges of the printed lines, in reading order.

    Cutting a strip into vertical bands makes the reader reassemble a line
    from pieces, and on a two-line advertisement it invites reading straight
    down through both lines. Splitting on the printed lines instead keeps
    reading order intact. Everything on the clipping is returned, including
    rules and fragments of neighbouring advertisements: deciding what belongs
    to this advertisement is the transcriber's judgement, never the tool's.
    """
    # A display initial spans two lines and would weld them into one block, so
    # the left margin where such initials sit is ignored when finding the
    # lines. Rendering still uses the full width.
    margin = min(image.width // 12, max(0, image.width - 8))
    rows = row_ink(image.crop((margin, 0, image.width, image.height)))
    if not rows:
        return []
    if max(rows) < 0.02:  # blank or featureless
        return [(0, image.height)]
    # A line of type inks a few per cent of its row even when sparsely set;
    # dirt and bleed-through stay well below that. The cap keeps a heavy black
    # rule from raising the bar above a faintly printed line of text.
    threshold = min(0.05, max(0.012, max(rows) * 0.12))

    segments: list[list[int]] = []
    for y, value in enumerate(rows):
        if value < threshold:
            continue
        if segments and y - segments[-1][1] <= 3:
            segments[-1][1] = y
        else:
            segments.append([y, y])
    if not segments:
        return [(0, image.height)]

    # Broken or under-inked print splits one line into slivers. Rejoin those,
    # but stay well under the leading: these advertisements are set tight, and
    # merging two real lines would put the reader back to reassembling them.
    heights = sorted(bottom - top + 1 for top, bottom in segments)
    typical = heights[len(heights) // 2]
    gap = max(1, int(typical * 0.08))
    merged = [segments[0]]
    for top, bottom in segments[1:]:
        if top - merged[-1][1] <= gap:
            merged[-1][1] = bottom
        else:
            merged.append([top, bottom])

    pad = 4  # keep ascenders and descenders whole
    return [
        (max(0, top - pad), min(image.height, bottom + 1 + pad)) for top, bottom in merged
    ]


def band_cuts(image: Image.Image, count: int) -> list[int]:
    """Cut points at the whitest column near each boundary.

    Cutting on a blind arithmetic boundary slices through whatever glyph
    happens to sit there. Nudging each cut to the palest column in a window
    around it puts the cut in the gutter between two glyphs instead.
    """
    width = image.width
    ink = column_ink(image)
    window = max(4, width // (count * 12))
    cuts = [0]
    for index in range(1, count):
        target = round(index * width / count)
        low = max(cuts[-1] + 1, target - window)
        high = min(width - 1, target + window)
        if low >= high:
            cuts.append(target)
            continue
        # Brightest column = least ink = safest place to cut.
        cuts.append(max(range(low, high + 1), key=lambda x: ink[x]))
    cuts.append(width)
    return cuts


def stack_scale(width: int, height: int) -> float:
    """How far a stack of this shape can be enlarged inside the image budget."""
    if width <= 0 or height <= 0:
        return 0.0
    return min(
        MAX_EDGE / max(width, height),
        (MAX_PIXELS / (width * height)) ** 0.5,
    )


def choose_splits(lines: list[tuple[int, int]], width: int, requested: int | None) -> int:
    """How many pieces to cut each printed line into.

    A strip is wide and short, so most of the image budget goes to whitespace
    unless the content is made squarer. Splitting each line into equal pieces
    and stacking them does that while keeping reading order.
    """
    if requested:
        return max(1, requested)
    total_height = sum(bottom - top for top, bottom in lines)
    best, best_scale = 1, 0.0
    for splits in range(1, 9):
        scale = stack_scale(width / splits, total_height * splits + 6 * (len(lines) * splits - 1))
        if scale > best_scale:
            best, best_scale = splits, scale
    return best


def render_fit(
    image: Image.Image, requested: int | None, out: Path
) -> tuple[Path, float, int, int]:
    """Lay the advertisement out as stacked pieces filling the image budget."""
    image = enhance(image)
    lines = printed_lines(image) or [(0, image.height)]
    splits = choose_splits(lines, image.width, requested)
    # A little overlap so a glyph on a cut is whole in one of the two pieces.
    overlap = max(6, image.width // (splits * 40)) if splits > 1 else 0
    cuts = band_cuts(image, splits) if splits > 1 else [0, image.width]

    pieces: list[Image.Image] = []
    for top, bottom in lines:
        for index in range(splits):
            left = max(0, cuts[index] - (overlap if index else 0))
            right = min(image.width, cuts[index + 1] + (overlap if index < splits - 1 else 0))
            pieces.append(image.crop((left, top, right, bottom)))

    gutter = 6
    stack_width = max(piece.width for piece in pieces)
    stack_height = sum(p.height for p in pieces) + gutter * (len(pieces) - 1)
    stack = Image.new("L", (stack_width, stack_height), 255)
    draw = ImageDraw.Draw(stack)
    y = 0
    for index, piece in enumerate(pieces):
        stack.paste(piece, (0, y))
        y += piece.height
        if index < len(pieces) - 1:
            draw.line([(0, y + gutter // 2), (stack_width, y + gutter // 2)], fill=0, width=1)
            y += gutter

    scale = stack_scale(stack.width, stack.height)
    stack = stack.resize(
        (max(1, int(stack.width * scale)), max(1, int(stack.height * scale))), Image.LANCZOS
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    stack.save(out)
    return out, scale, len(lines), splits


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
    parser.add_argument(
        "--fit",
        action="store_true",
        help="whole advertisement as one maximally enlarged stacked image",
    )
    parser.add_argument(
        "--bands",
        type=int,
        help="with --fit, force the number of stacked bands instead of choosing",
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

    if args.fit:
        out = args.out or SCRATCH / f"{stem}-fit.png"
        out, scale, lines, splits = render_fit(
            image.crop((left, top, right, bottom)), args.bands, out
        )
        with Image.open(out) as rendered:
            size = rendered.size
        print(f"{out}  {size[0]}x{size[1]}  {scale:.1f}x enlarged")
        print(
            f"{lines} printed line(s), each cut into {splits} piece(s): "
            f"{lines * splits} panels stacked in reading order."
        )
        print(
            "Read straight down. Consecutive panels overlap slightly, so a few "
            "glyphs appear at the end of one panel and the start of the next; "
            "transcribe them once."
        )
        return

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
