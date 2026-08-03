#!/usr/bin/env python3
"""Verify and decipher the seven source-unsolved LRG advertisements."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


# Ciphertext glyph -> plaintext letter.  Most less-frequent consonants were
# simply left in clear.  The correspondents reassigned cipher 0 after the
# first advertisement; see ZERO_BY_DATE and the dossier.
BASE_KEY = {
    "1": "t",
    "2": "i",
    "3": "s",
    "4": "a",
    "5": "n",
    "6": "e",
    "7": "r",
    "8": "o",
    "9": "u",
    "b": "b",
    "c": "c",
    "d": "d",
    "f": "f",
    "g": "g",
    "h": "h",
    "j": "j",
    "m": "m",
    "p": "p",
    "s": "q",
    "v": "v",
}

ZERO_BY_DATE = {
    "1879-08-16": "m",
    "1879-08-29": "l",  # No 0 occurs, so this assignment is not observable.
    "1879-09-02": "l",
    "1879-09-15": "l",
    "1879-09-25": "l",
    "1879-10-05": "l",
    "1880-07-05": "l",
}

# Initial capitals are retained exactly as printed.  Deciphering is
# case-insensitive because they are ordinary sentence-initial forms.
MESSAGES = {
    "1879-08-16": (
        "041c80p723g687g636314v6c082j60655926b"
        "649c89pv423p431763b265160b743364v6c40897"
    ),
    "1879-08-29": (
        "P47317651647c1ch85p765d76b4253m67ch"
        "49ds87d76m6d6c25142m616mb74336165d76m651"
    ),
    "1879-09-02": "7h9m6p473996061178236c72347c4ch85p8316",
    "1879-09-15": (
        "M67c2b85560611763b4253f851m40763164c4"
        "936g687g63m655926142m616mb74336m2006f823"
    ),
    "1879-09-25": (
        "176325s992616p4376c9061176d6p92306h9211"
        "76mb06193823m404d6v423b2656c72347c4ch85"
    ),
    "1879-10-05": "76c90611763v42b2656c72p4723m200b42367",
    "1880-07-05": "V4ch67ch67061176p831676314516",
}

SOURCE_SHA256 = {
    "1879-08-16": (
        "b27deb9853e446ba7a982a2120c483bf949161acde3c3761e1e645ebd38e1164"
    ),
    "1879-08-29": (
        "82124c1705b81568f7f183b74cb40da48546ba89897659b8eda29d96b92e182b"
    ),
    "1879-09-02": (
        "af481323764d7dc028b9af344e9692a7d70aa6ac407b0d3e155de1fe6038e1a7"
    ),
    "1879-09-15": (
        "49cca9a4726e14cb3fdf906c53664f6d47c002f7acc1634b088d83a13ef89216"
    ),
    "1879-09-25": (
        "f6d25d942edcef7d10b1c218e04d832a0462357511c67124b5567f707e0c937e"
    ),
    "1879-10-05": (
        "a6e1fecf0207155080b7ab8407788581a361fc7a20c710916abe66c2b32b3c29"
    ),
    "1880-07-05": (
        "0a571a53da3469b5a85ab9c54b60c48981c0c641926c78d1251dac0c43830061"
    ),
}

ANCHORS = {
    "1879-08-16": (
        "georgesestavecmoi",
        "jemennuiebeaucoup",
        "tembrasseavecamour",
    ),
    "1879-08-29": (
        "prendrebainsmer",
        "medecin",
        "taimetembrassetendrement",
    ),
    "1879-09-02": ("rhume", "ecrisarcachonposte"),
    "1879-09-15": (
        "mercibonnelettre",
        "bainsfontmal",
        "tembrassemillefois",
    ),
    "1879-09-25": (
        "pasreculettredepuislehuit",
        "tusoismalade",
        "ecrisarcachon",
    ),
    "1879-10-05": ("reculettres", "vaibien", "ecriparis", "millbaiser"),
    "1880-07-05": ("vachercherlettreposterestante",),
}


def decipher(date: str, ciphertext: str) -> str:
    key = BASE_KEY | {"0": ZERO_BY_DATE[date]}
    return "".join(key[character.casefold()] for character in ciphertext)


def eligible_records() -> dict[str, dict[str, object]]:
    root = Path(__file__).resolve().parents[2]
    result: dict[str, dict[str, object]] = {}
    with (root / "archive" / "records.jsonl").open(encoding="utf-8") as records:
        for line in records:
            record = json.loads(line)
            if record["identifier"] == "LRG":
                assert record["status"] == "unsolved", (
                    f"{record['record_id']}: source-solved record entered dossier"
                )
                result[record["date"]] = record
    return result


def verify_sources() -> None:
    root = Path(__file__).resolve().parents[2]
    records = eligible_records()
    assert len(records) == 7
    assert set(records) == set(MESSAGES) == set(SOURCE_SHA256)
    for date, expected in SOURCE_SHA256.items():
        path = root / "archive" / str(records[date]["image_path"])
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == expected, f"{date}: source image checksum changed"
        assert records[date]["image_sha256"] == expected


def verify_transcription() -> None:
    path = Path(__file__).with_name("transcription.tsv")
    with path.open(encoding="utf-8", newline="") as source:
        rows = {
            row["date"]: row["ciphertext"]
            for row in csv.DictReader(source, delimiter="\t")
        }
    assert rows == MESSAGES, "transcription.tsv and verifier have diverged"


def verify_key() -> None:
    for date, ciphertext in MESSAGES.items():
        key = BASE_KEY | {"0": ZERO_BY_DATE[date]}
        unknown = sorted(set(ciphertext.casefold()) - set(key))
        assert not unknown, f"{date}: unmapped glyphs {unknown}"
        plaintext = decipher(date, ciphertext)
        for anchor in ANCHORS[date]:
            assert anchor in plaintext, f"{date}: missing anchor {anchor}"

    # These repeated frames establish the unusual assignments directly.
    assert decipher("1879-08-29", "d6s87d76m") == "deqordrem"
    assert decipher("1879-09-25", "25s99") == "inquu"

    # Cipher 0 changes value: every occurrence is m in the opening ad, while
    # later 0s sit in secure l-frames alongside literal ciphertext m -> m.
    assert decipher("1879-08-16", "c80p723") == "compris"
    assert decipher("1879-09-15", "m4076") == "malre"
    assert decipher("1880-07-05", "061176") == "lettre"


def main() -> None:
    verify_sources()
    verify_transcription()
    verify_key()
    print(
        f"verified {len(MESSAGES)}/{len(MESSAGES)} source-unsolved records, "
        "image hashes, and complete observed-glyph coverage"
    )
    print("cipher: " + " ".join(["0"] + list(BASE_KEY)))
    for date, ciphertext in MESSAGES.items():
        print(f"{date}\t{decipher(date, ciphertext)}")


if __name__ == "__main__":
    main()
