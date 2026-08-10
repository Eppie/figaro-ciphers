#!/usr/bin/env python3
"""Verify and decipher the two short unlabelled Atbash ads of April 1882."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent
ALPHABET = "abcdefghijklmnopqrstuvxyz"
ALPHABET_26 = "abcdefghijklmnopqrstuvwxyz"

ADS = {
    "18820406": {
        "sha256": "6e8f1d4637f1f45c62856f3de634393eb0ab4c3fce59d4f7aa34fa5838d04964",
        "ciphertext": "<Penséc. Rap. vs lett. 25 nov. chan. jam.> jqfqu lux. j.!",
        "span": "jqfqu lux. j.!",
        "literal": "pitie nec. p.!",
    },
    "18820413": {
        "sha256": "de10159f0b9df1263fd7ca9f110620dfe36a155e5f8ecfa21e7e58cad2ca23d8",
        "ciphertext": "<Etes s.pitié souff. aff. m. ne chang. pas,> qlef. uxhqh.",
        "span": "qlef. uxhqh.",
        "literal": "inut. ecrir.",
    },
}


def atbash(text: str, alphabet: str) -> str:
    output = []
    for character in text:
        folded = character.casefold()
        if folded not in alphabet:
            output.append(character)
            continue
        plain = alphabet[-1 - alphabet.index(folded)]
        output.append(plain.upper() if character.isupper() else plain)
    return "".join(output)


def load_records() -> dict[str, dict]:
    wanted = set(ADS)
    records = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            if record["record_id"] in wanted:
                records[record["record_id"]] = record
    return records


def load_transcriptions() -> dict[str, str]:
    with (DOSSIER / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return {row["record_id"]: row["ciphertext"] for row in csv.DictReader(stream, delimiter="\t")}


def load_manifest() -> dict[str, str]:
    manifest = {}
    for line in (DOSSIER / "source-sha256.txt").read_text().splitlines():
        digest, path = line.split(maxsplit=1)
        manifest[path] = digest
    return manifest


def main() -> None:
    records = load_records()
    transcriptions = load_transcriptions()
    manifest = load_manifest()
    assert set(records) == set(transcriptions) == set(ADS)
    assert all(record["status"] == "unsolved" for record in records.values())
    assert all(record["identifier"] == "" for record in records.values())

    for record_id, ad in ADS.items():
        record = records[record_id]
        assert transcriptions[record_id] == ad["ciphertext"]
        relative = "archive/" + record["image_path"]
        digest = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        assert digest == ad["sha256"] == record["image_sha256"] == manifest[relative]
        assert atbash(ad["span"], ALPHABET) == ad["literal"]
        assert atbash(ad["span"], ALPHABET_26) != ad["literal"]
        assert atbash(atbash(ad["span"], ALPHABET), ALPHABET) == ad["span"]
        print(record_id, ad["span"], "->", ad["literal"])


if __name__ == "__main__":
    main()
