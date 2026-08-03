#!/usr/bin/env python3
"""Verify and decipher the two source-unsolved CHERY advertisements."""

from __future__ import annotations

import csv
import hashlib
import json
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# The traditional French alphabet used here omits W.  A printed number is its
# one-based position in this alphabet, rotated fourteen places for decryption.
ALPHABET = "abcdefghijklmnopqrstuvxyz"
DECRYPTION_ALPHABET = "opqrstuvxyzabcdefghijklmn"
SHIFT = 14

EXPECTED_HASHES = {
    "18891019-CHERY":
        "5e5e57907fe603e5bb042b937dd2d5e045870ea1965a55de995510dce6b603ac",
    "18891108-CHERY":
        "c5ec82343417b2bf8646357ad56889beaee28d83cdb7215ed463b63f93bcf531",
}


def load_records() -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            if str(record["identifier"]).casefold() == "chery":
                records[str(record["record_id"])] = record
    return records


def load_transcriptions() -> list[dict[str, str]]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def strip_accents(text: str) -> str:
    decomposed = unicodedata.normalize("NFD", text.casefold())
    return "".join(c for c in decomposed if unicodedata.category(c) != "Mn")


def decipher_number(number: int) -> str:
    if not 1 <= number <= len(ALPHABET):
        raise ValueError(f"number outside 1-25 alphabet: {number}")
    return ALPHABET[(number - 1 + SHIFT) % len(ALPHABET)]


def decipher_group(group: str) -> str:
    if group.startswith("{") and group.endswith("}"):
        return strip_accents(group[1:-1])

    output: list[str] = []
    for token in group.split(","):
        if token.isdecimal():
            output.append(decipher_number(int(token)))
        elif len(token) == 1 and token.isalpha():
            # The correspondents sometimes leave letters openly in the text.
            output.append(strip_accents(token))
        else:
            raise ValueError(f"bad token: {token!r}")
    return "".join(output)


def decipher_stream(stream: str) -> str:
    return " ".join(decipher_group(group) for group in stream.split("|"))


def verify() -> list[dict[str, str]]:
    records = load_records()
    rows = load_transcriptions()
    expected_ids = set(EXPECTED_HASHES)

    # This is the complete CHERY family in the immutable archive, and both
    # records were still source-unsolved when archived.
    assert set(records) == expected_ids
    assert {row["record_id"] for row in rows} == expected_ids
    assert DECRYPTION_ALPHABET == "".join(decipher_number(n) for n in range(1, 26))

    for row in rows:
        record_id = row["record_id"]
        record = records[record_id]
        assert record["status"] == "unsolved", record_id
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_HASHES[record_id] == record["image_sha256"]

        reading = decipher_stream(row["token_stream"])
        assert reading == row["expected_mechanical"], (record_id, reading)

    # Independent anchors on each side of the wrap in the rotated alphabet.
    assert decipher_stream("5,7,20,5") == "suis"
    assert decipher_stream("25,1,7,8,e,23,l,16,5") == "nouvelles"
    assert decipher_stream("6,12,3|21") == "taq j"
    assert decipher_stream("4,15,a,8,a,25,6,a,18,e") == "rdavantage"
    assert decipher_stream("20,15,1,23,12,6,4,12,25,8") == "idolatranv"
    return rows


def main() -> None:
    rows = verify()
    print("Eligibility and image hashes verified: 2/2")
    print("Number table: 1-25 -> " + DECRYPTION_ALPHABET.upper())
    print("System: 25-letter French alphabet without W; decrypt by shift +14")
    for row in rows:
        print(f"\n{row['record_id']}\n{decipher_stream(row['token_stream'])}")


if __name__ == "__main__":
    main()
