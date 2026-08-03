#!/usr/bin/env python3
"""Verify and decipher the source-unsolved 57 E ad of 1896-09-09."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18960909-57E"
IDENTIFIER = "57E"
SOURCE = ROOT / "archive/1896/18960909-57E.jpg"
SOURCE_SHA256 = "d54def08aa250e983cd2aa0bbebc610dbc266534af475da3119d0806942da6fb"
ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional French alphabet without w
CIPHERTEXT = "qtostqd. ss. dvokhb."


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
    literal = shift(CIPHERTEXT, 1)
    assert literal == "rupture. tt. explic."
    assert shift(literal, -1) == CIPHERTEXT
    print(CIPHERTEXT)
    print("  literal:", literal)


if __name__ == "__main__":
    main()
