#!/usr/bin/env python3
"""Extract article headings from the preserved Larousse 1874 transcription.

Wikisource represents dictionary article headings as bold text at the start of
a paragraph.  A paragraph can contain additional bold phrases, but only the
leading bold span is the article heading and therefore receives one ordinal.
"""

from __future__ import annotations

import argparse
import csv
import html
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path


NOINCLUDE_RE = re.compile(r"<noinclude>.*?</noinclude>", re.DOTALL)
LEADING_NOISE_RE = re.compile(
    r"^(?:\s|<nowiki\s*/>|<!--.*?-->|"
    r"\{\{(?:corr|Dclf-?)(?:\|[^{}]*)?\}\})*",
    re.DOTALL | re.IGNORECASE,
)
BOLD_HEADING_RE = re.compile(r"^'{3}(.+?)'{3}", re.DOTALL)
TEMPLATE_RE = re.compile(r"\{\{([^{}]+)\}\}")
LINK_RE = re.compile(r"\[\[(?:[^|\]]+\|)?([^\]]+)\]\]")
TAG_RE = re.compile(r"<[^>]+>")


@dataclass(frozen=True)
class Entry:
    ordinal: int
    scan_page: int
    heading_markup: str
    heading: str


def flatten_markup(text: str) -> str:
    """Reduce the small amount of wiki markup found inside entry headings."""

    def replace_template(match: re.Match[str]) -> str:
        fields = match.group(1).split("|")
        name = fields[0].strip().casefold()
        if name == "corr":
            return (fields[2] if len(fields) > 2 else fields[-1]).strip()
        if len(fields) > 1:
            return fields[-1].strip()
        return ""

    previous = None
    while previous != text:
        previous = text
        text = TEMPLATE_RE.sub(replace_template, text)
    text = LINK_RE.sub(r"\1", text)
    text = TAG_RE.sub("", text)
    text = text.replace("''", "")
    return " ".join(html.unescape(text).split())


def normalized(text: str) -> str:
    return "".join(
        character
        for character in unicodedata.normalize("NFKD", text).casefold()
        if not unicodedata.combining(character)
    )


def extract_entries(source: Path) -> list[Entry]:
    candidates: list[tuple[int, str, str]] = []
    for path in sorted(source.glob("*.wiki")):
        scan_page = int(path.stem)
        text = NOINCLUDE_RE.sub("", path.read_text(encoding="utf-8"))
        for paragraph in re.split(r"\n\s*\n", text):
            paragraph = LEADING_NOISE_RE.sub("", paragraph.strip())
            match = BOLD_HEADING_RE.match(paragraph)
            if not match:
                continue
            heading_markup = match.group(1)
            heading = flatten_markup(heading_markup)
            candidates.append((scan_page, heading_markup, heading))

    return [
        Entry(
            ordinal=ordinal,
            scan_page=scan_page,
            heading_markup=heading_markup,
            heading=heading,
        )
        for ordinal, (scan_page, heading_markup, heading) in enumerate(candidates)
    ]


def write_tsv(entries: list[Entry], destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow(["ordinal", "block", "offset", "code", "scan_page", "heading"])
        for entry in entries:
            block, offset = divmod(entry.ordinal, 50)
            writer.writerow(
                [
                    entry.ordinal,
                    f"{block:03d}",
                    f"{offset:02d}",
                    f"{block:03d}{offset:02d}",
                    entry.scan_page,
                    entry.heading,
                ]
            )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--source",
        type=Path,
        default=Path(
            "research/sources/dictionary-candidates/"
            "larousse-1874/wikisource-pages"
        ),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("workbench/90/larousse-1874-headwords.tsv"),
    )
    args = parser.parse_args()

    entries = extract_entries(args.source)
    write_tsv(entries, args.output)
    print(f"extracted {len(entries)} entry headings")

    for code, expected in {
        "01026": "adorer",
        "01310": "affliger",
        "01524": "aimer",
        "49609": "pensée",
        "55613": "quitter",
        "70119": "vie",
    }.items():
        ordinal = int(code[:3]) * 50 + int(code[3:])
        if ordinal < len(entries):
            entry = entries[ordinal]
            print(
                f"{code} -> #{ordinal} {entry.heading!r} "
                f"(scan page {entry.scan_page}; expected {expected!r})"
            )
        else:
            print(f"{code} -> #{ordinal} is beyond the transcribed run")

    for expected in ("adorer", "affliger", "aimer", "pensée", "quitter", "vie"):
        matches = [
            entry
            for entry in entries
            if normalized(expected) == normalized(entry.heading.split(",", 1)[0])
        ]
        print(
            f"{expected}: "
            + ", ".join(
                f"#{entry.ordinal}/"
                f"{entry.ordinal // 50:03d}{entry.ordinal % 50:02d}"
                f"/scan {entry.scan_page}"
                for entry in matches
            )
        )


if __name__ == "__main__":
    main()
