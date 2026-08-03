#!/usr/bin/env python3
"""Verify and decipher the source-unsolved 2F substitution family."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# The advertisements distinguish letter o from digit 0 typographically, but
# use both for plaintext r. The singleton j remains unresolved (see README).
KEY = {
    "0": "r",
    "o": "r",
    "1": "m",
    "2": "o",
    "3": "d",
    "4": "a",
    "5": "l",
    "6": "b",
    "7": "s",
    "8": "i",
    "9": "u",
    "b": "n",
    "g": "p",
    "h": "j",
    "i": "q",
    "k": "v",
    "m": "e",
    "n": "g",
    "q": "z",
    "s": "x",
    "v": "t",
    "x": "y",
    "y": "f",
    "z": "c",
}

EXPECTED_HASHES = {
    "18860122-2Fev": "08ed9d7f77a78820636960ae3d8c1d8e1e5e655a90abc711da1c877f713eb9d9",
    "18860307-2F": "53f56392b15e6b557605d7c2db6f9457f66ef5284d9ee540c9ac470e17490538",
    "18860508-2F": "37334d25e1a958a7b5c75603a9fac8de6942e83f3b5a3c4ddb068eb4f36f490e",
    "18860515-2F": "4b0268f2095636c4b013e02b28437d99b4781455830ff73689c271f1c02fe16e",
    "18870107-F": "9ae5f00a9fb8749424f97fe1dd03399257fceba4e3dd3469967758205d340851",
    "18870125-2": "87ceebb48c290f5b09dd3ec7a2b367512acdfaab024002b253ca40aa40404297",
    "18870125-2F": "a20a0a4ef95d7d58821c0e5f0af22124d0805720ecd69b6b27a008a25ba81b28",
    "18880420-2F": "254dc09c87db69a31e4a987c621636d12e7932b73a85f97a503cc01f7694cc03",
    "18890106": "97305f1adbd29e70f11822522d3ecfb5bb6458e1d3a96918fd9f2e022b6ff777",
    "18890109-2F": "f86ec99d3bc09c5753df7afe02084b28e2e82b1b7e5c798e59e8053c3492b186",
    "18890606-2F": "a683b93da4d1ad422d3ee854bfe649a9f4e98df0b28efaa7bf561571c8fa48d5",
}

ANCHORS = {
    "18860122-2Fev": ("paris", "impossible", "indiquez", "broye", "coeurrestelememe"),
    "18860307-2F": ("coeur", "tendre", "bais"),
    "18860508-2F": ("vene", "me", "par"),
    "18870125-2": ("sinetrouv", "amene", "long", "probls"),
    "18870125-2F": ("coeurtoujoursmeme", "iraivousvoir", "possible", "recu", "tendrsouven"),
    "18880420-2F": ("pourq", "mal"),
    "18890106": ("expli", "timb", "parfig", "pasfaute"),
    "18890109-2F": ("timbremalmisparacciden", "tendrebaisers"),
    "18890606-2F": ("mardi", "desir", "direc", "import"),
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
    return "".join(KEY.get(character.casefold(), "?" if character.casefold() == "j" else character)
                   for character in ciphertext)


def compact(text: str) -> str:
    return "".join(character for character in text.casefold() if character.isalpha() or character == "?")


def verify() -> list[dict[str, str]]:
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

        symbols = {
            character.casefold()
            for character in row["ciphertext"]
            if character.isalnum()
        }
        if row["counted"] == "yes":
            assert symbols <= set(KEY), (record_id, sorted(symbols - set(KEY)))
            reading = compact(decipher(row["ciphertext"]))
            for anchor in ANCHORS[record_id]:
                assert anchor in reading, (record_id, anchor, reading)
        else:
            assert symbols - set(KEY) == {"j"}, record_id

    assert sum(row["counted"] == "yes" for row in rows) == 9
    return rows


def main() -> None:
    rows = verify()
    print("Eligibility and source hashes verified: 11/11")
    print("Exact observed-glyph coverage: 9/11 (solved)")
    print("Unresolved private-initial cell j: 2/11")
    for row in rows:
        status = "SOLVED" if row["counted"] == "yes" else "UNRESOLVED"
        print(f"\n{row['record_id']} [{status}]")
        print(decipher(row["ciphertext"]))


if __name__ == "__main__":
    main()
