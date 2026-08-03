#!/usr/bin/env python3
"""Verify and decipher the three source-unsolved LOUIS advertisements."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# Every alphanumeric cipher symbol occurring in the eligible family is
# covered. Capitalization is typesetting only (F/f and M/m are one symbol).
CIPHER_TO_PLAIN = {
    "0": "o",
    "1": "j",
    "2": "i",
    "4": "a",
    "5": "s",
    "6": "e",
    "7": "d",
    "8": "c",
    "9": "z",
    "b": "r",
    "c": "v",
    "d": "u",
    "e": "t",
    "f": "s",
    "g": "r",
    "h": "q",
    "i": "p",
    "j": "o",
    "k": "n",
    "l": "l",
    "m": "m",
    "o": "a",
    "q": "z",
}

EXPECTED_HASHES = {
    "18840727-LOUIS":
        "75dbec7d059affa926a088fa573844ec12aea2491564d9fb47632f011da2057c",
    "18840801-Louis":
        "933a330b4e3627ea416ce7d033ea94141642e5e97c5f59bf7d43ed86d79a1283",
    "18840810-Louis":
        "b66fc76018bb4357386e7c7bba7258049bc1b074e028c977bc17e54deb56d9d6",
}


def load_records() -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            if str(record["identifier"]).casefold() == "louis":
                records[str(record["record_id"])] = record
    return records


def load_transcriptions() -> list[dict[str, str]]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def decipher(text: str) -> str:
    return "".join(CIPHER_TO_PLAIN.get(character.casefold(), character.casefold())
                   for character in text)


def deciphered_letters(text: str) -> str:
    output = []
    for character in text:
        folded = character.casefold()
        if folded in CIPHER_TO_PLAIN:
            output.append(CIPHER_TO_PLAIN[folded])
    return "".join(output)


def verify() -> list[dict[str, str]]:
    records = load_records()
    rows = load_transcriptions()
    expected_ids = set(EXPECTED_HASHES)

    # The archive stores the July heading as LOUIS and the August headings as
    # Louis. Case-folding is required to audit the complete family.
    assert set(records) == expected_ids
    assert {row["record_id"] for row in rows} == expected_ids

    observed_symbols: set[str] = set()
    for row in rows:
        record_id = row["record_id"]
        record = records[record_id]
        assert record["status"] == "unsolved", record_id
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_HASHES[record_id] == record["image_sha256"]

        for character in row["ciphertext"]:
            folded = character.casefold()
            if folded.isalnum():
                observed_symbols.add(folded)
        reading = deciphered_letters(row["ciphertext"])
        assert reading == row["expected_letters"], (record_id, reading)

    assert observed_symbols == set(CIPHER_TO_PLAIN)

    # Independent anchors spanning every part of the three-ad run.
    assert decipher("g6ijk76q") == "repondez"
    assert decipher("68g2c6q") == "ecrivez"
    assert decipher("ijfe6g6feoke6") == "posterestante"
    assert decipher("502e fjd5 hd6 fd2f") == "soit sous que suis"
    assert decipher("odb69") == "aurez"
    return rows


def main() -> None:
    rows = verify()
    print("Eligibility and image hashes verified: 3/3")
    print("System: fixed case-insensitive homophonic substitution")
    print("Every occurring cipher symbol is mapped")
    for row in rows:
        print(f"\n{row['record_id']}\n{decipher(row['ciphertext'])}")


if __name__ == "__main__":
    main()
