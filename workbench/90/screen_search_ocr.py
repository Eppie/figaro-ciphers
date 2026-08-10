#!/usr/bin/env python3
"""Locate diagnostic words by scan leaf and printed page in retained OCR.

Internet Archive's compressed search text is accompanied by an index whose
first two fields give the character span belonging to each scan leaf.  This
utility maps exact OCR word hits back to those leaves and to the printed page
labels retained in ``*-pages.json`` or ``*-meta.json``.

The result is a locating aid, not a dictionary lookup: occurrences in running
definitions are included, and all promising hits must be checked in the scan.
"""

from __future__ import annotations

import argparse
from bisect import bisect_right
import gzip
import json
from pathlib import Path
import re
import unicodedata


def fold(value: str) -> str:
    return "".join(
        character
        for character in unicodedata.normalize("NFKD", value).casefold()
        if not unicodedata.combining(character)
    )


def fold_with_positions(value: str) -> tuple[str, list[int]]:
    characters: list[str] = []
    positions: list[int] = []
    for position, original in enumerate(value):
        normalized = fold(original)
        characters.extend(normalized)
        positions.extend([position] * len(normalized))
    return "".join(characters), positions


def find_one(directory: Path, *suffixes: str) -> Path:
    """Find one IA derivative despite old/new derivative naming schemes."""

    matches = {
        match
        for suffix in suffixes
        for match in directory.glob("*" + suffix)
    }
    if len(matches) != 1:
        expected = " or ".join(f"*{suffix}" for suffix in suffixes)
        raise SystemExit(
            f"expected one {expected} in {directory}, found {len(matches)}"
        )
    return matches.pop()


def page_labels(directory: Path, leaf_count: int) -> dict[int, str]:
    page_files = list(directory.glob("*-pages.json")) + list(
        directory.glob("*_page_numbers.json")
    )
    if page_files:
        payload = json.loads(page_files[0].read_text())
        pages = payload.get("pages") or payload["page_numbers"]["pages"]
    else:
        metadata = json.loads(
            find_one(directory, "-meta.json", "_meta.json").read_text()
        )
        pages = metadata["page_numbers"]["pages"]
    labels = {
        int(page["leafNum"]): str(page.get("pageNumber", ""))
        for page in pages
    }
    return {leaf: labels.get(leaf, "") for leaf in range(leaf_count)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("words", nargs="+")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument(
        "--summary",
        action="store_true",
        help="print only the nearest printed-page hit for each word=page target",
    )
    args = parser.parse_args()

    with gzip.open(
        find_one(
            args.directory,
            "-search.txt.gz",
            "_hocr_searchtext.txt.gz",
        ),
        "rt",
    ) as stream:
        text = stream.read()
    with gzip.open(
        find_one(
            args.directory,
            "-index.json.gz",
            "_hocr_pageindex.json.gz",
        ),
        "rt",
    ) as stream:
        index = json.load(stream)

    starts = [int(row[0]) for row in index]
    labels = page_labels(args.directory, len(index))
    folded, original_positions = fold_with_positions(text)

    for specification in args.words:
        word, separator, expected_text = specification.partition("=")
        expected = int(expected_text) if separator else None
        pattern = re.compile(rf"(?<![a-z]){re.escape(fold(word))}(?![a-z])")
        if not args.summary:
            print(f"\n{word}" + (f" (target p.{expected})" if expected is not None else ""))
        hits = list(pattern.finditer(folded))
        located: list[tuple[int, re.Match[str]]] = []
        for match in hits:
            original_start = original_positions[match.start()]
            leaf = max(0, bisect_right(starts, original_start) - 1)
            located.append((leaf, match))
        if expected is not None:
            located.sort(
                key=lambda item: (
                    abs(int(labels[item[0]]) - expected)
                    if labels[item[0]].isdecimal()
                    else 1_000_000,
                    item[0],
                )
            )
        if args.summary:
            if located:
                leaf, match = located[0]
                page = labels[leaf]
                distance = (
                    int(page) - expected
                    if expected is not None and page.isdecimal()
                    else "?"
                )
                print(f"{word}\t{page}\t{distance}\tleaf {leaf}")
            else:
                print(f"{word}\t-\t-\tno OCR hit")
            continue
        for leaf, match in located[: args.limit]:
            original_start = original_positions[match.start()]
            original_end = original_positions[match.end() - 1] + 1
            left = max(0, original_start - 55)
            right = min(len(text), original_end + 80)
            snippet = " ".join(text[left:right].split())
            print(f"  leaf {leaf:4d}  printed {labels[leaf]:>5s}  {snippet}")
        if len(located) > args.limit:
            print(f"  ... {len(located) - args.limit} more hits")


if __name__ == "__main__":
    main()
