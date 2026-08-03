#!/usr/bin/env python3
"""Verify and decipher the source-unsolved SOUCI ad of 1882-01-12."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18820112-SOUCI"
IDENTIFIER = "SOUCI"
SOURCE = ROOT / "archive/1882/18820112-SOUCI.jpg"
SOURCE_SHA256 = "2b99d04f2dff8706ce4d9296fd9ef1ad284ec79c50c42529bd368bcb39888164"
ALPHABET = "abcdefghijklmnopqrstuvxyz"
CIPHERTEXT = "Keynqua jnzqslna mkq, zbna jqfqu luxhqdua jneg"


def decrypt(text: str) -> str:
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
    literal = decrypt(CIPHERTEXT)
    assert literal == "Oubliez plaignlz moi, aylz pitie necrivez plus"
    print(CIPHERTEXT)
    print("  literal:", literal)
    print("  corrected: Oubliez. Plaign(e)z-moi, ay(e)z pitie, necrivez plus.")


if __name__ == "__main__":
    main()
