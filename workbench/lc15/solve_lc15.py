#!/usr/bin/env python3
"""Verify the secure subset of the source-unsolved LC15 family."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent

# The first table is fixed from 1879 through 24 April 1881.  Cipher ``i`` is
# the only observed cell whose plaintext is not independently secure, so ads
# containing it are not treated as solved.
KEY = {
    "0": "s",
    "1": "i",
    "2": "l",
    "3": "a",
    "4": "e",
    "5": "v",
    "6": "r",
    "7": "i",
    "8": "p",
    "9": "t",
    "a": "c",
    "b": "g",
    "d": "u",
    "g": "n",
    "h": "c",
    # "i" is provisionally e, but deliberately absent here.
    "m": "e",
    "n": "z",
    "o": "m",
    "p": "d",
    "q": "s",
    "r": "h",
    "s": "b",
    "t": "o",
    "u": "j",
    "y": "m",
}

SECURE_IDS = {
    "18790917-LC15",
    "18790924-LC15",
    "18791007-LC15",
    "18791015-LC15",
    "18791021-LC15",
    "18800905-LC15",
    "18800912-LC15",
    "18800919-LC15",
    "18800926-LC15",
    "18801003-LC15",
}


def load_archive_records() -> dict[str, dict[str, object]]:
    records = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["identifier"] == "LC15":
                records[record["record_id"]] = record
    return records


def load_transcriptions() -> dict[str, str]:
    transcriptions = {}
    for path in sorted((ROOT / "corpus/transcriptions").glob("*.tsv")):
        with path.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                if row["identifier"] == "LC15":
                    transcriptions[row["record_id"]] = row["ciphertext"]
    return transcriptions


def load_expected_hashes() -> dict[str, str]:
    expected = {}
    for line in (DOSSIER / "source-sha256.txt").read_text().splitlines():
        digest, relative_path = line.split(maxsplit=1)
        expected[relative_path] = digest
    return expected


def cipher_symbols(text: str) -> set[str]:
    return {
        character.casefold()
        for character in text
        if character.isalnum()
    }


def decrypt(text: str) -> str:
    output = []
    for character in text:
        folded = character.casefold()
        if folded in KEY:
            plain = KEY[folded]
            output.append(plain.upper() if character.isupper() else plain)
        else:
            output.append(character)
    return "".join(output)


def main() -> None:
    records = load_archive_records()
    transcriptions = load_transcriptions()
    hashes = load_expected_hashes()

    assert len(records) == 22
    assert set(records) == set(transcriptions)
    assert all(record["status"] == "unsolved" for record in records.values())
    assert SECURE_IDS < set(records)
    assert len(SECURE_IDS) == 10

    for record_id, record in records.items():
        relative_path = "archive/" + str(record["image_path"])
        source = ROOT / relative_path
        actual = hashlib.sha256(source.read_bytes()).hexdigest()
        assert hashes[relative_path] == actual == record["image_sha256"]

    for record_id in SECURE_IDS:
        symbols = cipher_symbols(transcriptions[record_id])
        assert "i" not in symbols
        assert symbols <= set(KEY), (record_id, symbols - set(KEY))

    # Independent continuous anchors that fix the table rather than merely
    # rewarding statistical French.
    assert decrypt("s7mg93pt6m") == "bientadore"
    assert decrypt("omqad70m0g378dmh676m") == "mescuisesnaipuecrire"
    assert decrypt("2tgb") == "long"
    assert decrypt("hrm63pt6m") == "cheradore"
    assert decrypt("6m54") == "reve"
    assert decrypt("mh675mn") == "ecrivez"

    print("LC15 secure first-table subset: 10 advertisements")
    for record_id in sorted(SECURE_IDS):
        print(f"\n{record_id}\n{decrypt(transcriptions[record_id])}")

    print("\nExcluded: 6 first-table ads containing unresolved cipher i")
    print("Excluded: 6 ads using the revised August 1881 table")


if __name__ == "__main__":
    main()
