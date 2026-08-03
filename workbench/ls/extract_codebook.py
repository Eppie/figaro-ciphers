#!/usr/bin/env python3
"""Extract the L. S. codebook cells from the Louis dictionary page scans.

This is an OCR-assisted checking tool, not the authority for the transcription.
It locates each printed row from the row numbers, crops the requested cell, and
runs single-line OCR.  Ambiguous results still need inspection against the PNG.
"""

from __future__ import annotations

import argparse
import csv
import io
import os
import statistics
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from solve_ls import GROUPS


ROOT = Path(__file__).resolve().parent
PAGES = ROOT / "louis-codebook" / "pages"


def coordinates(group: str) -> tuple[int, int, int]:
    """Undo L. S.'s pair reversals and +1 column shift."""

    if len(group) != 5:
        raise ValueError(f"not a five-digit codebook group: {group}")
    return int(group[1] + group[0]), int(group[3] + group[2]), (int(group[4]) - 1) % 10


def tesseract(
    image: Path,
    *,
    psm: int,
    language: str,
    tessdata: Path | None,
    output: str = "txt",
) -> str:
    environment = os.environ.copy()
    if tessdata:
        environment["TESSDATA_PREFIX"] = str(tessdata)
    command = [
        "tesseract",
        str(image),
        "stdout",
        "-l",
        language,
        "--psm",
        str(psm),
    ]
    if output == "tsv":
        command.append("tsv")
    result = subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True,
        env=environment,
    )
    return result.stdout


def locate_rows(
    page: Path, *, language: str, tessdata: Path | None
) -> tuple[float, float]:
    """Return a robust ``top_y = intercept + slope * row`` fit."""

    tsv = tesseract(page, psm=6, language=language, tessdata=tessdata, output="tsv")
    first, last = ((10, 54) if int(page.stem[2:]) % 2 == 0 else (55, 99))
    observations: list[tuple[int, int]] = []
    for record in csv.DictReader(io.StringIO(tsv), delimiter="\t"):
        text = record["text"].strip().strip(".,")
        if (
            text.isdigit()
            and int(record["left"]) < 80
            and first <= int(text) <= last
        ):
            observations.append((int(text), int(record["top"])))

    slopes = [
        (y2 - y1) / (row2 - row1)
        for row1, y1 in observations
        for row2, y2 in observations
        if row2 > row1 and 13.0 <= (y2 - y1) / (row2 - row1) <= 17.0
    ]
    if slopes:
        slope = statistics.median(slopes)
        intercept = statistics.median(y - slope * row for row, y in observations)
        return intercept, slope

    # Some scans have handwritten-looking row figures that OCR cannot parse.
    # Find the 45-row baseline directly from the ink projection in the narrow
    # left margin containing those figures.
    image = Image.open(page).convert("L")
    ink = [
        sum(image.getpixel((x, y)) < 160 for x in range(45, 78))
        for y in range(image.height)
    ]
    candidates = []
    for slope_hundredths in range(1400, 1610):
        candidate_slope = slope_hundredths / 100
        for top_tenths in range(650, 951):
            top = top_tenths / 10
            score = sum(
                sum(ink[round(top + candidate_slope * offset) : round(top + candidate_slope * offset) + 10])
                for offset in range(45)
            )
            candidates.append((score, top, candidate_slope))
    _, first_top, slope = max(candidates)
    intercept = first_top - slope * first
    return intercept, slope


def crop_cell(
    image: Image.Image,
    *,
    row: int,
    column: int,
    intercept: float,
    slope: float,
) -> Image.Image:
    displayed_column = column % 5
    # Start a little before each printed column.  Tighter bounds clip initial
    # letters on several pages and make OCR prefer spillover from the
    # following column.
    x_edges = (55, 155, 255, 350, 450, image.width)
    top = round(intercept + slope * row) - 3
    bottom = round(intercept + slope * row) + 14
    cell = image.crop((x_edges[displayed_column], top, x_edges[displayed_column + 1], bottom))
    return cell.resize((cell.width * 5, cell.height * 5))


def make_contact_sheet(crops: list[tuple[str, str, Image.Image]], path: Path) -> None:
    width, row_height = 700, 115
    sheet = Image.new("L", (width, row_height * len(crops)), "white")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=16)
    for index, (label, result, crop) in enumerate(crops):
        top = index * row_height
        draw.text((5, top + 5), f"{label}: {result}", fill="black", font=font)
        sheet.paste(crop, (5, top + 28))
    sheet.save(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--language", default="fra")
    parser.add_argument("--tessdata", type=Path)
    parser.add_argument("--output", type=Path, default=Path("/tmp/ls-codebook-cells"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    groups = sorted(
        {
            group
            for message in GROUPS.values()
            for group in message
            if len(group) == 5
        }
    )
    by_page: defaultdict[int, list[tuple[str, int, int]]] = defaultdict(list)
    for group in groups:
        page, row, column = coordinates(group)
        by_page[page].append((group, row, column))

    results = []
    contact_crops = []
    with tempfile.TemporaryDirectory(prefix="ls-codebook-") as temporary:
        temp = Path(temporary)
        for page_number, requests in sorted(by_page.items()):
            page_path = PAGES / f"PA{page_number}.png"
            intercept, slope = locate_rows(
                page_path, language=args.language, tessdata=args.tessdata
            )
            image = Image.open(page_path).convert("L")
            for group, row, column in requests:
                cell = crop_cell(
                    image,
                    row=row,
                    column=column,
                    intercept=intercept,
                    slope=slope,
                )
                cell_path = temp / f"{group}.png"
                cell.save(cell_path)
                reading = " ".join(
                    tesseract(
                        cell_path,
                        psm=7,
                        language=args.language,
                        tessdata=args.tessdata,
                    ).split()
                )
                label = f"{group} -> p{page_number} r{row} c{column}"
                results.append((group, page_number, row, column, reading))
                contact_crops.append((label, reading, cell))

    with (args.output / "ocr.tsv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("group", "page", "row", "column", "ocr"))
        writer.writerows(results)
    for start in range(0, len(contact_crops), 20):
        make_contact_sheet(
            contact_crops[start : start + 20],
            args.output / f"contact-{start // 20 + 1:02d}.png",
        )
    print(args.output / "ocr.tsv")


if __name__ == "__main__":
    main()
