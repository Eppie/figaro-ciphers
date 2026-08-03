#!/usr/bin/env python3
"""Verify and decipher the source-unsolved Al advertisement of 1896-08-02."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18960802-Al"
IDENTIFIER = "Al"
SOURCE = ROOT / "archive/1896/18960802-Al.jpg"
SOURCE_SHA256 = "429593273467b4ae2119acc7e816c63053eb5bd250b53ea5adcf395c244f63c5"
ALPHABET = "abcdefghijklmnopqrstuvxyz"

CIPHER_SPANS = (
    "tgr htcp",
    "Cnkeg",
    "ngvvtg nxpfk",
    (
        "fkhhkexnvgu fg eqttgurqpftg lg vckog ctfgoogpv gv pg "
        "rgpug sxc vgk lg vcfqtg"
    ),
)


def decrypt(text: str) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in ALPHABET:
            plain = ALPHABET[(ALPHABET.index(folded) - 2) % len(ALPHABET)]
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
    plaintexts = tuple(decrypt(span) for span in CIPHER_SPANS)
    assert plaintexts == (
        "rep fran",
        "Alice",
        "lettre lundi",
        (
            "difficultes de correspondre je taime ardemment et ne "
            "pense qua tei je tadore"
        ),
    )
    for cipher, plain in zip(CIPHER_SPANS, plaintexts):
        print(f"{cipher}\n  -> {plain}")


if __name__ == "__main__":
    main()
