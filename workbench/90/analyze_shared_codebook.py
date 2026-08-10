#!/usr/bin/env python3
"""Reproduce the 77/90 codebook link and its 1879 antecedents.

This is a structural audit, not a decoder.  It normalizes every four- or
five-digit token to five digits, verifies the bounded final coordinate, and
reports exact group intersections.  The related 5225/444 records are read
from the canonical corpus transcription rather than copied here.
"""

from __future__ import annotations

import csv
from pathlib import Path
import re
import sys


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent / "77"))
sys.path.insert(0, str(HERE))

import solve_77  # noqa: E402
import solve_90  # noqa: E402


CODE_GROUP = re.compile(r"(?<!\d)\d{4,5}(?!\d)")
# The canonical 1879 corpus marks damaged digits with ``?``/``#``.  The
# related-family comparison omits tokens adjacent to either marker.
UNAMBIGUOUS_CODE_GROUP = re.compile(r"(?<![\d?#])\d{4,5}(?![\d?#])")
RELATED_IDENTIFIERS = {"5225", "444"}


def normalized(
    texts: list[str], pattern: re.Pattern[str] = CODE_GROUP
) -> list[str]:
    return [
        match.group().zfill(5)
        for text in texts
        for match in pattern.finditer(text)
    ]


def related_groups() -> list[str]:
    path = ROOT / "corpus" / "transcriptions" / "1879.tsv"
    with path.open(newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t")
        texts = [
            row["ciphertext"]
            for row in rows
            if row["identifier"] in RELATED_IDENTIFIERS
        ]
    return normalized(texts, UNAMBIGUOUS_CODE_GROUP)


def describe(label: str, groups: list[str]) -> None:
    distinct = set(groups)
    prefixes = {group[:3] for group in distinct}
    suffixes = [int(group[-2:]) for group in groups]
    print(
        f"{label}: {len(groups)} tokens; {len(distinct)} groups; "
        f"{len(prefixes)} prefixes; suffix {min(suffixes):02d}..{max(suffixes):02d}"
    )


def main() -> None:
    groups_77 = normalized(list(solve_77.TRANSCRIPTIONS.values()))
    groups_90 = normalized(list(solve_90.TRANSCRIPTIONS.values()))
    related = related_groups()

    describe("77", groups_77)
    describe("90 (source-unsolved only)", groups_90)
    describe("5225/444", related)
    describe("union", groups_77 + groups_90 + related)

    shared = sorted(set(groups_77) & set(groups_90))
    antecedent_overlap = sorted(set(related) & (set(groups_77) | set(groups_90)))
    print("77 ∩ 90:", " ".join(shared))
    print("5225/444 ∩ (77 ∪ 90):", " ".join(antecedent_overlap))

    assert len(shared) == 11
    assert max(int(group[-2:]) for group in groups_77 + groups_90 + related) < 50
    assert set(solve_90.TRANSCRIPTIONS).isdisjoint(solve_90.SOURCE_SOLVED_EXCLUSIONS)


if __name__ == "__main__":
    main()
