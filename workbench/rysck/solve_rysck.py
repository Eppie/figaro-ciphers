#!/usr/bin/env python3
"""Verify and decipher the three source-unsolved Rysck ads of 1896."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent
ALPHABET = "abcdefghijklmnopqrstuvwxyz"

ADS = {
    "18960715": {
        "sha256": "940c58fd9758f765dad0141a234a9d04288945d85ec1d86c08e88c3fad54414f",
        "ciphertext": "J <est> sfdpoobjttbou ef upvu — wpvt buufoet upv-¶kpvst — pv fu dpnnfou fowpzfs cpvrvjo eftjsf¶— sfqpoefa qbs boobmft bjnfft — Sztdl.",
        "literal": "I <est> reconnaissant de tout — vous attends tou-¶jours — ou et comment envoyer bouquin desire¶— repondez par annales aimees — Rysck.",
    },
    "18960817": {
        "sha256": "58345f8fb9dc0e9d8cfc35aba80354f4b3d049d2ac8a1fe7aadf5e02d477175d",
        "ciphertext": "Jnqptt. rvjuu. hspvqf wbjt b mvdfsof fcsjt tfsbj¶hbsf Fqjobx mf 21 nfsdj bnjf sztdl.",
        "literal": "Imposs. quitt. groupe vais a lucerne ebris serai¶gare Epinaw le 21 merci amie rysck.",
    },
    "18960823": {
        "sha256": "f6a9f88fd5917cad448e1ee3d4579d1e2736d0b2be7a30d16e96be4fbe68997f",
        "ciphertext": "Sbqqfmf b nfs, gbn. nbm.-qbt nbdgjbwf m. joefdjt¶tvs qsphsbn., efwpjs jnqptf mf wpusf: m'bnjuit¶SZTL.",
        "literal": "Rappele a mer, fam. mal.-pas macfiave l. indecis¶sur program., devoir impose le votre: l'amiths¶RYSK.",
    },
}


def caesar_diplomatic(text: str, shift: int) -> str:
    output = []
    literal = False
    for character in text:
        if character == "<":
            literal = True
            output.append(character)
            continue
        if character == ">":
            literal = False
            output.append(character)
            continue
        folded = character.casefold()
        if literal or folded not in ALPHABET:
            output.append(character)
            continue
        transformed = ALPHABET[(ALPHABET.index(folded) + shift) % 26]
        output.append(transformed.upper() if character.isupper() else transformed)
    return "".join(output)


def load_records() -> dict[str, dict]:
    wanted = set(ADS) | {"18960808", "18960831"}
    records = {}
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            if record["record_id"] in wanted:
                records[record["record_id"]] = record
    return records


def main() -> None:
    records = load_records()
    assert set(ADS) < set(records)
    assert all(records[record_id]["status"] == "unsolved" for record_id in ADS)
    for control in ("18960808", "18960831"):
        assert records[control]["status"] == "solved"
        assert "rysck" in records[control]["solution_or_note"].casefold()

    with (DOSSIER / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        transcriptions = {row["record_id"]: row["ciphertext"] for row in csv.DictReader(stream, delimiter="\t")}
    assert transcriptions == {record_id: ad["ciphertext"] for record_id, ad in ADS.items()}

    manifest = {}
    for line in (DOSSIER / "source-sha256.txt").read_text().splitlines():
        digest, path = line.split(maxsplit=1)
        manifest[path] = digest
    for record_id, ad in ADS.items():
        record = records[record_id]
        relative = "archive/" + record["image_path"]
        digest = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        assert digest == ad["sha256"] == record["image_sha256"] == manifest[relative]
        literal = caesar_diplomatic(ad["ciphertext"], -1)
        assert literal == ad["literal"]
        assert caesar_diplomatic(literal, 1) == ad["ciphertext"]
        print(record_id, literal.replace("¶", " / "))


if __name__ == "__main__":
    main()
