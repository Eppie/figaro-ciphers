#!/usr/bin/env python3
"""Verify and decipher the source-unsolved FIN ad of 1888-10-28."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18881028-Fin"
IDENTIFIER = "Fin"
SOURCE = ROOT / "archive/1888/18881028-Fin.jpg"
SOURCE_SHA256 = "e21343b6e56d7071c39d9935a9d3dd81a4b3bb124c88f8cdc584c9983d51c15e"
ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional French alphabet without w
CIPHERTEXT = (
    "tfsb jnq ot xpjs'bq ejo ubdi tpsujs 6 i tfsbj efxbo 21 tfs bvt "
    "nfsd 10 i sv E fo u db 3 i pr."
)


def decrypt(text: str) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in ALPHABET:
            plain = ALPHABET[(ALPHABET.index(folded) - 1) % len(ALPHABET)]
            output.append(plain.upper() if character.isupper() else plain)
        else:
            output.append(character)
    return "".join(output)


def encrypt(text: str) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in ALPHABET:
            cipher = ALPHABET[(ALPHABET.index(folded) + 1) % len(ALPHABET)]
            output.append(cipher.upper() if character.isupper() else cipher)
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
    expected = (
        "sera imp ns voir'ap din tach sortir 6 h serai devan 21 ser aus "
        "merc 10 h ru D en t ca 3 h oq."
    )
    assert literal == expected
    assert encrypt(literal) == CIPHERTEXT
    print(CIPHERTEXT)
    print("  literal:", literal)


if __name__ == "__main__":
    main()
