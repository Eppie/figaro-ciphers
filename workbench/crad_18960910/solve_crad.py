#!/usr/bin/env python3
"""Verify and decipher the source-unsolved CRAD ad of 1896-09-10."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18960910-CRAD"
IDENTIFIER = "CRAD"
SOURCE = ROOT / "archive/1896/18960910-CRAD.jpg"
SOURCE_SHA256 = "80bb4782b409d25a83048515e143be2fa14d491cca517035bc112f8ace6e4762"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"
SHIFTS = (5, 2, 3, 7, 2, 4, 8, 12, 2, 4, 2, 8, 5, 2, 6, 5, 2, 4, 2,
          4, 5, 1, 2, 2, 1, 5, 3, 8, 7, 2, 4, 5, 6, 3, 4, 5, 9)
SEGMENTS = (
    (1, "Agdtpkeonlpw"),
    (13, "ibfzenyrz"),
    (22, "dtemzjwgrod"),
    (33, "yqanrkyobqrg"),
    (8, "iqoshkjczkajayhpc"),
    (25, "dogakyeyypqdkzalfnnw"),
    (8, "bbncrxmgwgalfzec"),
    (24, "qhmbnlnwmfbnevqmr"),
    (4, "lyeesbargprynjaq"),
    (20, "bjqacrybehlwhy"),
    (34, "aahfialxsnwhbakgicm"),
    (17, "kper"),
)


def decrypt(text: str, position: int) -> str:
    output = []
    for offset, character in enumerate(text):
        value = ALPHABET.index(character.casefold())
        shift = SHIFTS[(position - 1 + offset) % len(SHIFTS)]
        plain = ALPHABET[(value + shift) % len(ALPHABET)]
        output.append(plain.upper() if character.isupper() else plain)
    return "".join(output)


def verify_eligibility() -> None:
    records = [
        json.loads(line)
        for line in (ROOT / "archive/records.jsonl").read_text().splitlines()
    ]
    family = [record for record in records if record["identifier"] == IDENTIFIER]
    assert len(family) == 1
    assert family[0]["record_id"] == RECORD_ID
    assert family[0]["status"] == "unsolved"
    assert family[0]["image_sha256"] == SOURCE_SHA256


def main() -> None:
    verify_eligibility()
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256
    assert len(SHIFTS) == 37

    # Every printed marker gives the key position at which its segment starts.
    # All transitions agree with segment length except the final printed 17.
    expected_markers = [SEGMENTS[0][0]]
    for marker, text in SEGMENTS[:-1]:
        expected_markers.append((marker - 1 + len(text)) % 37 + 1)
    printed_markers = [marker for marker, _ in SEGMENTS]
    assert expected_markers[:-1] == printed_markers[:-1]
    assert expected_markers[-1] == 16 and printed_markers[-1] == 17

    # The last marker must therefore be corrected from 17 to 16. Only 16 yields
    # the continuation "prit", completing "esprit" across the segment break.
    positions = printed_markers[:-1] + [16]
    pieces = [decrypt(text, position) for position, (_, text) in zip(positions, SEGMENTS)]
    literal = "".join(pieces).casefold()
    expected = (
        "figaromapprendlegraveevgnementsietesaparisvoussuppliemeledire"
        "etjiraidesuitecomprendrezcombienjefesirevsparlerjevousaime"
        "detouteslesforcesdemonamedemoncoeuretdemonesprit"
    )
    assert literal == expected
    assert pieces[0] == "Figaromappre"
    assert pieces[-2] == "demoncoeuretdemones"
    assert pieces[-1] == "prit"

    for (printed, cipher), position, plain in zip(SEGMENTS, positions, pieces):
        print(f"{printed:02d} {cipher} -> {position:02d} {plain}")
    print("literal:", literal)


if __name__ == "__main__":
    main()
