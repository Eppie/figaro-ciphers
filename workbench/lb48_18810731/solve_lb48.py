#!/usr/bin/env python3
"""Verify and decipher the source-unsolved LB48 ad of 1881-07-31."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18810731-LB48"
IDENTIFIER = "LB48"
SOURCE = ROOT / "archive/1881/18810731-LB48.jpg"
SOURCE_SHA256 = "851a98ad4d4c75953c86919cb6050c564a8908ac75ba6014503093680969bb59"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CLEAR_PREFIX = "St-"
CIPHERTEXT = "Ezovib, xzfc, ifv wf szeiv, nzrhlm xzkrgzrmv Irasvi."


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
    assert family[0]["image_sha256"] == SOURCE_SHA256


def main() -> None:
    verify_eligibility()
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    literal = transform(CIPHERTEXT)
    expected = "Valery, caux, rue du havre, maison capitaine Rizher."
    assert literal == expected
    assert transform(transform(CIPHERTEXT)) == CIPHERTEXT
    print(CLEAR_PREFIX + CIPHERTEXT)
    print("  literal:", CLEAR_PREFIX + literal)
    print("  reading: St-Valéry, Caux, rue du Havre, maison capitaine Ri(c)her.")


if __name__ == "__main__":
    main()
