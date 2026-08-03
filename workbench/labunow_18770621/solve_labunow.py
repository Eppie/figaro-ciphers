#!/usr/bin/env python3
"""Verify and decipher the source-unsolved LABUNOW ad of 1877-06-21."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18770621-LABUNOW"
IDENTIFIER = "LABUNOW"
SOURCE = ROOT / "archive/1877/18770621-LABUNOW.jpg"
SOURCE_SHA256 = "0e8d62bb34a5bb11e065399fa9f4014af9fabfb97d83375bf06c297a03201cc6"
CIPHERTEXT = (
    "Urstima arjgj nmjdorzszgj zrngczcg dzlgclpira ur eromcta "
    "bpslmkkp ilsyrw wtsimiga dr Clgblg szgsc"
)
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
PAIRS = ("a", "m"), ("e", "g"), ("i", "l"), ("o", "r"), ("u", "p"), ("y", "t")
TABLE = {
    character: plain
    for left, right in PAIRS
    for character, plain in ((left, right), (right, left))
}
FULL_TABLE = {character: TABLE.get(character, character) for character in ALPHABET}


def decrypt(text: str) -> str:
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        plain = FULL_TABLE.get(folded, folded)
        output.append(plain.upper() if character.isupper() else plain)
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
    observed = {character.casefold() for character in CIPHERTEXT if character.isalpha()}
    assert observed <= set(FULL_TABLE)
    assert all(FULL_TABLE[FULL_TABLE[character]] == character for character in ALPHABET)
    literal = decrypt(CIPHERTEXT)
    expected = (
        "Posylam mojej najdrozszej zoneczce dzieciulom po goracym "
        "busiakku listow wyslalem do Ciebie szesc"
    )
    assert literal == expected
    assert decrypt(decrypt(CIPHERTEXT)) == CIPHERTEXT
    print(CIPHERTEXT)
    print("  literal:", literal)
    print(
        "  reading: Posyłam mojej najdroższej żoneczce i dzieciulom po "
        "gorącym bu(z)iak(k)u. Listów wysłałem do Ciebie sześć."
    )


if __name__ == "__main__":
    main()
