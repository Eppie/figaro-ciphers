#!/usr/bin/env python3
"""Verify and decipher the source-unsolved X advertisements.

Two systems share the printed label X:

* The five ads of September-October 1892 use a Gronsfeld (numeric Vigenere)
  with the key 1,2,3 on the traditional 25-letter French alphabet without w.
  The key repeats over the letters of the whole message in one continuous
  stream: spaces and printed full stops are skipped, elision letters count.
  Stream position p (1-based) is enciphered with shift 1, 2 or 3 as
  (p-1) mod 3 is 0, 1 or 2. Two messages each contain one skipped key step,
  modelled explicitly below.

* The two ads of July 1892 use the numerical alphabet already established in
  workbench/yves/ (numbers 1..25 give the plaintext alphabet rotated by 14);
  printed letters between numbers are plaintext. The same correspondents
  evidently moved from the YVES system to the Gronsfeld that September.

The 1883 record under the same label resists both systems and every short
numeric key tested; it is documented without a solution.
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
KEY = (1, 2, 3)

# Numbers 1..25 give this rotated plaintext alphabet (same table as yves/).
NUMERIC_PLAINTEXT = "opqrstuvxyzabcdefghijklmn"

FAMILY_IDENTIFIER = "X"
GRONSFELD_RECORDS = (
    "18920908-X",
    "18920911-X",
    "18920916-X",
    "18920927-X",
    "18921002-X",
)
NUMERIC_RECORDS = ("18920718-X", "18920720-X")
UNRESOLVED_RECORDS = ("18830304-X",)

# Skipped key steps (1-based stream positions the encipherer jumped over):
# 18920911-X between "toute" and "tendresses"; 18921002-X inside "moi".
KEY_SKIPS = {
    "18920911-X": frozenset({53}),
    "18921002-X": frozenset({18}),
}

# Mechanical decipherments, asserted character for character. Slips and the
# correspondents' spellings are preserved; see the README for readings.
EXPECTED_PLAINTEXT = {
    "18920908-X": "voud etre av...toi t'aime te fatiguerai psus.",
    "18920911-X": "suis etretat hot.. blaquet envoii un peu"
                  "¶argent t'aime a'toi toute tendresses baisers.",
    "18920916-X": "serai rue p....... dimanche soir onze heures.",
    "18920927-X": "merci bon... lettres vous aite bien amities.",
    "18921002-X": "bebe tres sage mzis moi t'aime been tendret.",
}

# Greedy left-to-right parse: inside a digit run, take two digits when they
# form a number <= 25, else one. The two-digit reading 14 = c versus 1,4 = or
# is genuinely ambiguous in this notation; both July ads resolve to "adore"
# in context (t ad ce -> t'adore, adc -> ador.), as the README records.
EXPECTED_NUMERIC = {
    "18920718-X": "Triste impossible e cr iu e taut d e"
                  "¶c h de tcnd re à d ire. Penséc unique"
                  "¶t ad ce. je oars mercredi.",
    "18920720-X": "Merci. lettre. vaiste. montreu. adc.",
}

EXPECTED_HASHES = {
    "18830304-X": "1d0e166b95b7c3026f5cc5af64d0422c305ed6de52fb2ee825c1bb57d05f2687",
    "18920718-X": "05895967b0302372a12d2d71653a2000ca3165314aeab076dc027eb07a118e96",
    "18920720-X": "f9df2c65a0adddaae5f6d1f0166434018fcb6749084bed4820c2c9fa62b029ac",
    "18920908-X": "88a7670ceca1213aac4c6a7a9d0e8f147a1b5382fc7963af2028873daef7cd82",
    "18920911-X": "d7c01b534f11812c37d7e8067cb0d7194fecb85f6581b4915eea4701cb377580",
    "18920916-X": "9bfeb019669aceccf7ddc9ed0c39303f7e5c068a86b0e5c83537a34294e887ac",
    "18920927-X": "91bdbe3f5759ce2df68c5035974444ef122714dd333e87f5602d09cbea01855d",
    "18921002-X": "024adc6d1fabbad136524b0866b08d7c8c983ef084a08efa1a29f663d733cac8",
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


def decipher_gronsfeld(ciphertext: str, skips: frozenset[int] = frozenset()) -> str:
    output: list[str] = []
    position = 1
    for character in ciphertext:
        folded = character.casefold()
        if folded in INDEX:
            while position in skips:
                position += 1
            shift = KEY[(position - 1) % 3]
            output.append(FRENCH_ALPHABET[(INDEX[folded] - shift) % 25])
            position += 1
        else:
            output.append(character)
    return "".join(output)


def decipher_numeric(ciphertext: str) -> str:
    """Greedy decode of the YVES-alphabet notation; literal spans pass through."""
    output: list[str] = []
    literal = False
    i = 0
    while i < len(ciphertext):
        character = ciphertext[i]
        if character == "<":
            literal = True
        elif character == ">":
            literal = False
        elif not literal and character.isdigit():
            if (
                i + 1 < len(ciphertext)
                and ciphertext[i + 1].isdigit()
                and 1 <= int(ciphertext[i : i + 2]) <= 25
            ):
                output.append(NUMERIC_PLAINTEXT[int(ciphertext[i : i + 2]) - 1])
                i += 2
                continue
            if 1 <= int(character) <= 9:
                output.append(NUMERIC_PLAINTEXT[int(character) - 1])
        else:
            output.append(character)
        i += 1
    assert not literal
    return "".join(output)


def verify() -> dict[str, str]:
    assert len(FRENCH_ALPHABET) == 25 and "w" not in FRENCH_ALPHABET
    # The numeric table is exactly the yves/ table: rotation by 14.
    assert NUMERIC_PLAINTEXT == FRENCH_ALPHABET[14:] + FRENCH_ALPHABET[:14]

    manifest = load_records()
    transcriptions = load_transcriptions()

    eligible = {
        record_id
        for record_id, record in manifest.items()
        if record["identifier"].strip() == FAMILY_IDENTIFIER
        and record["status"] == "unsolved"
    }
    dossier = (
        set(GRONSFELD_RECORDS) | set(NUMERIC_RECORDS) | set(UNRESOLVED_RECORDS)
    )
    assert dossier == eligible == set(transcriptions), (dossier, eligible)
    for record_id in sorted(dossier):
        record = manifest[record_id]
        assert record["status"] == "unsolved", record_id
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_HASHES[record_id] == record["image_sha256"]

    # Glyph coverage and full-text anchors for the Gronsfeld five.
    for record_id in GRONSFELD_RECORDS:
        letters = {c.casefold() for c in transcriptions[record_id] if c.isalpha()}
        assert letters <= set(FRENCH_ALPHABET), (record_id, letters)
        skips = KEY_SKIPS.get(record_id, frozenset())
        plaintext = decipher_gronsfeld(transcriptions[record_id].casefold(), skips)
        assert plaintext == EXPECTED_PLAINTEXT[record_id], (record_id, plaintext)

    # Independent spot probes on long undamaged runs (xx pads set the phase).
    assert decipher_gronsfeld("xxibvlhxhscl")[2:] == "fatiguerai"
    assert decipher_gronsfeld("ekpbpfig") == "dimanche"
    assert decipher_gronsfeld("ccltgut") == "baisers"
    assert decipher_gronsfeld("xxxfpgsgvtgv")[2:] == "tendresses"

    # The July pair deciphers with the yves/ table.
    for record_id in NUMERIC_RECORDS:
        plaintext = decipher_numeric(transcriptions[record_id])
        assert plaintext == EXPECTED_NUMERIC[record_id], (record_id, plaintext)
    assert decipher_numeric("23e6t4e") == "lettre"
    assert decipher_numeric("24e4c4e1520") == "mercredi"

    # The 1883 record is letters-only and stays unresolved.
    assert not any(c.isdigit() for c in transcriptions["18830304-X"])
    return transcriptions


def main() -> None:
    transcriptions = verify()
    print("Eligibility, image hashes, and glyph coverage verified: 8/8 records")
    print("System (Sep-Oct 1892): Gronsfeld key 1,2,3, continuous stream,")
    print("  alphabet abcdefghijklmnopqrstuvxyz (25 letters, no w)")
    print("System (Jul 1892): the yves/ numerical alphabet (rotation 14)")
    print("Solved: 7 of 8 (18830304-X remains unresolved)\n")
    for record_id in GRONSFELD_RECORDS:
        skips = KEY_SKIPS.get(record_id, frozenset())
        print(record_id)
        print(f"  CT  {transcriptions[record_id]}")
        print(f"  PT  {decipher_gronsfeld(transcriptions[record_id].casefold(), skips)}")
    for record_id in NUMERIC_RECORDS:
        print(record_id)
        print(f"  CT  {transcriptions[record_id]}")
        print(f"  PT  {decipher_numeric(transcriptions[record_id])}")


if __name__ == "__main__":
    main()
