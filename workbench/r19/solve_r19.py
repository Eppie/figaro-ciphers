#!/usr/bin/env python3
"""Verify and decipher the eleven source-unsolved R19 advertisements."""

from __future__ import annotations

import hashlib
from pathlib import Path


# Ciphertext glyph -> plaintext letter.  Uppercase I is the same printed cell
# as lowercase i.  The one-off y and 1 are contextual homophones; see README.
KEY = {
    "0": "y",
    "1": "r",
    "2": "g",
    "3": "o",
    "4": "b",
    "5": "i",
    "6": "r",
    "7": "e",
    "8": "t",
    "9": "j",
    "a": "l",
    "b": "u",
    "c": "p",
    "d": "m",
    "e": "s",
    "f": "v",
    "h": "q",
    "i": "c",
    "I": "c",
    "m": "x",
    "n": "a",
    "N": "a",
    "p": "n",
    "r": "d",
    "v": "f",
    "y": "p",
}

MESSAGES = {
    "18790601-R19": "n83583b93b6ei3pv5npi7i3b6n278nr367",
    "18790615-R19": "e5i635mdnphbn58r3b87cnee352p7835cd3585r3a",
    "18790701-R19": "I37b6en52p67ybec6brp7i7er3b89ndn883b985r3",
    "18790717-R19": "67ibd76c5e5a7pi7nbee5i6b7ahbn883b9n8e7ba7",
    "18790722-R19": "97e3bva7dn68067c67prdnf57978n5deabh83b8",
    "18790801-R19": "i3b6n285r3an8c76i7b67mbp93b687i3bfr4n5e",
    "18790815-R19": "N8dc7pe77cn683b883b9p763b6f5fe5p7ec768nr36",
    "18790826-R19": "d76i5hb7ad52p3pcn683b1787nf7id359f5r3ai3pv",
    "18790831-R19": "87a5677e8de7ba43p7b6n4e7pid78b75p26n87n3b876",
    "18790908-R19": "7pr7i36r78657p9f5ere3bf7p78r7ec768f3br68nr36",
    "18790917-R19": "87i656r5i5nfnpr7cn6e58f7bmr5e93b69d7b6r8n5d",
}

IMAGE_HASHES = {
    "18790601-R19": "579297f7a6e0eb839ff70a643d2d222751f77f6b35691b8f1e930d8538ba3cca",
    "18790615-R19": "d185bc148d6299dca9a7fcb2967a2f80c9f3726a09d9e78b509de4e7f98ed597",
    "18790701-R19": "276dd0480b74b68b46b271d9c00ce13f294c2d160f30164e17fc22b96c0764c5",
    "18790717-R19": "43ee5b2ef4bf5a63a9a903979efe9eca1cc8e5073db188eb762647fc820408cf",
    "18790722-R19": "837ec6b23306b47c8e0e26171f653b7fb7238e06801a5f768243d34cc930fbc5",
    "18790801-R19": "d77c99cfe2b5700e7791ea5fc2a72744ee600437e09ccfd7e99e0e7965360a4d",
    "18790815-R19": "5afa42525ef3695987239689f3b3e2c9b901f0926565f6c17ea46a8fd5649d5b",
    "18790826-R19": "071fb56e05deb2f3ff2aa4a4d078dfe5b43ed92aab13276c59f75c8a7517c09c",
    "18790831-R19": "9c939a927462fdfa59b67c847ce0ded9d7d8f6f392079942034de326372ebfe4",
    "18790908-R19": "9ee1ff3e0863b40ecba0bfde17fc5c681873f999bf1a5385fe6c9f7d208f3c21",
    "18790917-R19": "04df91fae4193fa9e2c9304f3806e691c18f90650d7f4f8b37cf27c7316b151a",
}

ANCHORS = {
    "18790601-R19": (
        "atoi",
        "toujours",
        "confiance",
        "courage",
        "tadore",
    ),
    "18790615-R19": ("sicroixmanquait", "doutepas", "soignetoi"),
    "18790717-R19": ("recumer", "silenceaussicruel", "atseule"),
    "18790722-R19": ("lemartyre", "prendmavie"),
    "18790815-R19": ("mpensee", "partout", "sinesper", "tador"),
    "18790831-R19": ("telireest", "absenc", "metue", "ingrate"),
    "18790908-R19": ("rien", "souven", "esper", "tador"),
    "18790917-R19": ("depar", "sitveux", "disjour", "jmeur"),
}


def decrypt(ciphertext: str) -> str:
    return "".join(KEY[character] for character in ciphertext)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    mismatches: list[str] = []

    for record_id, expected in IMAGE_HASHES.items():
        year = record_id[:4]
        path = root / "archive" / year / f"{record_id}.jpg"
        if not path.is_file():
            mismatches.append(f"{record_id}: missing image")
        elif sha256(path) != expected:
            mismatches.append(f"{record_id}: SHA-256 mismatch")

    for record_id, ciphertext in MESSAGES.items():
        unknown = sorted(set(ciphertext) - set(KEY))
        if unknown:
            mismatches.append(
                f"{record_id}: unmapped glyphs {''.join(unknown)}"
            )
            continue
        plaintext = decrypt(ciphertext)
        for anchor in ANCHORS.get(record_id, ()):
            if anchor not in plaintext:
                mismatches.append(
                    f"{record_id}: missing plaintext anchor {anchor}"
                )

    if mismatches:
        raise SystemExit("\n".join(mismatches))

    print(
        f"verified {len(MESSAGES)}/{len(MESSAGES)} image hashes; "
        "all observed glyphs mapped"
    )
    print("cipher: " + " ".join(KEY))
    print("plain:  " + " ".join(KEY[glyph] for glyph in KEY))
    for record_id, ciphertext in MESSAGES.items():
        print(f"{record_id}\t{decrypt(ciphertext)}")


if __name__ == "__main__":
    main()
