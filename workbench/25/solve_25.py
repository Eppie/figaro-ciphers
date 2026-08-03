#!/usr/bin/env python3
"""Verify and decipher the five 1894 advertisements of the '25' family.

System: Vigenere with the numeric key 2,3 on the traditional 25-letter French
alphabet (without w). The key repeats over the letters of the whole message in
one continuous stream: printed spaces and punctuation are skipped, elision
letters count. Odd stream positions (1-based) are enciphered with +2, even
positions with +3. One key step was demonstrably skipped by the encipherer in
the 9 September message (inside the word "bien").

The sixth source-unsolved record under the same printed label, 18911216-25,
uses a visibly different system (capital-letter and multi-digit groups) and is
documented here without a solution.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

FRENCH_ALPHABET = "abcdefghijklmnopqrstuvxyz"  # traditional alphabet sans w
INDEX = {letter: i for i, letter in enumerate(FRENCH_ALPHABET)}
KEY = (2, 3)

FAMILY_IDENTIFIER = "25"
SOLVED_RECORDS = (
    "18940909-25",
    "18940911-25",
    "18940916-25",
    "18940920-25",
    "18941003-25",
)
UNRESOLVED_RECORDS = ("18911216-25",)

# The only key-stream irregularity in the family: in 18940909-25 the
# encipherer skipped one key step after the 10th letter, so "bien" is
# enciphered e-l-g-q instead of e-k-h-p.
KEY_SKIPS = {"18940909-25": frozenset({11})}

# Mechanical decipherments, asserted character for character. Genuine
# enciphering slips and the correspondents' own spellings are NOT repaired
# here; see the README for the eight anomalous cells and their readings.
EXPECTED_PLAINTEXT = {
    "18940909-25": "af flachat bien finie t'aime mikle baisers.",
    "18940911-25": "tous bien voud donnes baisrs que j'enuoi.",
    "18940916-25": "es tu vsaimcnu sagc ? tous bien, enfants"
                   "¶suberbes, je t'aime et t'envoie baisers.",
    "18940920-25": "espcre diner avec toi, ou serai tres peinigd.",
    "18941003-25": "comme tu voudras, moi reste parcs vendreni.",
}

EXPECTED_HASHES = {
    "18911216-25": "dd2872596311b0f5f67159ce78e20de5eac63941cb4ecf831acb8441ef99e4cc",
    "18940909-25": "d2574a420b31632f6b1f9e52ecbd25c748cea7591ad66c27526bef46ed44da56",
    "18940911-25": "c7ab00fd9602677e9b659eb9cb0148ea92718aa8232eded039e7d314ef6554df",
    "18940916-25": "2fd62efe883a62f99241a79606e5947f678084628b215ff7aaffa4ff3557914c",
    "18940920-25": "38b9713ea1bf91b66b35aac6dbcc419294c027630471726ffb0e975e5d25be01",
    "18941003-25": "81095a599fe923c59d64b509fcc81c46df55f4d284fe711bd3d30e1a236ba9e6",
}


def load_records() -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            records[record["record_id"]] = record
    return records


def load_transcriptions() -> dict[str, str]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return {
            row["record_id"]: row["ciphertext"]
            for row in csv.DictReader(stream, delimiter="\t")
        }


def decipher(ciphertext: str, skips: frozenset[int] = frozenset()) -> str:
    """Decipher one advertisement with the continuous 2,3 key stream."""
    output: list[str] = []
    position = 1
    for character in ciphertext:
        folded = character.casefold()
        if folded in INDEX:
            while position in skips:
                position += 1
            shift = KEY[(position - 1) % 2]
            output.append(FRENCH_ALPHABET[(INDEX[folded] - shift) % 25])
            position += 1
        else:
            output.append(character)
    return "".join(output)


def verify() -> dict[str, str]:
    assert len(FRENCH_ALPHABET) == 25 and "w" not in FRENCH_ALPHABET

    manifest = load_records()
    transcriptions = load_transcriptions()

    # Eligibility: the dossier's record set is exactly the archive's
    # source-unsolved '25' family, and every source-solved '25' record
    # stays out of the dossier.
    eligible = {
        record_id
        for record_id, record in manifest.items()
        if record["identifier"].strip() == FAMILY_IDENTIFIER
        and record["status"] == "unsolved"
    }
    dossier = set(SOLVED_RECORDS) | set(UNRESOLVED_RECORDS)
    assert dossier == eligible == set(transcriptions), (dossier, eligible)
    for record_id in dossier:
        assert manifest[record_id]["status"] == "unsolved", record_id

    # Source control: every image re-hashes to the recorded SHA-256.
    for record_id in sorted(dossier):
        image_path = ROOT / "archive" / str(manifest[record_id]["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        expected = EXPECTED_HASHES[record_id]
        assert digest == expected == manifest[record_id]["image_sha256"], record_id

    # Glyph coverage: the five solved ads use only letters of the 25-letter
    # alphabet (w never occurs), so the key covers every observed glyph.
    for record_id in SOLVED_RECORDS:
        letters = {c.casefold() for c in transcriptions[record_id] if c.isalpha()}
        assert letters <= set(FRENCH_ALPHABET), (record_id, letters)

    # Full-text anchors: the mechanical decipherment reproduces the recorded
    # plaintext character for character, including the preserved slips.
    for record_id in SOLVED_RECORDS:
        skips = KEY_SKIPS.get(record_id, frozenset())
        plaintext = decipher(transcriptions[record_id].casefold(), skips)
        assert plaintext == EXPECTED_PLAINTEXT[record_id], (record_id, plaintext)

    # Independent spot probes on long undamaged runs.
    assert decipher("gqhdpxu") == "enfants"      # odd-position start
    assert decipher("xecluhtv")[1:] == "baisers"  # even-position start
    assert decipher("v'hpzqlg") == "t'envoie"

    # The 1891 record shares the label but not the system: its cipher groups
    # are digits and capitals, unlike anything in the 1894 series.
    assert any(c.isdigit() for c in transcriptions["18911216-25"])
    return transcriptions


def main() -> None:
    transcriptions = verify()
    print("Eligibility, image hashes, and glyph coverage verified: 6/6 records")
    print("System: Vigenere key 2,3 (continuous stream, odd +2 / even +3)")
    print("Alphabet: abcdefghijklmnopqrstuvxyz (25 letters, no w)")
    print("Solved: 5 of 6 (18911216-25 uses a different system, unresolved)\n")
    for record_id in SOLVED_RECORDS:
        skips = KEY_SKIPS.get(record_id, frozenset())
        print(record_id)
        print(f"  CT  {transcriptions[record_id]}")
        print(f"  PT  {decipher(transcriptions[record_id].casefold(), skips)}")


if __name__ == "__main__":
    main()
