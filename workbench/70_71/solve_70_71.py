#!/usr/bin/env python3
"""Verify and decipher the two source-unsolved 70-71 ads of May 1897."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
IDENTIFIER = "70-71"
ALPHABET = "abcdefghijklmnopqrstuvwxyz"

ADS = {
    "18970507-70-71": {
        "source": ROOT / "archive/1897/18970507-70-71.jpg",
        "sha256": "f0ab4f0bd217bc68e4d4191cae7ee8da7b2c4cf1eb6a4e93eca88a53eee1cab1",
        "ciphertext": "Ezh. Kivmwiv. Ovggiv. Ifv. Nzihloorvi.",
        "literal": "Vas. Prendre. Lettre. Rue. Marsollier.",
        "reading": "Vas prendre lettre rue Marsollier.",
    },
    "18970527-70-71": {
        "source": ROOT / "archive/1897/18970527-70-71.jpg",
        "sha256": "b06bb267ee01059136070e911a7ac19d1ad25e8cc69ff94ff85de7eb3f3ccbb7",
        "ciphertext": (
            "Hznvwr kivmwh tziv vhc zoovi ivglfi\n"
            "klfi xsvoovh fmv svflv 1/4."
        ),
        "literal": (
            "Samedi prends gare esx aller retour\n"
            "pour chelles une heuoe 1/4."
        ),
        "reading": (
            "Samedi, prends gare Es(t), aller-retour pour Chelles, "
            "une heu(r)e 1/4."
        ),
    },
}


def transform(text: str) -> str:
    """Apply ordinary 26-letter Atbash while preserving case and nonletters."""
    output: list[str] = []
    for character in text:
        folded = character.casefold()
        if folded in ALPHABET:
            transformed = ALPHABET[-1 - ALPHABET.index(folded)]
            output.append(transformed.upper() if character.isupper() else transformed)
        else:
            output.append(character)
    return "".join(output)


def verify_eligibility() -> None:
    records = [
        json.loads(line)
        for line in (ROOT / "archive/records.jsonl").read_text().splitlines()
    ]
    family = [record for record in records if record["identifier"] == IDENTIFIER]
    eligible = [record for record in family if record["status"] == "unsolved"]
    assert len(family) == 31
    assert {record["record_id"] for record in eligible} == set(ADS)
    assert len(eligible) == len(ADS) == 2
    for record in eligible:
        ad = ADS[record["record_id"]]
        assert record["image_sha256"] == ad["sha256"]


def main() -> None:
    verify_eligibility()
    for record_id, ad in ADS.items():
        source = ad["source"]
        assert hashlib.sha256(source.read_bytes()).hexdigest() == ad["sha256"]
        assert transform(ad["ciphertext"]) == ad["literal"]
        assert transform(transform(ad["ciphertext"])) == ad["ciphertext"]
        print(record_id)
        print("  cipher: ", ad["ciphertext"].replace("\n", " / "))
        print("  literal:", ad["literal"].replace("\n", " / "))
        print("  reading:", ad["reading"])


if __name__ == "__main__":
    main()
