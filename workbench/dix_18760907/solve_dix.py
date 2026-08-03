#!/usr/bin/env python3
"""Verify the observed homophonic table in the DIX ad of 1876-09-07."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18760907-DIX"
IDENTIFIER = "DIX"
SOURCE = ROOT / "archive/1876/18760907-DIX.jpg"
SOURCE_SHA256 = "05bb86014c8c74de0a9f0b89a4f59131665749e8c89cbde06dbbdb35ad316bb4"

# Every encrypted symbol occurring in the clipping. Plaintext t has two
# homophones, n and o.
TABLE = {
    "3": "p",
    "4": "c",
    "6": "r",
    "7": "a",
    "a": "o",
    "c": "n",
    "e": "u",
    "f": "l",
    "i": "q",
    "m": "e",
    "n": "t",
    "o": "t",
    "q": "i",
    "u": "d",
    "v": "s",
    "z": "v",
}

# `DIX PAUL` and the typographic `1er` are printed in clear. The isolated `5`
# occurs only once and is deliberately excluded from the confirmed table until
# it can be classified as clear or encrypted.
SPANS = [
    ("37v", "pas"),
    ("zaev", "vous"),
    ("qcieqm", "inquie"),
    ("n", "t"),
    ("m6", "er"),
    ("vafu7n", "soldat"),
    ("m46qz7cn", "ecrivant"),
    ("3767qn", "parait"),
    ("6qme", "rieu"),
    ("v7zaq6", "savoir"),
    ("fmo6m", "letre"),
    ("7ca", "ano"),
    ("6m", "re"),
    ("3f7", "pla"),
    ("v", "s"),
    ("376", "par"),
    ("7en6mv", "autres"),
    ("3764miem", "parceque"),
    ("6m3mnmnv", "repetets"),
]


def decrypt(text: str) -> str:
    return "".join(TABLE[character] for character in text)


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
    observed = set()
    for cipher, expected in SPANS:
        observed.update(cipher)
        literal = decrypt(cipher)
        assert literal == expected
        print(f"{cipher:10} -> {literal}")
    assert observed == set(TABLE), (observed, set(TABLE))


if __name__ == "__main__":
    main()
