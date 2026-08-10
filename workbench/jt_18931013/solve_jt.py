#!/usr/bin/env python3
"""Verify and decipher the J.T. Atbash word of 1893-10-13."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent
RECORD_ID = "18931013-JT"
SOURCE_SHA256 = "9542ff114d7d9e58b6b310c2208a82a8d7f5cf355db584daa53a58e0deca964f"
TRANSCRIPTION = "<J. T. viens tu auras récomp. sois ps trist.donne m.>¶<cour. me garde des> nlfxsvilmh <pr toi ch. Jal.>"
CIPHERTEXT = "nlfxsvilmh"
PLAINTEXT = "moucherons"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
ALPHABET_25 = "abcdefghijklmnopqrstuvxyz"


def atbash(text: str, alphabet: str) -> str:
    return "".join(alphabet[-1 - alphabet.index(character)] for character in text)


def main() -> None:
    records = [json.loads(line) for line in (ROOT / "archive/records.jsonl").read_text().splitlines()]
    family = [record for record in records if record["identifier"] == "JT"]
    assert len(family) == 1
    record = family[0]
    assert record["record_id"] == RECORD_ID and record["status"] == "unsolved"
    assert record["image_sha256"] == SOURCE_SHA256

    with (DOSSIER / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert rows == [{"record_id": RECORD_ID, "ciphertext": TRANSCRIPTION}]

    digest, path = (DOSSIER / "source-sha256.txt").read_text().strip().split(maxsplit=1)
    assert path == "archive/" + record["image_path"]
    assert digest == SOURCE_SHA256 == hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    assert atbash(CIPHERTEXT, ALPHABET) == PLAINTEXT
    assert atbash(CIPHERTEXT, ALPHABET_25) != PLAINTEXT
    assert atbash(PLAINTEXT, ALPHABET) == CIPHERTEXT
    print(CIPHERTEXT, "->", PLAINTEXT)


if __name__ == "__main__":
    main()
