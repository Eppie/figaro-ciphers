#!/usr/bin/env python3
"""Verify and decipher the three source-unsolved 4747 advertisements.

The system is a numbered alphabet on the traditional 25-letter French
alphabet (no w): each letter is written as its alphabet position plus two,
so a=3, b=4, ... z=27.  The values 1 and 2 are never assigned, which makes
every concatenated digit run in the 1879-12-19 advertisement uniquely
parseable, and the label itself deciphers: 4747 -> bebe.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

FRENCH_ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional alphabet sans w
OFFSET = 2
NUMBER_TO_LETTER = {
    index + 1 + OFFSET: letter for index, letter in enumerate(FRENCH_ALPHABET)
}

FAMILY_IDENTIFIER = "4747"
EXCLUDED_SOURCE_SOLVED = "18791203-4747"

EXPECTED_HASHES = {
    "18791125-4747": "353c6d0d1d4bc101eb600c4d9375d92f1c64544cb75c9ccc27306fdd51a6a162",
    "18791210-4747": "2757485acfd69cfb4a903347c8f245bf4ee988abc9b78d75ec4dc4cdb54dccaf",
    "18791219-4747": "d4caa090e69d5dd6fec08c89803876bf29c8deb8aaa2db2d7256689cf5f3d7d8",
}

# Complete readings: every cipher glyph in every ad is accounted for.
EXPECTED_COMPACT = {
    "18791125-4747": "viensjesuisfoudedesespoir",
    "18791210-4747": "ouestuetbebepitieviens",
    "18791219-4747": "venezetecrischezcasalta",
}

# The three lowercase letters the 1879-12-10 ad prints unenciphered
# (es-tu, et, pitie); anything else passing through in clear is an error.
CLEAR_LETTERS = set("sti")


def parse_run(digits: str) -> list[int]:
    """Parse a printed digit run into cipher numbers, asserting uniqueness.

    Valid numbers are 3..27 (a..z); 1 and 2 are not assigned, and 0 occurs
    only inside 10 and 20.  Every run in the corpus admits exactly one parse.
    """
    parses: list[list[int]] = []

    def descend(position: int, prefix: list[int]) -> None:
        if position == len(digits):
            parses.append(prefix)
            return
        for width in (1, 2):
            chunk = digits[position : position + width]
            if len(chunk) < width or (width == 2 and chunk[0] == "0"):
                continue
            value = int(chunk)
            if value in NUMBER_TO_LETTER:
                descend(position + width, prefix + [value])

    descend(0, [])
    assert len(parses) == 1, (digits, parses)
    return parses[0]


def decipher(ciphertext: str) -> str:
    """Decipher token by token, preserving <...> literals and punctuation."""
    output: list[str] = []
    literal = False
    run = ""

    def flush() -> None:
        nonlocal run
        if run:
            output.extend(NUMBER_TO_LETTER[value] for value in parse_run(run))
            run = ""

    for character in ciphertext:
        if character == "<":
            flush()
            literal = True
        elif character == ">":
            literal = False
        elif literal:
            output.append(character)
        elif character.isdigit():
            run += character
        else:
            flush()
            if character.isalpha():
                assert character in CLEAR_LETTERS, character
            output.append(character)
    flush()
    assert not literal
    return "".join(output)


def compact(text: str) -> str:
    return "".join(character for character in text.casefold() if character.isalpha())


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


def verify() -> list[dict[str, str]]:
    assert len(FRENCH_ALPHABET) == 25 and "w" not in FRENCH_ALPHABET
    assert sorted(NUMBER_TO_LETTER) == list(range(3, 28))

    manifest = load_records()

    # Eligibility: the dossier set is exactly the archive's source-unsolved
    # records printed under the 4747 label.  The fourth 4747 advertisement
    # (1879-12-03) is source-solved and out of scope.
    family = {
        record_id
        for record_id, record in manifest.items()
        if record["identifier"] == FAMILY_IDENTIFIER
    }
    eligible = {
        record_id for record_id in family if manifest[record_id]["status"] == "unsolved"
    }
    assert eligible == set(EXPECTED_HASHES)
    assert family - eligible == {EXCLUDED_SOURCE_SOLVED}
    assert manifest[EXCLUDED_SOURCE_SOLVED]["status"] == "solved"

    rows = load_transcriptions()
    assert {row["record_id"] for row in rows} == eligible

    pinned = {
        path: digest
        for digest, path in (
            line.split(None, 1)
            for line in (HERE / "source-sha256.txt").read_text().splitlines()
        )
    }
    for row in rows:
        record_id = row["record_id"]
        record = manifest[record_id]
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_HASHES[record_id] == record["image_sha256"]
        assert pinned["archive/" + str(record["image_path"])] == digest

        reading = decipher(row["ciphertext"])
        assert compact(reading) == EXPECTED_COMPACT[record_id], (record_id, reading)

    # The label itself is enciphered with the same key: 4747 -> bebe.
    assert "".join(NUMBER_TO_LETTER[v] for v in parse_run("4747")) == "bebe"

    # Image-checked anchors for the three recovered content words.
    assert "".join(NUMBER_TO_LETTER[v] for v in parse_run("75201121")) == "ecris"
    assert "".join(NUMBER_TO_LETTER[v] for v in parse_run("5321314223")) == "casalta"
    assert [NUMBER_TO_LETTER[int(n)] for n in "6 7 21 7 21 18 17 11 20".split()] == list(
        "desespoir"
    )
    return rows


def main() -> None:
    rows = verify()
    print("Eligibility, image hashes, and complete glyph coverage verified: 3/3")
    print("System: numbered alphabet a=3 .. z=27 on abcdefghijklmnopqrstuvxyz")
    print("Label: 4747 -> bebe")
    for row in rows:
        print(f"\n{row['record_id']}\n{decipher(row['ciphertext'])}")


if __name__ == "__main__":
    main()
