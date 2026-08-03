#!/usr/bin/env python3
"""Verify and mechanically decode the 20 source-unsolved AVRIL ads."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
ARCHIVE = ROOT / "archive"
RECORDS = ARCHIVE / "records.jsonl"

# Numerical symbol -> initial of the abbreviated clear word.
KEY = {
    1: "S",
    2: "L",
    3: "C",
    4: "D",
    5: "R",
    6: "P",
    8: "Q",
    9: "A",
    10: "J",
    12: "L",
    13: "M",
    14: "E",
    16: "B",
    17: "A",
    18: "V",
    19: "P",
    20: "T",
    21: "D",
    22: "T",
}

# Strings are already-clear words/fragments; integers are cipher symbols.
ADS = {
    "1887-03-03": [10, 22, 16, 16, 1, 22, 19, 22, 5, 13, 16, 3],
    "1887-03-31": ["Souvenir", 10, 22, 5, 21, 2, 4, 1],
    "1887-04-18": ["Les", "jours", 19, 12, 12, 4, 22],
    "1887-05-19": [13, 16, 5, 20, 1, 22],
    "1887-08-05": ["Souvenir", 13, 22, "n'est", 16, 8, 12, 4, 22],
    "1887-12-12": [13, 13, 3, "je", 22, 3, 20, 3, 4, 2],
    "1888-01-27": [13, 16, "votre", 1, 12, 4, 16, 22, 3, 22, 1],
    "1888-02-12": [20, 5, 10, 1, 3, 10, 1, 22, 4, 1, 20],
    "1888-04-15": [20, 5, 13, 19, 16, 1, 3, "en", 13],
    "1888-08-28": [20, 5, 12, 16, 1, 4, 6],
    "1889-04-09": [3, 1, 20, 19, "me", 19, 16],
    "1889-05-10": [10, 20, 19, 18, "de", 20],
    "1889-07-26": [20, "es", 3, 5, 9, 20, 19, 9, "retour", 16],
    "1889-11-20": [13, 3, 13, 13, 3, "est", 20, 1, 20],
    "1890-10-07": [13, 3, 5, 1, 22, "DE", 16, 3, 4, 12],
    "1891-07-29": [13, 2, "a", 13, 14, 4, 13, 4, 13, 3],
    "1891-08-05": [18, 13, 20, 16, 14, 1, 20, 1],
    "1892-04-10": [20, 19, "ne", 13, 17, 10],
    "1892-10-25": [10, 3, "que", 20, 14, 13, 1, 16],
    "1893-01-01": [13, 3, 5, 20, "A", 20],
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def decode(parts: list[int | str]) -> str:
    return " ".join(KEY[item] if isinstance(item, int) else item for item in parts)


def main() -> None:
    records = [json.loads(line) for line in RECORDS.read_text().splitlines()]
    eligible = {
        record["date"]: record
        for record in records
        if record.get("identifier") == "AVRIL"
        and record.get("status") == "unsolved"
    }

    assert set(eligible) == set(ADS), (
        "AVRIL eligibility drift",
        sorted(set(eligible) - set(ADS)),
        sorted(set(ADS) - set(eligible)),
    )
    assert len(eligible) == 20

    excluded = [
        record
        for record in records
        if record.get("identifier") == "AVRIL"
        and record.get("date") == "1886-07-30"
    ]
    assert len(excluded) == 1 and excluded[0]["status"] == "solved"

    used = {
        item
        for parts in ADS.values()
        for item in parts
        if isinstance(item, int)
    }
    assert used == set(KEY), (sorted(used), sorted(KEY))
    assert used.isdisjoint({7, 11, 15})

    for date, parts in ADS.items():
        record = eligible[date]
        image = ARCHIVE / record["image_path"]
        assert image.is_file(), image
        assert sha256(image) == record["image_sha256"], image
        assert all(not isinstance(item, int) or item in KEY for item in parts)
        print(f"{date}\t{record['record_id']}\t{decode(parts)}")

    print(f"\nVerified and decoded {len(ADS)} source-unsolved AVRIL ads.")


if __name__ == "__main__":
    main()

