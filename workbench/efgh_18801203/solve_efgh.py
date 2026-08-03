#!/usr/bin/env python3
"""Verify and decipher the source-unsolved EFGH ad of 1880-12-03."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18801203-EFGH"
IDENTIFIER = "EFGH"
SOURCE = ROOT / "archive/1880/18801203-EFGH.jpg"
SOURCE_SHA256 = "38e55f41d45a8f2c183158a90d5394ce55cde518229b6d4c5d3c97dd6feddd1a"
ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional French alphabet without w
CIPHERTEXT = "xkuehf. z. fkq, pzmzqghqul zefhu. Jul. f. z fkq,"


def transform(text: str) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in ALPHABET:
            plain = ALPHABET[-1 - ALPHABET.index(folded)]
            output.append(plain.upper() if character.isupper() else plain)
        else:
            output.append(character)
    return "".join(output)


def verify_eligibility() -> None:
    records = [
        json.loads(line)
        for line in (ROOT / "archive/records.jsonl").read_text().splitlines()
    ]
    family = [record for record in records if record["identifier"] == IDENTIFIER]
    assert len(family) == 1
    assert family[0]["record_id"] == RECORD_ID
    assert family[0]["status"] == "unsolved"
    assert not family[0]["cipher_details"]
    assert not family[0]["solution_or_note"]
    assert family[0]["image_sha256"] == SOURCE_SHA256


def main() -> None:
    verify_eligibility()
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    literal = transform(CIPHERTEXT)
    expected = "coeurt. a. toi, jamaisrien autre. Pen. t. a toi,"
    assert literal == expected
    assert transform(transform(CIPHERTEXT)) == CIPHERTEXT
    print(CIPHERTEXT)
    print("  literal:", literal)
    print(
        "  reading: Cœur t[oujours] à toi, jamais rien autre. "
        "Pen[sée] t[oujours] à toi."
    )


if __name__ == "__main__":
    main()
