#!/usr/bin/env python3
"""Verify and decipher the source-unsolved L.L. ad of 1896-10-04."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18961004-LL"
IDENTIFIER = "LL"
SOURCE = ROOT / "archive/1896/18961004-LL.jpg"
SOURCE_SHA256 = "67dd35da838b590ebbe4b12a2dc2c8ef92a4725c81fbe8788ee8e25acfcaa3a9"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CIPHERTEXT = "Gphtgkpf. eqo-Gze. oxhn-Cfqt."
EXPECTED = "Enfreind. com-Exc. mvfl-Ador."


def shift(text: str, amount: int) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in ALPHABET:
            value = ALPHABET[(ALPHABET.index(folded) + amount) % 26]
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
    record = family[0]
    assert record["record_id"] == RECORD_ID
    assert record["status"] == "unsolved"
    assert not record["cipher_details"]
    assert not record["solution_or_note"]
    assert record["image_sha256"] == SOURCE_SHA256


def main() -> None:
    verify_eligibility()
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    literal = shift(CIPHERTEXT, -2)
    assert literal == EXPECTED
    assert shift(literal, 2) == CIPHERTEXT
    print(CIPHERTEXT)
    print("  literal:", literal)


if __name__ == "__main__":
    main()
