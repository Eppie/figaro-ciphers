#!/usr/bin/env python3
"""Verify source eligibility and the retained ANONYME research transcription."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18810701-ANONYME"
IDENTIFIER = "ANONYME"
SOURCE = ROOT / "archive/1881/18810701-ANONYME.jpg"
SOURCE_SHA256 = "5c4d10e073105160f4d18970c6ac3bbf572c119d8dd1f9d5920e3417eed16f75"
CIPHERTEXT = (
    "El bjd sjglh rkln kij, br hlbieala itpreti elnhd bsj, "
    "pteatevi grjxijh rtdlj"
)


def main() -> None:
    records = [
        json.loads(line)
        for line in (ROOT / "archive/records.jsonl").read_text().splitlines()
    ]
    family = [record for record in records if record["identifier"] == IDENTIFIER]
    assert len(family) == 1
    assert family[0]["record_id"] == RECORD_ID
    assert family[0]["status"] == "unsolved"
    assert family[0]["image_sha256"] == SOURCE_SHA256
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    assert sum(character.isalpha() for character in CIPHERTEXT) == 62
    print(CIPHERTEXT)
    print("62 image-checked ciphertext letters; exact system remains unknown")


if __name__ == "__main__":
    main()
