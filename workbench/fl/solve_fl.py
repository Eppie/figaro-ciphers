#!/usr/bin/env python3
"""Verify the source-unsolved FL numerical-substitution family."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent

# Numerical substitutions plus the rare letters actually observed in clear
# inside encrypted words.  k and w do not occur in an encrypted run and are
# therefore deliberately not inferred.
KEY = {
    "1": "n",
    "2": "o",
    "3": "t",
    "4": "r",
    "5": "e",
    "6": "p",
    "8": "u",
    "9": "i",
    "10": "s",
    "11": "a",
    "13": "c",
    "15": "m",
    "16": "f",
    "18": "l",
    "19": "d",
    "22": "h",
    "23": "b",
    "g": "g",
    "j": "j",
    "q": "q",
    "v": "v",
    "x": "x",
    "y": "y",
    "z": "z",
}

FL_IDS = {
    "18950810-FL",
    "18950814-FL",
    "18950816-FL",
    "18950825-FL",
    "18950829-FL",
    "18950902-FL",
    "18950906-FL",
    "18950912-FL",
    "18950913-FL",
    "18950913b-FL",
    "18950917-FL",
    "18960824-FL",
    "18960829-FL",
    "18960902-FL",
    "18960909-FL",
    "18960916-FL",
    "18960917-FL",
    "18970820-FL",
    "18970826-FL",
    "18970828-FL",
    "18970902-FL",
    "18970904-FL",
    "18970908-FL",
    "18980923-FL",
    "18980927-FL",
    "19000821-FL",
    "19000829-FL",
    "19000905-FL",
}

# Independently readable fragments from every clipping.  Explicit token
# boundaries document how concatenated variable-width values are parsed.
CHECKS = {
    "18950810-FL": [("4", "r"), ("23", "b"), ("23 2 1", "bon"), ("4 2 1", "ron")],
    "18950814-FL": [("15 2 9", "moi"), ("6 11 4 9 10", "paris")],
    "18950816-FL": [
        ("23 2 8 18 5 3", "boulet"),
        ("10 11 9 1 3", "saint"),
        ("g 5 4 15 11 9 1", "germain"),
    ],
    "18950825-FL": [("5 18 18 5", "elle"), ("6 5 4 5", "pere"), ("9 13 9", "ici")],
    "18950829-FL": [
        ("10 5 8 18 5", "seule"),
        ("6 11 4 9 10", "paris"),
        ("5 6 9 19 5 15 9 5", "epidemie"),
    ],
    "18950902-FL": [
        ("3 11 9 15 5", "taime"),
        ("15 9 15 9", "mimi"),
        ("13 22 5 4 9 5", "cherie"),
        ("13 22 11 4 18 5 10", "charles"),
    ],
    "18950906-FL": [
        ("4 5 3 2 8 4", "retour"),
        ("6 11 10 10 5 4", "passer"),
        ("1 8 9 3", "nuit"),
        ("19 2 1 1 5 4", "donner"),
        ("8 1 5", "une"),
        ("19 5 15 9 5", "demie"),
    ],
    "18950912-FL": [
        ("23 2 1 13 y", "boncy"),
        ("6 11 4 9 10", "paris"),
        ("3 11 9 15 5", "taime"),
    ],
    "18950913-FL": [
        ("5 15 6 5 13 22 5", "empeche"),
        ("19 5 13 5 10", "deces"),
    ],
    "18950913b-FL": [
        ("4 5 13 8", "recu"),
        ("18 5 3 3 4 5", "lettre"),
        ("16 9 x 5 4", "fixer"),
        ("4 5 3 11 4 19", "retard"),
        ("3 2 8 3", "tout"),
        ("15 11 1 q 8 5", "manque"),
    ],
    "18950917-FL": [
        ("15 11 4 19 9", "mardi"),
        ("6 11 6 9 5 4", "papier"),
        ("6 2 4 3 5", "porte"),
        ("4 8 5", "rue"),
    ],
    "18960824-FL": [
        ("4 5 1 3 4 5", "rentre"),
        ("13 4 11 9 1 3 5", "crainte"),
        ("18 8 1 19 9 10", "lundis"),
        ("16 11 13 9 18 5", "facile"),
        ("j 2 8 4", "jour"),
        ("3 11 19 2 4 5", "tadore"),
    ],
    "18960829-FL": [
        ("v 2 8 19 4 11 9 10", "voudrais"),
        ("5 1 13 2 4 5", "encore"),
        ("5 3 4 5", "etre"),
        ("16 2 18 18 5 10", "folles"),
        ("6 5 1 10 5", "pense"),
        ("4 5 1 3 4 5 4", "rentrer"),
    ],
    "18960902-FL": [
        ("9 4 11 9", "irai"),
        ("18 22 2 3 5 18", "lhotel"),
        ("13 22 5 4 13 22 5 4", "chercher"),
        ("g 2 4 g 5", "gorge"),
        ("g 8 5 4 9 5", "guerie"),
    ],
    "18960909-FL": [
        ("19 9 13 9", "dici"),
        ("4 5 3 2 8 4", "retour"),
        ("4 5 v 9 5 1 10", "reviens"),
        ("6 18 8 10", "plus"),
        ("13 z 11 4", "czar"),
    ],
    "18960916-FL": [("13 11 10", "cas"), ("19 5", "de"), ("13 4 2 8 6", "croup")],
    "18960917-FL": [
        ("10 5 4 11 9", "serai"),
        ("3 4 5 15 23 18 5", "tremble"),
        ("j 2 9 5", "joie"),
    ],
    "18970820-FL": [("6 11 4 3", "part"), ("v 2 8 10", "vous"), ("11 9 15 5", "aime")],
    "18970826-FL": [
        ("13 22 11 10 10 5", "chasse"),
        ("15 11", "ma"),
        ("13 22 5 4 9 5", "cherie"),
        ("11 19 2 4 5 5", "adoree"),
    ],
    "18970828-FL": [
        ("15 2 8 13 22 2 9 4", "mouchoir"),
        ("6 2 4 3 5", "porte"),
        ("10 8 4", "sur"),
        ("15 5 10 3", "mest"),
        ("16 5 1 5 3 4 5", "fenetre"),
    ],
    "18970902-FL": [
        ("4 5 10 9 10 3 5", "resiste"),
        ("10 2 5 8 4", "soeur"),
        ("19 2 1 1 5 4", "donner"),
        ("15 11 9 15 11 9 3", "maimait"),
        ("15 5 v 2 8 18 11 9 3", "mevoulait"),
        ("5 1 16 11 1 3 10", "enfants"),
        ("4 5 1 13 2 1 3 4 5 1 3", "rencontrent"),
    ],
    "18970904-FL": [
        ("13 22 11 10 10 5 4", "chasser"),
        ("6 11 4 3 9 4 11 9", "partirai"),
        ("v 5 9 18 18 5", "veille"),
        ("11 4 4 9 v 5 5", "arrivee"),
    ],
    "18970908-FL": [
        ("6 11 4 3 9 4 11 9", "partirai"),
        ("j 5 8 19 9", "jeudi"),
        ("5 1 16 11 1 3 10", "enfants"),
        ("4 5 1 3 4 5 1 3", "rentrent"),
        ("19 11 1 10", "dans"),
    ],
    "18980923-FL": [
        ("3 11 9 15 5", "taime"),
        ("23 9 5 1", "bien"),
        ("3 2 8 j 2 8 4 10", "toujours"),
        ("15 5 4", "mer"),
    ],
    "18980927-FL": [
        ("15 11 18 11 19 5", "malade"),
        ("6 11 10 10 5", "passe"),
        ("8 1 5", "une"),
        ("1 8 9 3", "nuit"),
        ("18 22 2 3 5 18", "lhotel"),
        ("6 8 9 10", "puis"),
        ("11 18 18 5 4", "aller"),
        ("10 9 g 1", "sign"),
        ("13 2 1 v 5 1 8", "convenu"),
    ],
    "19000821-FL": [("4 5 1 3 4 5", "rentre")],
    "19000829-FL": [
        ("6 11 4 3", "part"),
        ("13 9 1 q", "cinq"),
        ("6 2 8 4", "pour"),
        ("6 11 4 3 9 4 11 9", "partirai"),
        ("11 v 5 13", "avec"),
        ("3 5", "te"),
        ("19 9 4 11 9", "dirai"),
        ("j 2 8 4 1 11 18", "journal"),
    ],
    "19000905-FL": [
        ("6 11 4 10", "pars"),
        ("15 5 4 13 4 5 19 9", "mercredi"),
        ("16 11 9 4 5", "faire"),
        ("6 11 4 3 9 4", "partir"),
        ("v 5 1 19 4 5 19 9", "vendredi"),
        ("15 11 3 9 1", "matin"),
    ],
}


def decode_tokens(ciphertext: str) -> str:
    return "".join(KEY[token.casefold()] for token in ciphertext.split())


def load_expected_hashes() -> dict[str, str]:
    expected = {}
    for line in (DOSSIER / "source-sha256.txt").read_text().splitlines():
        digest, relative_path = line.split(maxsplit=1)
        expected[relative_path] = digest
    return expected


def main() -> None:
    records = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["record_id"] in FL_IDS:
                records[record["record_id"]] = record

    assert len(FL_IDS) == 28
    assert set(records) == FL_IDS == set(CHECKS)
    assert all(record["status"] == "unsolved" for record in records.values())

    hashes = load_expected_hashes()
    assert len(hashes) == 28
    for record in records.values():
        relative_path = "archive/" + record["image_path"]
        actual = hashlib.sha256((ROOT / relative_path).read_bytes()).hexdigest()
        assert hashes[relative_path] == actual == record["image_sha256"]

    for record_id, checks in CHECKS.items():
        for ciphertext, plaintext in checks:
            actual = decode_tokens(ciphertext)
            assert actual == plaintext, (record_id, ciphertext, actual, plaintext)

    print("FL numerical substitution: 28 source-unsolved advertisements")
    print(f"Verified {sum(map(len, CHECKS.values()))} independent cipher fragments")
    print("Span: 1895-08-10 through 1900-09-05")


if __name__ == "__main__":
    main()
