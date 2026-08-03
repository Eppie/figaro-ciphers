#!/usr/bin/env python3
"""Verify the vowel cipher in the source-unsolved PIERRE ad of 1896-12-19."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18961219-Pierre"
IDENTIFIER = "Pierre"
SOURCE = ROOT / "archive/1896/18961219-Pierre.jpg"
SOURCE_SHA256 = "e1b75bfda2ff4d500e1ac2730cf896417fe87300974e5f182ee372993656bd67"
CIPHERTEXT = (
    "Kndkspfnsbblf tf vpkr fn pfrspnnf mbks npn ppxr d'bntkn tf "
    "sxpplkf ppxr lb trpkskfmf fpks fkxfr rfndfz vpxs."
)
PLAINTEXT = (
    "Indispensable te voir en personne mais non pour d'antin te "
    "supplie pour la troisieme fois fixer rendez vous."
)
VOWEL_TABLE = {"a": "b", "e": "f", "i": "k", "o": "p", "u": "x"}


def encrypt(text: str) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        cipher = VOWEL_TABLE.get(folded, folded)
        output.append(cipher.upper() if character.isupper() else cipher)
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
    assert encrypt(PLAINTEXT) == CIPHERTEXT
    print("plain: ", PLAINTEXT)
    print("cipher:", encrypt(PLAINTEXT))


if __name__ == "__main__":
    main()
