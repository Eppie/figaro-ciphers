#!/usr/bin/env python3
"""Mechanically decipher the seven source-unsolved PAUL advertisements."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


# Ciphertext -> plaintext.  This is the system called phase B in the 42
# dossier; PAUL supplies its own independent checks below.
KEY = {
    "0": "l",
    "1": "b",
    "2": "f",
    "3": "c",
    "4": "d",
    "5": "i",
    "6": "e",
    "7": "a",
    "8": "m",
    "a": "g",
    "b": "p",
    "c": "n",
    "d": "k",
    "e": "r",
    "f": "t",
    "g": "y",
    "h": "w",
    "j": "v",
    "l": "x",
    "m": "h",
    "n": "j",
    "p": "u",
    "r": "o",
    "s": "q",
    "t": "s",
}


# Text in <angle brackets> was printed in clear and is protected from the
# substitution.  A question mark marks a glyph that cannot be read securely.
# Source mistakes are retained here rather than silently emended.
CIPHERTEXTS = {
    "1882-04-28": (
        "H7cf grp tr 8p3m 2660 8p 7hdh7e4 t7ct fr5 t75t spr5 "
        "275eb 46 845 74587c 87 26886 156j 75866."
    ),
    "1882-04-30": (
        "3r86 8g err8 fer5t 3bes rjkb 8b 8rcfe?c75 b75 fb "
        "tp5t bbctbb bLBbLbf grp 7cL5rpt0g 8g ?rj?."
    ),
    "1882-06-08": (
        "<I do think of> rpe 05ff06 a5e0 <tell> m6e mrh <much> "
        "5 0rj6 grp <no news yet of> 88 <hardly> t66c m6e."
    ),
    "1882-06-10": "156c b6ct6 7 fr5 6t 87 j56 3er5t 83 5c 0rj6.",
    "1882-06-17": (
        "173d 468 606j6c 5e75 458 3m706f 3r86 8rc47g rc6 "
        "875trc 0rca 72f6e grp 8g 467e6tf 4526."
    ),
    "1882-12-12": (
        "<Good letter this time so sorry not be> 7106 he5f6 0rp6 "
        "grp 467e0g 47g 7c4 c5amf 8g 74re64 h526."
    ),
    "1882-12-17": (
        "52 e5467p crf rb6c rc6 3r86 fme66 87g e6fpec 1cog "
        "8rc47g 8rec5ca j6pl 373m6e e6frpe h7cf grp tr cp3m "
        "0rj5ca h526 he5f6t mpt17c4 4750g."
    ),
}


SOURCE_SHA256 = {
    "1882-04-28": "e5cd84d4926c99f30b39ba3e4d8382fa3b1c62e9b3c1f2000de7d315306940ae",
    "1882-04-30": "c2b8d99f47d66922cb950adb32484d0b1fa8b046cf34bdfc1d7424f79799a9f4",
    "1882-06-08": "4c775a9cd1014d1a93f63ee308123e3058299a59723922a180b222e0a1a08659",
    "1882-06-10": "e428e65ed008283dfc8e8cb08d1c5eeaed3cccbfb6d5d640e97a9750f31a3f67",
    "1882-06-17": "fd1a5627deea6d2d50a3d997ab8f0b2aa7afc8c92b41583add9d52b79476e702",
    "1882-12-12": "374ad5b0b24d1842e6dc6887405c4f260dfb755d1a78f0d8e51db4f8232d11f1",
    "1882-12-17": "9d6f82b5deb7173e30f6f605961fd4bb54efe08d419638bd2c38870f9279cf86",
}


def decipher(ciphertext: str) -> str:
    output: list[str] = []
    in_cleartext = False
    for character in ciphertext:
        if character == "<":
            in_cleartext = True
            continue
        if character == ">":
            in_cleartext = False
            continue
        if in_cleartext:
            output.append(character)
        else:
            output.append(KEY.get(character.lower(), character))
    return " ".join("".join(output).split())


def verify_key() -> None:
    # Every check is internal to the seven source-unsolved PAUL ads.
    assert decipher("h7cf grp tr 8p3m") == "want you so much"
    assert decipher("3r86 8g err8") == "come my room"
    assert decipher("rpe 05ff06 a5e0") == "our little girl"
    assert decipher("156c b6ct6 7 fr5") == "bien pense a toi"
    assert decipher("173d 468 606j6c") == "back dem eleven"
    assert decipher("7106 he5f6") == "able write"
    assert decipher("52 e5467p crf rb6c") == "if rideau not open"


def eligible_records() -> dict[str, dict[str, str]]:
    root = Path(__file__).resolve().parents[2]
    result: dict[str, dict[str, str]] = {}
    with (root / "archive" / "records.jsonl").open(encoding="utf-8") as records:
        for line in records:
            record = json.loads(line)
            if record["identifier"] == "PAUL" and record["status"] == "unsolved":
                result[record["date"]] = record
    return result


def verify_sources() -> None:
    root = Path(__file__).resolve().parents[2]
    records = eligible_records()
    assert len(records) == 7
    assert set(records) == set(CIPHERTEXTS) == set(SOURCE_SHA256)
    for date, expected in SOURCE_SHA256.items():
        path = root / "archive" / records[date]["image_path"]
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == expected, f"{date}: source image checksum changed"


if __name__ == "__main__":
    verify_sources()
    verify_key()
    for date, ciphertext in CIPHERTEXTS.items():
        print(date)
        print(f"  cipher:  {ciphertext}")
        print(f"  literal: {decipher(ciphertext)}")
        print()
