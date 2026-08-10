#!/usr/bin/env python3
"""Audit and decipher the mixed-symbol phase of the DIA/DIAb/DJA family."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


# Ciphertext -> plaintext.  Printed spaces are not dependable word breaks.
# Lowercase f is a rare homophone of 1 for plaintext e.
MIXED_KEY = {
    ",": "l",
    "0": "r",
    "1": "e",
    "2": "t",
    "3": "n",
    "4": "c",
    "5": "i",
    "6": "u",
    "7": "d",
    "8": "o",
    "9": "p",
    "d": "m",
    "e": "g",
    "f": "e",
    "i": "z",
    "j": "s",
    "n": "a",
}


EARLY_NUMERIC = {
    "18790724-DIA": (
        "811634951 : 0181633 821452390384 : 531847019-8090 : "
        "1638137096473444 035454197480370."
    ),
    "18790730-DIA": "<Je> 824811 <ai écr. t. les j. et> 64805273811.",
}


# Image-checked or OCR-assisted locating transcriptions.  A question mark is
# an insecure glyph, and an ellipsis is a deliberately untranscribed damaged
# span.  Clear material is enclosed in angle brackets.  These preserve source
# spacing even though it frequently cuts through plaintext words.
MIXED_TRANSCRIPTIONS = {
    "18790814-DIA": "N00511 7,13j?285 2868, 214861,01 719n5j.",
    "18790819-DIA": (
        "0125012,12. n63, d1045. 205j21 2,85371285 9,6n3701635j "
        "8,1217,01jj1j60d83 48160 <(4e)>."
    ),
    "18790820-DIA": "<(5e)> 2,n3652 211,85j 21d90. dn43,1051! 12285?",
    "18790820-DIAb": "<(6e)> 6313,1601j162,j 21j6772,51! 2n5d12087.",
    "18790905-DIA": (
        "3n5d19,612852868; 43,1016,8221 <mais> 8 1. "
        "1en0f1j 9,616,n5011 405j286j2,1j8,860j."
    ),
    "18790916-DIA": "134. 2,12. 1e. 71j62,121d90,2,n 1.16526 8; n5d11.",
    "18791003-DIA": "2,853205j21nd860; 6,868,1090. 2n98643, 1n78011.",
    "18791005-DIA": "N?35j162,1 2868; d52,2,19n5j. 7,n02862 d83nd860.",
    "18791014-DIA": "86211,850 dn 8, 771d. d57571d5 7,014n22 1?4n2,.",
    "18791028-DIA": "31j85j7,2,6j203j218,12n5d1 632,83e9n5j. 2,n.",
    "18791029-DIA": "9 203j21n6jj5 dn1,5141j2211,850dn8, 12 2n1,850.",
    "18791030-DIA": "421 3652 n1, 2859,612,011,1 9, 2,n 01n2, 219 7,n02.",
    "18791031-DIA": "2868, 017,0! 115178344836, 5n34112 17, 8?2n5d?.",
    "18791102-DIA": "d75 0132011 j5 7,8ij. j10n5?h. 9 7,85jj. 8,12n7.",
    "18791228-DIA": "2,853 71dn 9-n5d11 2,n1,85j2868, 2,n 711, 719n5j.",
    "18791230-DJA": "2ijdn 912,2,1 dn5201jj1 n78011 d858,1 j. 6,86.",
    "18800101-DJA": "983 03 7, 38?nd360j dn8? 4?90 7,n02 ? 1.75.",
    "18800221-DJA": "942,2,1682,2,1n78011 261jdn5,51 9,1219n5j12,n.",
    "18800326-DJA": "051301461 2631dn5d1j78347,2,6j d859,652n7.",
    "18800328-DJA": "1nj269? 783313861, 7,n06,5en08j57,8jj. 9n5j10j.",
    "18800331-DJA": "D5165, 201j6, n592, 1j67,7,7,nj n2,2753101,1372n7.",
    "18800517-DJA": "12n5j43,n0d. d475. 211,85j2868, n53j5.2n7 219,",
    "18800520-DJA": "869,6n37? dn 9,617143,n67j9n5j. 8,1en071 7, 285!",
    "18800523-DJA": "2,75 <4h30> n j 1,534 717,n62,n5j856, 71285 2n7.",
    "18800702-DJA": "865dn5j... 2087,205j21dn53213 7,2,6j2n07 dn.",
    "18800908-DJA": "26 1j2,0 7,2; n780n92,1 71jdn520 122,n 7,2, n78011.",
    "18800926-DJA": "4,85ne16,535 2n7 2868, 214861,01. 719n5j. 9062.",
    "18800930-DIA": "011, 2,75.869;60370137—4,017, 6,5e 944,5j752,6j.",
    "18801004-DJA": "Dn0754h30j21,5347,n6,9n5j12n98643,1n78011.",
    "18801029-DJA": "2,122017'n628d31 d1045 2 71 d. 8,42n7 12419n2,?",
    "18801101-DJA": (
        "261j6,82,2,1 2-n-6, nd853j9,61...52,4,n2,n71jj. "
        "637,081; d858,1jn5j9,618,12n5d1 7,2, ...9,618,nd. n j75 d575."
    ),
    "18810221-DJA": "N1,n32 7,137 n7,01j 712,853 48,dd1 717,01j 8,n7.",
    "18810908-DJA": "8,12n7 dnd?285? 8n57,168 869,6n37? 219n.",
    "18810922-DJA": "140 134 n <Nd. pour le> 28,12n7 21744, 19ndj.",
    "18811113-DJA": "d83 nd86016j1 83 d52,2,583 71 9ndj10j.",
    "18811228-DJA": "J10n5 d7d 51?39 92 dn2,1j3, 7,860 1d90 dn.",
    "18830809-DJA": "1,1370175 11 3,30 482471702 en0138?7.",
    "18830815-DJA": "8692,50 205j21dndj6,5712,1 8,12n7 8,n22137j.",
    "18830818-DJA": "3'8692;8, nd j834nd,5d7;1,1350j162,17,n05j,2'n780",
    "18830831-DJA": "j162,n7,n05j 1405j, 01371i1, j578jj. 8,12n7.",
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
            output.append(MIXED_KEY.get(character.lower(), character))
    return " ".join("".join(output).split())


def verify_key() -> None:
    # Long, independently recurring anchors from source-unsolved ads only.
    assert decipher("d1045") == "merci"
    assert decipher("205j21") == "triste"
    assert decipher(",85371285") == "loindetoi"
    assert decipher("48160") == "coeur"
    assert decipher(",n3652") == "lanuit"
    assert decipher("2n5d1") == "taime"
    assert decipher("31j85j") == "nesois"
    assert decipher("nd860") == "amour"
    assert decipher("d83nd860") == "monamour"
    assert decipher("0132011") == "rentree"
    assert decipher("j10n5") == "serai"
    assert decipher("dn5201jj1") == "maitresse"
    assert decipher("n78011") == "adoree"
    assert decipher("n5d1j") == "aimes"
    assert decipher("n53j5") == "ainsi"
    assert decipher("71285") == "detoi"
    assert decipher("en071") == "garde"
    assert decipher("nd86016j1") == "amoureuse"
    assert decipher("01371i") == "rendez"
    assert decipher("1en0f1j") == "egarees"


def eligible_records() -> dict[str, dict[str, str]]:
    root = Path(__file__).resolve().parents[2]
    result: dict[str, dict[str, str]] = {}
    with (root / "archive" / "records.jsonl").open(encoding="utf-8") as records:
        for line in records:
            record = json.loads(line)
            if (
                record["identifier"] in {"DIA", "DIAb", "DJA"}
                and record["status"] == "unsolved"
            ):
                result[record["record_id"]] = record
    return result


def verify_sources_and_eligibility() -> None:
    root = Path(__file__).resolve().parents[2]
    records = eligible_records()
    dossier_ids = set(EARLY_NUMERIC) | set(MIXED_TRANSCRIPTIONS)
    assert len(records) == 42
    assert len(EARLY_NUMERIC) == 2
    assert len(MIXED_TRANSCRIPTIONS) == 40
    assert dossier_ids == set(records)

    manifest: dict[str, str] = {}
    manifest_path = Path(__file__).with_name("source-sha256.txt")
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        checksum, relative_path = line.split("  ", 1)
        manifest[relative_path.removeprefix("archive/")] = checksum
    assert len(manifest) == 42

    for record in records.values():
        relative_path = record["image_path"]
        expected = manifest[relative_path]
        assert expected == record["image_sha256"]
        actual = hashlib.sha256(
            (root / "archive" / relative_path).read_bytes()
        ).hexdigest()
        assert actual == expected


if __name__ == "__main__":
    verify_sources_and_eligibility()
    verify_key()
    print("EARLY NUMERIC PHASE — unresolved")
    for record_id, ciphertext in EARLY_NUMERIC.items():
        print(f"{record_id}: {ciphertext}")
    print()
    print("MIXED-SYMBOL PHASE — 40 advertisements solved")
    for record_id, ciphertext in MIXED_TRANSCRIPTIONS.items():
        print(record_id)
        print(f"  cipher:  {ciphertext}")
        print(f"  literal: {decipher(ciphertext)}")
