#!/usr/bin/env python3
"""Verify and decipher the four source-unsolved 234 advertisements."""

from __future__ import annotations

import csv
import hashlib
import json
import string
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ALPHABET = string.ascii_lowercase
KEY = "bcd"

EXPECTED_HASHES = {
    "18831111-234": "2d88189939ecd7baa427d64cf87cd0af2248b6de6b845efa3bff507a3ec57b3d",
    "18831113-234": "db05beebb6ea9cee641eee358fdb396bbffc810497a25d4f801cf4fde739eebc",
    "18831115-234": "6565787d52d100cdf3e996d4a1a7a7722c6886f0902e869a454b1d2018c60384",
    "18831118-234": "5da2acd94c6a77257c9601b9426bd3aec42c2cfca09265dcf0380fc6fc44d019",
}

EXPECTED_READINGS = {
    "18831111-234": "famille desolee supplie dodner adresse",
    "18831113-234": "famille desolee supplie dodner adresse",
    "18831115-234": "famille desolee supplie donner adresse",
    "18831118-234": "famille desolee supplie donner adresse",
}


def load_records() -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            records[record["record_id"]] = record
    return records


def load_transcriptions() -> list[dict[str, str]]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def transform(text: str, *, decrypting: bool) -> str:
    """Apply repeating BCD shifts; punctuation does not consume key phase."""
    output: list[str] = []
    phase = 0
    direction = -1 if decrypting else 1
    for character in text.casefold():
        if character in ALPHABET:
            shift = ALPHABET.index(KEY[phase % len(KEY)])
            output.append(
                ALPHABET[(ALPHABET.index(character) + direction * shift) % 26]
            )
            phase += 1
        else:
            output.append(character)
    return "".join(output)


def decipher(text: str) -> str:
    return transform(text, decrypting=True)


def encipher(text: str) -> str:
    return transform(text, decrypting=False)


def letters_and_spaces(text: str) -> str:
    words = []
    current = []
    for character in text:
        if character.isalpha():
            current.append(character)
        elif current:
            words.append("".join(current))
            current = []
    if current:
        words.append("".join(current))
    return " ".join(words)


def verify() -> list[dict[str, str]]:
    manifest = load_records()
    rows = load_transcriptions()
    assert {row["record_id"] for row in rows} == set(EXPECTED_HASHES)

    for row in rows:
        record_id = row["record_id"]
        record = manifest[record_id]
        assert record["status"] == "unsolved", record_id
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_HASHES[record_id] == record["image_sha256"]

        reading = letters_and_spaces(decipher(row["ciphertext"]))
        assert reading == EXPECTED_READINGS[record_id], (record_id, reading)

    # The corrected third word-group proves the intended n in donner.
    plaintext = "famille desolee supplie donner adresse"
    corrected_cipher = letters_and_spaces(encipher(plaintext))
    assert corrected_cipher == "gcpjnof fhtqofg vvrsmkh eqqogu bfufuvf"
    assert encipher(decipher("gcpjnof")) == "gcpjnof"
    return rows


def main() -> None:
    rows = verify()
    print("Eligibility and image hashes verified: 4/4")
    print("System: Vigenere key BCD (subtract repeating shifts 1,2,3)")
    for row in rows:
        print(f"\n{row['record_id']}\n{decipher(row['ciphertext'])}")


if __name__ == "__main__":
    main()
