#!/usr/bin/env python3
"""Verify and decipher the three source-unsolved ML advertisements."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
WIDTH = 5

EXPECTED_HASHES = {
    "18940722-ML":
        "39452c1c8dbb0afea5c1631ce2f4270a4584bf9fb929009b7a33a596acb11e3b",
    "18940729-ML":
        "832d5382ba130698dfa6e93ec0b794785f197be232d603e508a707d07d61862b",
    "18940805-ML":
        "5c73e10cc15bb305c9b82ea5d32ee34745f7243328499b1e5801641c8f6d1329",
}

EXPECTED_EDIT_DISTANCES = {
    "18940722-ML": 3,
    "18940729-ML": 4,
    "18940805-ML": 4,
}


def load_records() -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            if str(record["identifier"]).casefold() == "ml":
                records[str(record["record_id"])] = record
    return records


def load_transcriptions() -> list[dict[str, str]]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def letters_only(text: str) -> str:
    return "".join(character.casefold() for character in text
                   if character.isalpha())


def encrypt_five_columns(plaintext: str, width: int = WIDTH) -> str:
    """Write plaintext across columns and read columns top-to-bottom."""
    return "".join(plaintext[column::width] for column in range(width))


def decrypt_five_columns(ciphertext: str, plaintext_length: int) -> str:
    """Invert the five-column route for a known unpadded message length."""
    assert len(ciphertext) == plaintext_length
    rows, remainder = divmod(plaintext_length, WIDTH)
    lengths = [rows + (column < remainder) for column in range(WIDTH)]

    columns: list[str] = []
    offset = 0
    for length in lengths:
        columns.append(ciphertext[offset:offset + length])
        offset += length

    return "".join(
        columns[column][row]
        for row in range(rows + 1)
        for column in range(WIDTH)
        if row < len(columns[column])
    )


def edit_distance(left: str, right: str) -> int:
    """Levenshtein distance used to freeze the documented source slips."""
    previous = list(range(len(right) + 1))
    for row, left_character in enumerate(left, start=1):
        current = [row]
        for column, right_character in enumerate(right, start=1):
            current.append(min(
                current[-1] + 1,
                previous[column] + 1,
                previous[column - 1] + (left_character != right_character),
            ))
        previous = current
    return previous[-1]


def verify() -> list[dict[str, str]]:
    records = load_records()
    rows = load_transcriptions()
    expected_ids = set(EXPECTED_HASHES)

    assert set(records) == expected_ids
    assert {row["record_id"] for row in rows} == expected_ids

    for row in rows:
        record_id = row["record_id"]
        record = records[record_id]
        assert record["status"] == "unsolved", record_id

        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_HASHES[record_id] == record["image_sha256"]

        assert letters_only(row["ciphertext_payload"]) == row["letters"]
        assert encrypt_five_columns(row["plaintext_letters"]) == row["corrected_ciphertext"]
        assert decrypt_five_columns(
            row["corrected_ciphertext"], len(row["plaintext_letters"])
        ) == row["plaintext_letters"]
        assert edit_distance(row["letters"], row["corrected_ciphertext"]) == (
            EXPECTED_EDIT_DISTANCES[record_id]
        )

    # Independent anchors: the recovered plaintexts regenerate the most
    # diagnostic uninterrupted source runs in all three advertisements.
    assert encrypt_five_columns("airecubouquetmerci").startswith("auuribecrot")
    assert encrypt_five_columns("jetadorerevienslundisitupeux").startswith(
        "jovlseeriuiu"
    )
    assert encrypt_five_columns("inquietepourquoipasvenumercredi").endswith(
        "qaurupusmeiooved"
    )

    # Width five is not selected by eye after guessing the readings. Across
    # the three ads it is separated decisively from every nearby width.
    total_by_width = {
        width: sum(edit_distance(
            row["letters"],
            encrypt_five_columns(row["plaintext_letters"], width),
        ) for row in rows)
        for width in range(2, 13)
    }
    assert total_by_width[5] == 11
    assert min(distance for width, distance in total_by_width.items()
               if width != 5) == 58
    return rows


def main() -> None:
    rows = verify()
    print("Eligibility and image hashes verified: 3/3")
    print("System: unkeyed five-column vertical transposition")
    print("Rule: write rows of five; read columns downward, left to right")
    for row in rows:
        print(f"\n{row['record_id']}")
        print(row["french_reading"])
        print(row["english_translation"])


if __name__ == "__main__":
    main()
