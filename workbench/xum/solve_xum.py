#!/usr/bin/env python3
"""Verify and decipher the seven XUM advertisements (1894-1896).

System: a class-preserving double Caesar on the traditional 25-letter French
alphabet without w. Vowels shift two places forward along the vowel row
a e i o u y; consonants shift two places backward along the consonant row
b c d f g h j k l m n p q r s t v x z. Both rows wrap. Because vowels stay
vowels and consonants stay consonants, the ciphertext remains pronounceable,
which is the family's visual signature. Clear French abbreviations are
printed around the cipher runs and pass through untouched.
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

VOWELS = "aeiouy"
CONSONANTS = "bcdfghjklmnpqrstvxz"  # 19 consonants, no w
SHIFT = 2

DECIPHER = {}
for i, letter in enumerate(VOWELS):
    DECIPHER[VOWELS[(i + SHIFT) % len(VOWELS)]] = letter
for i, letter in enumerate(CONSONANTS):
    DECIPHER[CONSONANTS[(i - SHIFT) % len(CONSONANTS)]] = letter

FAMILY_IDENTIFIERS = {"XUM", "Xum"}
RECORDS = (
    "18940207-XUM",
    "18940224-XUM",
    "18950729-XUM",
    "18950730-XUM",
    "18950813-Xum",
    "18950910-Xum",
    "18960229-XUM",
)

# Mechanical decipherments, asserted character for character. The single
# enciphering slip in the family (printed g where y is required, "avectji"
# for "avectoi") is preserved, not repaired.
EXPECTED_PLAINTEXT = {
    "18940207-XUM": "Rl.Cm.Rb.F jepars avectoi mondouxtresor",
    "18940224-XUM": "Rcvr. l. 46,49. jevisavectji moncheram,our.",
    "18950729-XUM": "quyatilmonamour ? Ecr,m.à E. pr.l.8.Rép.p.F.",
    "18950730-XUM": "agenevemacheriele.8.et apr.Av.écr. hr. R.l.l.",
    "18950813-Xum": "j.ss malh.Ecr.m.enc.etdistout.agenev.A.t.m",
    "18950910-Xum": "Tu m'oub.— ecriraipar journaldusamedi.",
    "18960229-XUM": "Qu'y a-t-il ? laverite. j. t. sup. jenevispas.",
}

EXPECTED_HASHES = {
    "18940207-XUM": "c84d27a353384d2c6e5f4808aee3457756d4f4176f34c40df2120528f79b7b2a",
    "18940224-XUM": "b207635906e26d8e2b9e615597c4d5919e129f173336181ae160042ec13761f1",
    "18950729-XUM": "8b9bc93dfc0d53aec8a5edd6184cf214c5860f31cdde2ae6e23215a4608bebcf",
    "18950730-XUM": "6e1d9745b250fcdaf598ad47d47cf35a91107b0c62a67f938ca749ff48f19a17",
    "18950813-Xum": "7789773ef5eb71f64a923740d0770779e54e28ac03cb26d5be0a40474d77e678",
    "18950910-Xum": "10e47f8d23f3420012c95b98cd0ddf01f93b1bdd227ab60cfe1872153d4d475d",
    "18960229-XUM": "59dba8323060e87b9b2c5b299f11b88f28ca0144e64f8106edf15c38eb31d70a",
}


def load_records() -> dict[str, dict[str, object]]:
    records: dict[str, dict[str, object]] = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            records[record["record_id"]] = record
    return records


def load_transcriptions() -> dict[str, str]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return {
            row["record_id"]: row["ciphertext"]
            for row in csv.DictReader(stream, delimiter="\t")
        }


def decipher(ciphertext: str) -> str:
    """Decipher outside <...> spans; literal spans pass through verbatim."""
    output: list[str] = []
    literal = False
    for character in ciphertext:
        if character == "<":
            literal = True
        elif character == ">":
            literal = False
        elif literal:
            output.append(character)
        else:
            output.append(DECIPHER.get(character.casefold(), character))
    assert not literal
    return "".join(output)


def cipher_letters(ciphertext: str) -> set[str]:
    symbols: set[str] = set()
    literal = False
    for character in ciphertext:
        if character == "<":
            literal = True
        elif character == ">":
            literal = False
        elif not literal and character.isalpha():
            symbols.add(character.casefold())
    return symbols


def verify() -> dict[str, str]:
    assert set(VOWELS + CONSONANTS) == set("abcdefghijklmnopqrstuvxyz")
    assert len(VOWELS) + len(CONSONANTS) == 25 and "w" not in VOWELS + CONSONANTS
    # Class preservation: the key never maps across rows.
    assert all((c in VOWELS) == (p in VOWELS) for c, p in DECIPHER.items())

    manifest = load_records()
    transcriptions = load_transcriptions()

    eligible = {
        record_id
        for record_id, record in manifest.items()
        if record["identifier"].strip() in FAMILY_IDENTIFIERS
        and record["status"] == "unsolved"
    }
    assert set(RECORDS) == eligible == set(transcriptions), (eligible,)
    for record_id in RECORDS:
        record = manifest[record_id]
        assert record["status"] == "unsolved", record_id
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == EXPECTED_HASHES[record_id] == record["image_sha256"]
        assert cipher_letters(transcriptions[record_id]) <= set(DECIPHER), record_id
        plaintext = decipher(transcriptions[record_id])
        assert plaintext == EXPECTED_PLAINTEXT[record_id], (record_id, plaintext)

    # Independent spot probes.
    assert decipher("naeirujkylikyap") == "quyatilmonamour"
    assert decipher("gyaplijbaqikobu") == "journaldusamedi"
    assert decipher("idolosokizfopuojo") == "agenevemacheriele"
    return transcriptions


def main() -> None:
    transcriptions = verify()
    print("Eligibility, image hashes, and glyph coverage verified: 7/7 records")
    print("System: vowels +2 along aeiouy, consonants -2 along")
    print("  bcdfghjklmnpqrstvxz (25-letter French alphabet, no w)")
    print("Solved: 7 of 7\n")
    for record_id in RECORDS:
        print(record_id)
        print(f"  CT  {transcriptions[record_id]}")
        print(f"  PT  {decipher(transcriptions[record_id])}")


if __name__ == "__main__":
    main()
