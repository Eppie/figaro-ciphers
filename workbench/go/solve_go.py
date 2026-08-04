#!/usr/bin/env python3
"""Verify and decipher the two source-unsolved GO ads of 1894."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IDENTIFIER = "GO"
ALPHABET = "abcdefghijklmnopqrstuvyz"
REVERSED = ALPHABET[::-1]
TABLE = dict(zip(ALPHABET, REVERSED, strict=True))

ADS = {
    "18940802-GO": {
        "source": ROOT / "archive/1894/18940802-GO.jpg",
        "sha256": "31327becb8842049893614aac2e24d13922e071f03312b1f06f164191a49ec9d",
        "clear": "",
        "ciphertext": "Zplt ljp ot fjdssgt lzpf z ejp ijdg ozlzpf.",
        "literal": "Aime moi je souffre mais a toi pour jamais.",
        "reading": "Aime-moi, je souffre, mais à toi pour jamais.",
    },
    "18940903-GO": {
        "source": ROOT / "archive/1894/18940903-GO.jpg",
        "sha256": "1dbe6a0a0aae40e382f8f5fe143e884f813d582d509cca959ed83630cafda694",
        "clear": (
            "Reçu 2 let envoy 3 pros vais résumer dans\n"
            "n’écris souvent "
        ),
        "ciphertext": "ot E zplt.cjdugzpf et cgtkuat.",
        "literal": "je T aime.voudrais te vrendze.",
        "reading": (
            "Reçu 2 let envoy 3 pros vais résumer dans n’écris souvent : "
            "je t’aime. Voudrais te (p)rend(r)e."
        ),
    },
}


def transform(text: str) -> str:
    """Apply the reciprocal 24-letter table, preserving case and punctuation."""
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in TABLE:
            transformed = TABLE[folded]
            output.append(transformed.upper() if character.isupper() else transformed)
        elif "a" <= folded <= "z":
            raise ValueError(f"letter outside GO alphabet: {character!r}")
        else:
            output.append(character)
    return "".join(output)


def verify_eligibility() -> None:
    records = [
        json.loads(line)
        for line in (ROOT / "archive/records.jsonl").read_text().splitlines()
    ]
    family = [record for record in records if record["identifier"] == IDENTIFIER]
    assert {record["record_id"] for record in family} == set(ADS)
    assert len(family) == len(ADS) == 2
    for record in family:
        ad = ADS[record["record_id"]]
        assert record["status"] == "unsolved"
        assert record["image_sha256"] == ad["sha256"]


def main() -> None:
    verify_eligibility()
    assert transform("prendre") == "igtkugt"
    assert sum(
        character.isascii() and character.isalpha()
        for ad in ADS.values()
        for character in ad["ciphertext"]
    ) == 58

    for record_id, ad in ADS.items():
        source = ad["source"]
        assert hashlib.sha256(source.read_bytes()).hexdigest() == ad["sha256"]
        assert transform(ad["ciphertext"]) == ad["literal"]
        assert transform(transform(ad["ciphertext"])) == ad["ciphertext"]
        print(record_id)
        print("  cipher: ", ad["ciphertext"])
        print("  literal:", ad["literal"])
        print("  reading:", ad["reading"])

    printed = ADS["18940903-GO"]["ciphertext"].split()[-1].rstrip(".")
    expected = transform("prendre")
    assert printed == "cgtkuat"
    assert expected == "igtkugt"
    assert [index for index, pair in enumerate(zip(printed, expected), 1) if pair[0] != pair[1]] == [1, 6]


if __name__ == "__main__":
    main()
