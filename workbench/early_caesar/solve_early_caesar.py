#!/usr/bin/env python3
"""Verify the three recovered Caesar advertisements."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent

TRANSCRIPTIONS = {
    "18841113-78": "Hc r'ybmpc. Rc tmgp cqr kml qcsj zmlfcsp.",
    "18920730-H": "Sjfo rvf upj pddvqf qfotf eftjs ibuf uf xpjs.",
    "18920804": "Tpvggsf sfousf tbnfej uspj ifvsf. ubjnf gpmjf.",
}

ALPHABET_25 = "abcdefghijklmnopqrstuvxyz"


def caesar(text: str, alphabet: str, shift: int) -> str:
    output = []
    for character in text:
        lower = character.casefold()
        if lower not in alphabet:
            output.append(character)
            continue
        position = (alphabet.index(lower) + shift) % len(alphabet)
        plain = alphabet[position]
        output.append(plain.upper() if character.isupper() else plain)
    return "".join(output)


def load_records() -> dict[str, dict[str, object]]:
    wanted = set(TRANSCRIPTIONS)
    records = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["record_id"] in wanted:
                records[record["record_id"]] = record
    return records


def load_hashes() -> dict[str, str]:
    hashes = {}
    for line in (DOSSIER / "source-sha256.txt").read_text().splitlines():
        digest, relative_path = line.split(maxsplit=1)
        hashes[relative_path] = digest
    return hashes


def main() -> None:
    records = load_records()
    hashes = load_hashes()

    assert set(records) == set(TRANSCRIPTIONS)
    assert all(record["status"] == "unsolved" for record in records.values())
    assert records["18841113-78"]["identifier"] == "78"
    assert records["18920730-H"]["identifier"] == "H"
    assert records["18920804"]["identifier"] == ""

    for record in records.values():
        relative_path = "archive/" + str(record["image_path"])
        digest = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
        assert digest == hashes[relative_path] == record["image_sha256"]

    # Both historical alphabet conventions give the same output on the cells
    # printed in 78; the missing w is never crossed by an observed cell.
    plain_78 = "Je t'adore. Te voir est mon seul bonheur."
    assert caesar(TRANSCRIPTIONS["18841113-78"], "abcdefghijklmnopqrstuvwxyz", 2) == plain_78
    assert caesar(TRANSCRIPTIONS["18841113-78"], ALPHABET_25, 2) == plain_78

    plain_h1 = "Rien que toi occupe pense desir hate te voir."
    plain_h2 = "Souffre rentre samedi troi heure. taime folie."
    assert caesar(TRANSCRIPTIONS["18920730-H"], ALPHABET_25, -1) == plain_h1
    assert caesar(TRANSCRIPTIONS["18920804"], ALPHABET_25, -1) == plain_h2
    assert caesar("x", ALPHABET_25, -1) == "v"
    assert caesar("x", "abcdefghijklmnopqrstuvwxyz", -1) == "w"

    print("18841113-78:", plain_78)
    print("18920730-H:", plain_h1)
    print("18920804:", plain_h2)


if __name__ == "__main__":
    main()
