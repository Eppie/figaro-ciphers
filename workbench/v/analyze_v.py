#!/usr/bin/env python3
"""Verify the V/Loret boundary and print reproducible structural evidence.

This is an attribution and family-boundary analyzer, not a decipherer.  The
Loret chart itself has not been inspected, so no codeword-to-plaintext mapping
is asserted here.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
START = "1896-08-04"
V_END = "1896-10-14"
END = "1896-10-16"
CONTINUATIONS = {"18961015-A", "18961016-A"}
QUARANTINED = "18760305-V"

VOWELS = "aeiou"
MIDDLE_CONSONANTS = "bcdfgjklmnprstvxz"
CORE_ROOTS = ("lar", "dri", "fra", "mi", "er", "gal", "fle", "nu")
WEEKDAYS = {
    "ako": 0,
    "abo": 1,
    "aco": 2,
    "ado": 3,
    "afo": 4,
    "ago": 5,
    "ajo": 6,
}


def tokens(text: str) -> list[str]:
    return re.findall(r"[a-z]+", text.casefold())


def is_core_codeword(token: str) -> bool:
    return any(
        token.startswith(root)
        and len(token) == len(root) + 2
        and token[-2] in MIDDLE_CONSONANTS
        and token[-1] in VOWELS
        for root in CORE_ROOTS
    )


def read_records() -> dict[str, dict[str, object]]:
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as handle:
        return {
            record["record_id"]: record
            for record in map(json.loads, handle)
        }


def read_transcription() -> list[dict[str, str]]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def read_manifest() -> dict[str, tuple[str, Path]]:
    rows: dict[str, tuple[str, Path]] = {}
    for line in (HERE / "source-sha256.txt").read_text(encoding="utf-8").splitlines():
        digest, relative = line.split(maxsplit=1)
        source = (HERE / relative).resolve()
        rows[source.stem] = (digest, source)
    return rows


def verify_boundary(
    records: dict[str, dict[str, object]], rows: list[dict[str, str]]
) -> None:
    original = {
        record_id
        for record_id, record in records.items()
        if record["identifier"] in {"V", "b-V"}
        and START <= record["date"] <= V_END
    }
    assert len(original) == 54
    assert QUARANTINED not in original
    assert {records[record_id]["identifier"] for record_id in CONTINUATIONS} == {"A"}

    expected = original | CONTINUATIONS
    transcribed = {row["record_id"] for row in rows}
    assert len(rows) == len(transcribed) == len(expected) == 56
    assert transcribed == expected
    assert all(records[record_id]["status"] == "unsolved" for record_id in expected)
    assert min(records[record_id]["date"] for record_id in expected) == START
    assert max(records[record_id]["date"] for record_id in expected) == END


def verify_sources(
    records: dict[str, dict[str, object]], rows: list[dict[str, str]]
) -> None:
    manifest = read_manifest()
    expected = {row["record_id"] for row in rows}
    assert set(manifest) == expected
    for record_id, (digest, source) in manifest.items():
        record = records[record_id]
        assert source == (ROOT / "archive" / record["image_path"]).resolve()
        assert digest == record["image_sha256"]
        assert hashlib.sha256(source.read_bytes()).hexdigest() == digest


def verify_weekdays(rows: list[dict[str, str]]) -> None:
    checked = 0
    exceptions: list[str] = []
    for row in rows:
        message_tokens = tokens(row["ciphertext"])
        weekday_tokens = [token for token in message_tokens[:3] if token in WEEKDAYS]
        if not weekday_tokens:
            continue
        code = weekday_tokens[0]
        actual = date.fromisoformat(row["date"]).weekday()
        if WEEKDAYS[code] != actual:
            exceptions.append(row["record_id"])
        checked += 1
    assert checked == 45
    # The code names weekdays, but the ad can be printed after the referenced
    # or transmission day.  Forty of 45 legible A-groups equal publication
    # day; these five lag it (four by one day, 18960915 by three days).
    assert exceptions == [
        "18960811b-V",
        "18960915-V",
        "18960930-V",
        "18961003-V",
        "18961004-V",
    ]


def verify_continuations(rows: list[dict[str, str]]) -> tuple[set[str], dict[str, set[str]]]:
    original = [row for row in rows if row["record_id"] not in CONTINUATIONS]
    vocabulary = {
        token
        for row in original
        for token in tokens(row["ciphertext"])
        if is_core_codeword(token)
    }
    overlaps: dict[str, set[str]] = {}
    for row in rows:
        if row["record_id"] in CONTINUATIONS:
            overlaps[row["record_id"]] = set(tokens(row["ciphertext"])) & vocabulary
    assert overlaps == {
        "18961015-A": {"erbo", "fraja", "frapa", "galko", "lardo"},
        "18961016-A": {"frada", "frasa", "frata", "larco", "mijo", "mivo"},
    }

    # Sweep every built corpus transcription.  No other non-family ad shares
    # two diagnostic V tokens; the two adjacent A ads are the only hits.
    family_ids = {row["record_id"] for row in original}
    multi_hits: dict[str, set[str]] = {}
    for path in sorted((ROOT / "corpus/transcriptions").glob("*.tsv")):
        with path.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                if row["record_id"] in family_ids:
                    continue
                overlap = set(tokens(row["ciphertext"])) & vocabulary
                if len(overlap) >= 2:
                    multi_hits[row["record_id"]] = overlap
    assert multi_hits == overlaps
    return vocabulary, overlaps


def analyze_structure(rows: list[dict[str, str]]) -> dict[str, Counter[str]]:
    variants: dict[str, Counter[str]] = defaultdict(Counter)
    for row in rows:
        for token in tokens(row["ciphertext"]):
            for root in CORE_ROOTS:
                if (
                    token.startswith(root)
                    and len(token) == len(root) + 2
                    and token[-2] in MIDDLE_CONSONANTS
                    and token[-1] in VOWELS
                ):
                    variants[root][token[-2:]] += 1
                    break

    assert set(variants) == set(CORE_ROOTS)
    assert all(len(suffixes) >= 4 for suffixes in variants.values())
    assert sum(sum(counts.values()) for counts in variants.values()) == 507
    return variants


def main() -> None:
    records = read_records()
    rows = read_transcription()
    verify_boundary(records, rows)
    verify_sources(records, rows)
    verify_weekdays(rows)
    vocabulary, overlaps = verify_continuations(rows)
    variants = analyze_structure(rows)

    print("56 source-unsolved V/Loret-family ads verified (54 V/b-V + 2 A)")
    print("all source images match archive metadata and source-sha256.txt")
    print("weekday alphabet verified: Ako Monday through Ajo Sunday")
    print("adjacent continuation evidence:")
    for record_id in sorted(overlaps):
        print(f"  {record_id}: {', '.join(sorted(overlaps[record_id]))}")
    print(f"diagnostic core vocabulary: {len(vocabulary)} distinct codewords")
    print("observed stem variants (distinct suffixes / occurrences):")
    for root in CORE_ROOTS:
        counts = variants[root]
        print(f"  {root}: {len(counts):2d} / {sum(counts.values()):3d}")
    cells = len(MIDDLE_CONSONANTS) * len(VOWELS)
    print(f"one stem block: 17 x 5 = {cells} possible codegroups")
    print(f"capacity hypothesis: 12 tables x 4 blocks x {cells} = {12 * 4 * cells}")


if __name__ == "__main__":
    main()
