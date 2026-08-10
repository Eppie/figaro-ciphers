#!/usr/bin/env python3
"""Verify and decipher the source-unsolved K.P. ad of 1896-11-06."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOSSIER = Path(__file__).resolve().parent
RECORD_ID = "18961106-KP"
SOURCE_SHA256 = "35bd7125fdbb9473e7c3b8457f4cb2548f4f127346f4c641ada0b8627305e120"
ALPHABET = "abcdefghijklmnopqrstuvxyz"
CIPHERTEXT = (
    "Dvpsh svunbltx ql uhp zljc kl tvb tl xzvcdhub¶"
    "ycl bc t hptl lb xlual bvcqvcz h tvp xvczbhub¶"
    "ql bhptl hdlj bhub klmvzjla lb kl blukzlaa¶"
    "bc la tvu avcjp th qvpl ql dhpa lumpu' bl¶"
    "xzlualz iplu mvzb acz tvu jvlcz ycp bpkvsh."
)
PLAINTEXT = (
    "Voila longtemp je nai recu de mot me prouvant¶"
    "que tu m aime et pense toujour a moi pourtant¶"
    "je taime avec tant deforces et de tendress¶"
    "tu es mon souci ma joie je vais enfin' te¶"
    "prenser bien fort sur mon coeur qui tidola."
)


def caesar(text: str, alphabet: str, shift: int) -> str:
    output = []
    for character in text:
        folded = character.casefold()
        if folded not in alphabet:
            output.append(character)
            continue
        plain = alphabet[(alphabet.index(folded) + shift) % len(alphabet)]
        output.append(plain.upper() if character.isupper() else plain)
    return "".join(output)


def main() -> None:
    records = [json.loads(line) for line in (ROOT / "archive/records.jsonl").read_text().splitlines()]
    family = [record for record in records if record["identifier"] == "KP"]
    eligible = [record for record in family if record["status"] == "unsolved"]
    assert len(family) == 7 and [record["record_id"] for record in eligible] == [RECORD_ID]
    record = eligible[0]
    assert record["image_sha256"] == SOURCE_SHA256

    with (DOSSIER / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert rows == [{"record_id": RECORD_ID, "ciphertext": CIPHERTEXT}]

    digest, path = (DOSSIER / "source-sha256.txt").read_text().strip().split(maxsplit=1)
    assert path == "archive/" + record["image_path"]
    assert digest == SOURCE_SHA256 == hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    assert caesar(CIPHERTEXT, ALPHABET, 18) == PLAINTEXT
    assert caesar(PLAINTEXT, ALPHABET, -18) == CIPHERTEXT
    assert caesar("svunbltx", ALPHABET, 18) == "longtemp"
    assert caesar("svunbltx", "abcdefghijklmnopqrstuvwxyz", 18) != "longtemp"
    print(PLAINTEXT.replace("¶", " / "))


if __name__ == "__main__":
    main()
