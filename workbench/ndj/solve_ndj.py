#!/usr/bin/env python3
"""Verify and decipher the two source-unsolved NDJ advertisements.

NDJ uses the exact mixed-symbol substitution independently established by
the later DIA/DIAb/DJA correspondence.  Printed spaces are unreliable, and
the cipher symbol comma can be indistinguishable from punctuation, so this
program emits a literal character substitution rather than guessing every
word division.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from runpy import run_path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
IDENTIFIER = "NDJ"

# Exact DIA/DIAb/DJA mixed-symbol table.  The NDJ clippings exercise the
# fourteen cells through j; e, f, and i occur only in the later reference
# family and are retained here so that equality of the systems is explicit.
KEY = {
    ",": "l",
    "0": "r",
    "1": "e",
    "2": "t",
    "3": "n",
    "4": "c",
    "5": "i",
    "6": "u",
    "7": "d",
    "8": "o",
    "9": "p",
    "d": "m",
    "e": "g",
    "f": "e",
    "i": "z",
    "j": "s",
    "n": "a",
}

EXPECTED_HASHES = {
    "18790603-NDJ": "4913d7c45197f0409b36692ceaef6c2bb767366987735616eda79ca95daa05a3",
    "18790606-NDJ": "e3c05e1097e88c2097c68577b315329ee2f81cdf27395d56477079fc64d45966",
}

EXPECTED_MECHANICAL = {
    "18790603-NDJ": (
        "darte p. triste. ecris a camprail rie¶"
        "olean mardi etl eldrdi. ole tladore."
    ),
    "18790606-NDJ": "rien. p ulou el aimerainsi pl mouptiee.",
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


def load_hashes() -> dict[str, str]:
    hashes: dict[str, str] = {}
    with (HERE / "source-sha256.txt").open(encoding="utf-8") as stream:
        for line in stream:
            digest, path = line.split()
            hashes[Path(path).stem] = digest
    return hashes


def decipher(ciphertext: str) -> str:
    return "".join(KEY.get(character.casefold(), character) for character in ciphertext)


def verify() -> dict[str, str]:
    manifest = load_records()
    transcriptions = load_transcriptions()
    hashes = load_hashes()

    reference = run_path(
        str(HERE.parent / "dia_dja" / "solve_dia_dja.py")
    )["MIXED_KEY"]
    assert KEY == reference, "NDJ table has drifted from canonical DIA/DJA key"

    family = {
        record_id
        for record_id, record in manifest.items()
        if str(record["identifier"]).strip().upper() == IDENTIFIER
        and record["status"] == "unsolved"
    }
    assert family == set(EXPECTED_HASHES) == set(transcriptions) == set(hashes)
    assert len(family) == 2

    for record_id in sorted(family):
        record = manifest[record_id]
        assert record["status"] == "unsolved", record_id
        assert record["identifier"] == IDENTIFIER, record_id
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == hashes[record_id] == EXPECTED_HASHES[record_id]
        assert digest == record["image_sha256"]

        observed = {
            character.casefold()
            for character in transcriptions[record_id]
            if character.isalnum() or character == ","
        }
        assert observed <= set(KEY), (record_id, sorted(observed - set(KEY)))
        assert decipher(transcriptions[record_id]) == EXPECTED_MECHANICAL[record_id]

    # Long matches tie NDJ directly to the independently established table.
    assert decipher("205j21") == "triste"
    assert decipher("1405j") == "ecris"
    assert decipher("dn075") == "mardi"
    assert decipher("0513") == "rien"
    assert decipher("n5d10n53j5") == "aimerainsi"
    assert decipher("n7801") == "adore"
    return transcriptions


def main() -> None:
    transcriptions = verify()
    print("Eligibility, image hashes, and observed-glyph coverage verified: 2/2")
    print("System: exact mixed-symbol substitution of DIA/DIAb/DJA")
    print("Solved: 2 of 2")
    for record_id in sorted(transcriptions):
        print(f"\n{record_id}")
        print(f"  CT  {transcriptions[record_id]}")
        print(f"  PT  {decipher(transcriptions[record_id])}")


if __name__ == "__main__":
    main()
