#!/usr/bin/env python3
"""Verify and decipher the four source-unsolved EU advertisements."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FRENCH_ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional alphabet sans w
KEY = dict(zip(FRENCH_ALPHABET, reversed(FRENCH_ALPHABET)))
KEY.update({"3": "m", "9": "i"})

EXPECTED_HASHES = {
    "18890919-EU": "20d22663879abcd41100c7c3d28713a15861fad9c1e5f19b68f49f9491a4e5f6",
    "18891015-EU": "62304aa1095f59a53db755b9740dd79fc1d25086e014fe07e4e1f8c9d6b3dfb3",
    "18891031-EU": "b7681601cc942eeceee8866dca3c02f61808ef28305e615a20e0d9d680144210",
    "18891101-EU": "30476def8ef8eaa9d6614961644e6588c27ee426d8babd16cc73f25078b34030",
}

ANCHORS = {
    "18890919-EU": ("tendbais", "mapenseestavvs"),
    "18891015-EU": ("impemplencrabim", "encrordinprud"),
    "18891031-EU": (
        "desepinfamimpperdpcouraucpreuniez",
        "vobeiaveug",
        "parsdem",
        "bais",
    ),
    "18891101-EU": ("reclamtroil", "aucenquet", "courag"),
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


def decipher(ciphertext: str) -> str:
    """Decipher while preserving literal material enclosed in angle brackets."""
    output: list[str] = []
    literal = False
    for character in ciphertext:
        if character == "<":
            literal = True
        elif character == ">":
            literal = False
        elif literal:
            output.append(character)
        else:
            folded = character.casefold()
            output.append(KEY.get(folded, character))
    assert not literal
    return "".join(output)


def cipher_symbols(ciphertext: str) -> set[str]:
    symbols: set[str] = set()
    literal = False
    for character in ciphertext:
        if character == "<":
            literal = True
        elif character == ">":
            literal = False
        elif not literal and character.isalnum():
            symbols.add(character.casefold())
    assert not literal
    return symbols


def compact(text: str) -> str:
    return "".join(character for character in text.casefold() if character.isalnum())


def verify() -> list[dict[str, str]]:
    # The alphabetic layer is exactly involutive.
    assert len(FRENCH_ALPHABET) == 25 and "w" not in FRENCH_ALPHABET
    assert all(KEY[KEY[letter]] == letter for letter in FRENCH_ALPHABET)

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
        assert cipher_symbols(row["ciphertext"]) <= set(KEY), record_id

        reading = compact(decipher(row["ciphertext"]))
        for anchor in ANCHORS[record_id]:
            assert anchor in reading, (record_id, anchor, reading)

    # Both numerical cells have independent contextual support.
    assert decipher("3z u3jn zyq3 qltz3 vu3 huxnz3") == (
        "ma empl abim infam dem reclam"
    )
    assert decipher("93j") == "imp"
    return rows


def main() -> None:
    rows = verify()
    print("Eligibility, image hashes, and complete glyph coverage verified: 4/4")
    print("System: Atbash on abcdefghijklmnopqrstuvxyz; 3->m; 9->i")
    for row in rows:
        print(f"\n{row['record_id']}\n{decipher(row['ciphertext'])}")


if __name__ == "__main__":
    main()
