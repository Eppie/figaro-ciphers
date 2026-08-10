#!/usr/bin/env python3
"""Verify and decipher the Alberti advertisement of 1883-07-25."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent
RECORD_ID = "18830725"
SOURCE_SHA256 = "74f6a89c10022e8702dc9a968c6afdb72d9776e6df068c7a478ae9517103063b"
ALPHABET_25 = "abcdefghijklmnopqrstuvxyz"
CIPHERTEXT = "Aszhvemx ehvixxi azkzi."
PLAINTEXT = "Voudrais adresse vugue."
TRANSCRIPTION = "<Alberti : calme, prudence.> " + CIPHERTEXT


def caesar(text: str, alphabet: str, shift: int) -> str:
    output = []
    for character in text:
        folded = character.casefold()
        if folded not in alphabet:
            output.append(character)
            continue
        plain = alphabet[(alphabet.index(folded) + shift) % len(alphabet)]
        output.append(plain.upper() if character.isupper() else plain)
    return "".join(output)


def main() -> None:
    records = [json.loads(line) for line in (ROOT / "archive/records.jsonl").read_text().splitlines()]
    record = next(record for record in records if record["record_id"] == RECORD_ID)
    assert record["status"] == "unsolved" and record["identifier"] == ""
    assert record["image_sha256"] == SOURCE_SHA256

    with (DOSSIER / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert rows == [{"record_id": RECORD_ID, "ciphertext": TRANSCRIPTION}]

    digest, path = (DOSSIER / "source-sha256.txt").read_text().strip().split(maxsplit=1)
    assert path == "archive/" + record["image_path"]
    assert digest == SOURCE_SHA256 == hashlib.sha256((ROOT / path).read_bytes()).hexdigest()

    assert caesar(CIPHERTEXT, ALPHABET_25, -4) == PLAINTEXT
    assert caesar(CIPHERTEXT, "abcdefghijklmnopqrstuvwxyz", -4).startswith("Wovdrait")
    assert caesar(PLAINTEXT, ALPHABET_25, 4) == CIPHERTEXT
    print(CIPHERTEXT, "->", PLAINTEXT)


if __name__ == "__main__":
    main()
