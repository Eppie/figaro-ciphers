#!/usr/bin/env python3
"""Analyze manually verified MIG/BMA numerical phrases.

The canonical 19 early MIG transcriptions come from corpus/transcriptions/1887.tsv.
Later image-checked material is kept in verified-sequences.tsv.  Clear words and
ordinary numbered replies are excluded before the transition inventory.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUN = re.compile(r"((\d)\2*)")


def early_sequences() -> list[tuple[str, str]]:
    path = ROOT / "corpus" / "transcriptions" / "1887.tsv"
    rows: list[tuple[str, str]] = []
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["identifier"] != "MIG":
                continue
            # Text in angle brackets is literal plaintext. Roman III is not a
            # digit group and therefore disappears naturally here.
            cipher_only = re.sub(r"<[^>]*>", "|", row["ciphertext"])
            groups = re.findall(r"\d+", cipher_only)
            rows.append((row["record_id"], "|".join(groups)))
    return rows


def later_sequences() -> list[tuple[str, str]]:
    path = HERE / "verified-sequences.tsv"
    with path.open(encoding="utf-8", newline="") as handle:
        return [(row["record_id"], row["sequence"]) for row in csv.DictReader(handle, delimiter="\t")]


def collapsed(sequence: str) -> str:
    digits = re.sub(r"\D", "", sequence)
    return "".join(match.group(2) for match in RUN.finditer(digits))


def main() -> None:
    rows = early_sequences() + later_sequences()
    ad_starts: Counter[str] = Counter()
    ad_ends: Counter[str] = Counter()
    group_starts: Counter[str] = Counter()
    group_ends: Counter[str] = Counter()
    transitions: Counter[str] = Counter()
    glyphs: Counter[str] = Counter()
    run_lengths: Counter[tuple[str, int]] = Counter()

    for _record_id, sequence in rows:
        digits = re.sub(r"\D", "", sequence)
        if not digits:
            continue
        ad_contour = collapsed(sequence)
        ad_starts[ad_contour[0]] += 1
        ad_ends[ad_contour[-1]] += 1
        glyphs.update(digits)
        # Bars separate printed groups, often with punctuation or clear words
        # between them.  Do not invent a transition across those boundaries.
        for group in re.findall(r"\d+", sequence):
            contour = collapsed(group)
            group_starts[contour[0]] += 1
            group_ends[contour[-1]] += 1
            transitions.update(a + b for a, b in zip(contour, contour[1:]))
            run_lengths.update((match.group(2), len(match.group(1))) for match in RUN.finditer(group))

    print(f"verified ads: {len(rows)}")
    print(f"verified digit glyphs: {sum(glyphs.values())}")
    print("glyphs:", " ".join(f"{digit}={count}" for digit, count in glyphs.most_common()))
    print("ad starts:", " ".join(f"{digit}={count}" for digit, count in ad_starts.most_common()))
    print("ad ends:", " ".join(f"{digit}={count}" for digit, count in ad_ends.most_common()))
    print("group starts:", " ".join(f"{digit}={count}" for digit, count in group_starts.most_common()))
    print("group ends:", " ".join(f"{digit}={count}" for digit, count in group_ends.most_common()))
    print("within-group collapsed transitions:")
    for transition, count in transitions.most_common():
        print(f"  {transition}: {count}")
    print("most common runs:")
    for (digit, length), count in run_lengths.most_common(20):
        print(f"  {digit}^{length}: {count}")


if __name__ == "__main__":
    main()
