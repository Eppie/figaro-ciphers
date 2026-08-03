#!/usr/bin/env python3
"""Screen an Internet Archive DjVuXML dictionary against 77/90 addresses.

The final two digits of every verified 77/90 group lie between 00 and 49.
Two closely related layouts remain under test: ``BBB`` may be a printed page
with ``EE`` as a line/entry, or the full group may be an alphabetical ordinal
split into blocks of fifty (``BBB * 50 + EE``).  This utility extracts probable
headwords from dictionaries whose OCR represents each entry as a DjVuXML
paragraph and can screen either interpretation.

Its output is only a locating aid: OCR omissions and false positives must be
checked against page images before an edition can be accepted.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import unicodedata
import xml.etree.ElementTree as ET


ADDRESS = re.compile(r"^\d{4,5}$")
HEADWORD = re.compile(
    r"^[A-ZÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸÆŒ0-9][A-ZÀÂÄÇÉÈÊËÎÏÔÖÙÛÜŸÆŒ0-9'’\-*]+[,.;:]$"
)


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKD", value)
    value = "".join(character for character in value if not unicodedata.combining(character))
    return value.upper().replace("Œ", "OE").replace("Æ", "AE")


def printed_pages(path: Path) -> dict[int, str]:
    payload = json.loads(path.read_text())
    pages = payload.get("pages")
    if pages is None:
        pages = payload["page_numbers"]["pages"]
    return {
        int(page["leafNum"]): str(page.get("pageNumber", ""))
        for page in pages
    }


def probable_headwords(xml_path: Path, pages_path: Path) -> list[tuple[str, int, str]]:
    pages = printed_pages(pages_path)
    root = ET.parse(xml_path)
    entries: list[tuple[str, int, str]] = []

    for leaf, page in enumerate(root.findall(".//OBJECT")):
        printed_page = pages.get(leaf, "")
        if not printed_page.isdecimal():
            continue

        for paragraph in page.findall(".//PARAGRAPH"):
            words = paragraph.findall(".//WORD")
            if not words:
                continue
            token = (words[0].text or "").strip()
            if not HEADWORD.match(token):
                continue
            headword = token.rstrip(",.;:")
            # Running headers are bare letter sequences and fail HEADWORD.  This
            # catches the common OCR corruption in which a page number is glued
            # to a three-letter header.
            if headword.isdecimal() or len(headword) < 2:
                continue
            entries.append((headword, leaf, printed_page))

    return entries


def ordinal(group: str) -> int:
    padded = group.zfill(5)
    return int(padded[:3]) * 50 + int(padded[3:])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("xml", type=Path)
    parser.add_argument("pages", type=Path)
    parser.add_argument("groups", nargs="+")
    parser.add_argument("--radius", type=int, default=3)
    parser.add_argument(
        "--coordinate-pages",
        action="store_true",
        help="treat BBB as a printed page and EE as an entry on that page",
    )
    parser.add_argument(
        "--page-offset",
        type=int,
        default=0,
        help="add this offset to BBB in --coordinate-pages mode",
    )
    args = parser.parse_args()

    entries = probable_headwords(args.xml, args.pages)
    print(f"{len(entries)} probable OCR headwords")
    for group in args.groups:
        if not ADDRESS.match(group):
            parser.error(f"not a four- or five-digit address: {group}")
        padded = group.zfill(5)
        block, entry = int(padded[:3]), int(padded[3:])
        if args.coordinate_pages:
            page = str(block + args.page_offset)
            page_entries = [
                item for item in entries
                if item[2] == page
            ]
            print(
                f"\n{padded} -> printed p.{page}, entry {entry} "
                "(zero-based marker)"
            )
            start = max(0, entry - args.radius)
            stop = min(len(page_entries), entry + args.radius + 1)
            for index in range(start, stop):
                headword, leaf, printed_page = page_entries[index]
                marker = ">" if index == entry else " "
                print(
                    f"{marker} {index:02d} (one-based {index + 1:02d})  "
                    f"p.{printed_page:<4} leaf {leaf:<4} {headword}"
                )
            continue

        target = ordinal(group)
        print(f"\n{padded} -> ordinal {target}")
        start = max(0, target - args.radius)
        stop = min(len(entries), target + args.radius + 1)
        for index in range(start, stop):
            headword, leaf, printed_page = entries[index]
            marker = ">" if index == target else " "
            print(
                f"{marker} {index:05d}  p.{printed_page:<4} "
                f"leaf {leaf:<4} {headword}"
            )


if __name__ == "__main__":
    main()
