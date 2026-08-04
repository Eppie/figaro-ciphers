#!/usr/bin/env python3
"""Verify and decipher the three source-unsolved 1893 advertisements labelled 54."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
IDENTIFIER = "54"

FRENCH_ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional alphabet sans w
INDEX = {letter: index for index, letter in enumerate(FRENCH_ALPHABET)}
KEY = (2, 3)

ADS = {
    "18931012-54": {
        "sha256": "63afa67d933bcc898e9b8676bc0c0fded0b8aef7e8b8577aa43fa453962ce812",
        "start_position": 1,
        # Advance the 2,3 stream once before the fifth printed cipher letter.
        "skip_before_letters": frozenset({5}),
        "literal": "pens tu a moi m' aimee tu aut... que je¶t' aime baiuer.",
        "reading": "Pens[e]-tu à moi ? M'aime(s)-tu aut[ant]… que je t'aime ? Bai(s)er.",
    },
    "18931015-54": {
        "sha256": "219e0d8753c78dbaee9abdbd0d2382dd406d6b63a9a1db861117df9a3719e676",
        "start_position": 2,
        "skip_before_letters": frozenset(),
        "literal": "ajd9 ennuyee aibesoin arg t'aime baiters.",
        "reading": "?Ajd9? Ennuyée. Ai besoin arg[ent]. T'aime. Bai(s)ers.",
    },
    "18931019-54": {
        "sha256": "8eebbad74a23a8ba5b4468e8c40e4a704e457060aee76c2083d5c325fda477a5",
        "start_position": 1,
        "skip_before_letters": frozenset(),
        "literal": "voud etre lnnd lais prend tous les bailer.",
        "reading": (
            "Voud[rais] être [à] L(o)nd[res], (m)ais prend[s] tous les "
            "bai(s)er[s]."
        ),
    },
}

# Six localized cipher cells do not reproduce the transparent intended words.
# Positions count letters only, from one, and ignore spaces, punctuation and 9.
CORRECTIONS = {
    "18931012-54": (
        (16, "g", "u", "m'aimee", "m'aimes"),
        (35, "y", "v", "baiuer", "baiser"),
    ),
    "18931015-54": (
        (30, "v", "u", "baiters", "baisers"),
    ),
    "18931019-54": (
        (10, "q", "r", "lnnd", "lond"),
        (13, "n", "o", "lais", "mais"),
        (32, "o", "v", "bailer", "baiser"),
    ),
}

CORRECTED_LITERAL = {
    "18931012-54": "pens tu a moi m' aimes tu aut... que je¶t' aime baiser.",
    "18931015-54": "ajd9 ennuyee aibesoin arg t'aime baisers.",
    "18931019-54": "voud etre lond mais prend tous les baiser.",
}


def load_records() -> dict[str, dict[str, object]]:
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        return {
            record["record_id"]: record
            for record in (json.loads(line) for line in stream)
        }


def load_transcriptions() -> dict[str, str]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return {
            row["record_id"]: row["ciphertext"]
            for row in csv.DictReader(stream, delimiter="\t")
        }


def decipher(
    ciphertext: str,
    *,
    start_position: int = 1,
    skip_before_letters: frozenset[int] = frozenset(),
) -> str:
    """Subtract the continuous 2,3 stream; nonletters do not advance it."""
    output: list[str] = []
    stream_position = start_position
    printed_letter = 0
    for character in ciphertext:
        folded = character.casefold()
        if folded in INDEX:
            printed_letter += 1
            if printed_letter in skip_before_letters:
                stream_position += 1
            shift = KEY[(stream_position - 1) % len(KEY)]
            output.append(
                FRENCH_ALPHABET[(INDEX[folded] - shift) % len(FRENCH_ALPHABET)]
            )
            stream_position += 1
        elif folded.isascii() and folded.isalpha():
            raise ValueError(f"letter outside 25-letter alphabet: {character!r}")
        else:
            output.append(character)
    return "".join(output)


def replace_correction_cells(
    ciphertext: str,
    corrections: tuple[tuple[int, str, str, str, str], ...],
) -> str:
    """Replace only the image-checked cipher-letter positions, preserving layout."""
    by_position = {
        position: (printed, expected)
        for position, printed, expected, _, _ in corrections
    }
    output: list[str] = []
    printed_letter = 0
    for character in ciphertext:
        if character.isalpha():
            printed_letter += 1
            if printed_letter in by_position:
                printed, expected = by_position[printed_letter]
                assert character.casefold() == printed
                output.append(expected.upper() if character.isupper() else expected)
                continue
        output.append(character)
    assert set(by_position) <= set(range(1, printed_letter + 1))
    return "".join(output)


def verify() -> dict[str, str]:
    records = load_records()
    transcriptions = load_transcriptions()

    eligible = {
        record_id
        for record_id, record in records.items()
        if record["identifier"] == IDENTIFIER and record["status"] == "unsolved"
    }
    assert eligible == set(ADS) == set(transcriptions)

    # The two source-solved 1900 collisions are not part of this dossier.
    all_exact_label = {
        record_id
        for record_id, record in records.items()
        if record["identifier"] == IDENTIFIER
    }
    assert all_exact_label - eligible == {"19000416-54", "19000507-54"}
    assert all(records[record_id]["status"] == "solved" for record_id in all_exact_label - eligible)

    assert len(FRENCH_ALPHABET) == 25 and "w" not in FRENCH_ALPHABET
    for record_id, ad in ADS.items():
        record = records[record_id]
        assert record["status"] == "unsolved"
        assert record["image_sha256"] == ad["sha256"]
        image = ROOT / "archive" / str(record["image_path"])
        assert hashlib.sha256(image.read_bytes()).hexdigest() == ad["sha256"]

        ciphertext = transcriptions[record_id]
        letters = {character.casefold() for character in ciphertext if character.isalpha()}
        assert letters <= set(FRENCH_ALPHABET)
        literal = decipher(
            ciphertext,
            start_position=int(ad["start_position"]),
            skip_before_letters=ad["skip_before_letters"],
        )
        assert literal == ad["literal"], (record_id, literal)

        printed_letters = "".join(
            character.casefold() for character in ciphertext if character.isalpha()
        )
        for position, printed, expected, _, _ in CORRECTIONS[record_id]:
            assert printed_letters[position - 1] == printed
            assert printed != expected

        corrected_ciphertext = replace_correction_cells(
            ciphertext, CORRECTIONS[record_id]
        )
        corrected_literal = decipher(
            corrected_ciphertext,
            start_position=int(ad["start_position"]),
            skip_before_letters=ad["skip_before_letters"],
        )
        assert corrected_literal == CORRECTED_LITERAL[record_id], (
            record_id,
            corrected_literal,
        )

    # Diagnostic words independently pin both shifts and the no-w alphabet.
    assert decipher("yrxg") == "voud"
    assert decipher("syg") == "que"
    assert decipher("ork") == "moi"
    assert decipher("xx", start_position=2) == "tu"
    assert decipher("x'cloh", start_position=2) == "t'aime"
    return transcriptions


def main() -> None:
    transcriptions = verify()
    print("Eligibility, image hashes, glyph coverage and residual cells verified: 3/3")
    print("System: continuous Vigenere key 2,3 on the 25-letter no-w alphabet")
    print("Initial phases: +2, +3, +2; one stream skip before letter 5 of 18931012")
    for record_id, ad in ADS.items():
        print(f"\n{record_id}")
        print(f"  CT  {transcriptions[record_id]}")
        print(f"  PT  {ad['literal']}")
        print(f"  Read  {ad['reading']}")


if __name__ == "__main__":
    main()
