#!/usr/bin/env python3
"""Verify and decipher the source-unsolved 97 ad of 1888-08-12."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18880812-97"
IDENTIFIER = "97"
SOURCE = ROOT / "archive/1888/18880812-97.jpg"
SOURCE_SHA256 = "534e18a2e77b63f5ad78024240dba79c9edfa2646f0edde7e2d72de001279ec2"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CIPHERTEXT = "Cpre mlgle ltpnzyqt g e m dt xlv w otc e pxm alc"
EXPECTED = "Regt bavat aieconfi v t b si mak l dir t emb par"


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
    literal = shift(CIPHERTEXT, -11)
    assert literal == EXPECTED
    assert shift(literal, 11) == CIPHERTEXT
    print(CIPHERTEXT)
    print("  literal:", literal)


if __name__ == "__main__":
    main()
