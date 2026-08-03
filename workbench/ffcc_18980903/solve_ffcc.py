#!/usr/bin/env python3
"""Verify and decipher the source-unsolved FFCC ad of 1898-09-03."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18980903-FFCC"
IDENTIFIER = "FFCC"
SOURCE = ROOT / "archive/1898/18980903-FFCC.jpg"
SOURCE_SHA256 = "f30532160720ef8606448df0ae67d46738016ec93f5c7d84555a32cb1d7b151d"
ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional French alphabet without w
CIPHERTEXT = "Xfxjhtaxz. hqjxrtsz js fxltssj. Tds."


def shift(text: str, amount: int) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in ALPHABET:
            value = ALPHABET[(ALPHABET.index(folded) + amount) % len(ALPHABET)]
            output.append(value.upper() if character.isupper() else value)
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
    literal = shift(CIPHERTEXT, -5)
    expected = "Rarecourt. clermont en argonne. Oyn."
    assert literal == expected
    assert shift(literal, 5) == CIPHERTEXT
    print(CIPHERTEXT)
    print("  literal:", literal)
    print("  reading: Rarécourt. Clermont-en-Argonne. Oyn.")


if __name__ == "__main__":
    main()
