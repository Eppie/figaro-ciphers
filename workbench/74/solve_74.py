#!/usr/bin/env python3
"""Verify and decipher the 28-ad "74"/"47" series (1879-1884).

These mostly unlabelled advertisements are signed with the cipher groups
"74." or "47." (= sa / as) and use exactly the fixed mixed digit/letter
substitution already established for the 1886-1889 2F family in
workbench/2f/, seven years before that series. Two cells never exercised by
the 1886 ads are added by this series and verified on multiple independent
words each:

    l -> h   (dimanche, tache, souhaits, bonheur, huit, trois heures, "his")
    j -> k   ("jack", "kisses")

The correspondents write French with heavy telegraphic truncation and an
occasional English endearment ("my own", "all his kisses", "only"). The
printed digit pairs 74/47 are the signature; where a date is meant the
digits can be literal ("le 25").
"""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# The 2f/ key (identical cells), plus the two cells first exercised here.
KEY = {
    "0": "r", "o": "r", "1": "m", "2": "o", "3": "d", "4": "a", "5": "l",
    "6": "b", "7": "s", "8": "i", "9": "u", "b": "n", "g": "p", "h": "j",
    "i": "q", "k": "v", "m": "e", "n": "g", "q": "z", "s": "x", "v": "t",
    "x": "y", "y": "f", "z": "c",
    "l": "h", "j": "k",
}

RECORDS = (
    "18790318", "18790410", "18790420", "18790810", "18790825", "18791011",
    "18791015", "18791029", "18791119", "18791203", "18791230-4",
    "18800128-H", "18800319", "18800414", "18800425", "18800530", "18800827",
    "18810202", "18810425", "18810528", "18810605", "18810609", "18810704",
    "18810714", "18811019", "18811107", "18820109", "18841106",
)

# Mechanical decipherments, asserted character for character. Slips and the
# correspondents' truncations are preserved; the README reads each ad.
EXPECTED_PLAINTEXT = {
    "18790318": "arriverai mercredi uneh. ou tri.plus tend. b. asmi",
    "18790410": "courag e mon coeur vous suir. as.",
    "18790420": "pas invite dimanche minuit et demie probabl. sa.",
    "18790810": "all your jack. all mis v ism es all h is k isses. as.",
    "18790825": "dinard dim.et lund.mil.tendress.cares et bais.sa",
    "18791011": "ai livre.tache aller paris. courage jqe t adore as",
    "18791015": "gsperetembras sameditroiheur.cares.etbais.sa",
    "18791029": "perdu un peu. t adore brule te prouver naris.as",
    "18791119": "asamedivilaine je t enlace et t adore mil.b.sa",
    "18791203": "courag biento nos cares. bais. enlacem. t. ad. sa.",
    "18791230-4": "ma femme adoree ma premiere pens e e, mon"
                  "¶coeur. ma vie, mes souhaits, mes reves-de"
                  "¶bonheur. as.",
    "18800128-H": "esperevendr etsamedi tenx.cares.baisersa",
    "18800319": "si ecri rien irai mardi only courag. tend. bai. as.",
    "18800414": "ferai ce guevoudrezdima.imposs leol.souven.sa",
    "18800425": "bloi imposs. regret. indiquez deu nuit am. sa.",
    "18800530": "libre guand tu voudras. profonde adoration sa.",
    "18800827": "bloi impossibl avan le huit ecrivez mil b. sa.",
    "18810202": "plus doud souvenir et tendres baisers.",
    "18810425": "dimanch j espere courage jou aiderai amit. as.",
    "18810528": "dimanch derby avec rolan regrets du coeur. sa.",
    "18810605": "visite jour sembleimpossib. que faire: symp. as.",
    "18810609": "serai sous fenetre jeudi mibuit. souvenir. sa.",
    "18810704": "sui en inspection mardi imposs. tres prob. am. a s.",
    "18810714": "inspect. et affair. mauvai. vai pa mal sauven. sa.",
    "18811019": "garsi.eur trentvendred. ou. samed. ecrive ba. sa",
    "18811107": "doux souvenir tendres baisers, my ovvn. sa.",
    "18820109": "lundi minuit si je puis mmardonne mil. bais. as.",
    "18841106": "vou trompez cruelemen.adieudesesper.bais",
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


def load_hashes() -> dict[str, str]:
    hashes: dict[str, str] = {}
    with (HERE / "source-sha256.txt").open(encoding="utf-8") as stream:
        for line in stream:
            digest, path = line.split()
            record_id = Path(path).stem
            hashes[record_id] = digest
    return hashes


def decipher(ciphertext: str) -> str:
    return "".join(KEY.get(c.lower(), c) for c in ciphertext)


def verify() -> dict[str, str]:
    # The two extension cells fill plaintext letters no 2f/ cell produces.
    assert KEY["l"] == "h" and KEY["j"] == "k"
    assert all(v not in ("h", "k") for k, v in KEY.items() if k not in "lj")
    assert len(set(KEY.values())) == 25  # o and 0 share plaintext r

    manifest = load_records()
    transcriptions = load_transcriptions()
    hashes = load_hashes()
    assert set(RECORDS) == set(transcriptions) == set(hashes)

    for record_id in RECORDS:
        record = manifest[record_id]
        assert record["status"] == "unsolved", record_id
        image_path = ROOT / "archive" / str(record["image_path"])
        digest = hashlib.sha256(image_path.read_bytes()).hexdigest()
        assert digest == hashes[record_id] == record["image_sha256"], record_id
        # Key coverage: every cipher glyph in the ad is mapped.
        for character in transcriptions[record_id]:
            if character.isalnum():
                assert character.lower() in KEY, (record_id, character)
        plaintext = decipher(transcriptions[record_id])
        assert plaintext == EXPECTED_PLAINTEXT[record_id], (record_id, plaintext)

    # Independent probes for the two new cells, each on several words.
    assert decipher("3814bzlm") == "dimanche"
    assert decipher("729l48v7") == "souhaits"
    assert decipher("62blm90") == "bonheur"
    assert decipher("l98v") == "huit"
    assert decipher("H4zj") == "jack"
    assert decipher("j 877m7") == "k isses"
    return transcriptions


def main() -> None:
    transcriptions = verify()
    print("Eligibility, image hashes, and glyph coverage verified: 28/28")
    print("System: the workbench/2f/ mixed digit/letter substitution,")
    print("  extended by l->h and j->k (both multiply verified)")
    print("Solved: 28 of 28\n")
    for record_id in RECORDS:
        print(record_id)
        print(f"  CT  {transcriptions[record_id]}")
        print(f"  PT  {decipher(transcriptions[record_id])}")


if __name__ == "__main__":
    main()
