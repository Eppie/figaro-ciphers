#!/usr/bin/env python3
"""Verify and demonstrate the numerical system used by the 14 YVES ads."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path


# Traditional French alphabet, omitting w.
PLAIN_ALPHABET = "abcdefghijklmnopqrstuvxyz"

# Cipher numbers 1..25 give this rotated plaintext alphabet.
NUMERIC_PLAINTEXT = "opqrstuvxyzabcdefghijklmn"


# These are deliberately short, image-checked probes rather than silently
# regularized full transcriptions. Ordinary letters printed between numbers
# are already plaintext. A dot separates glyphs; it has no cryptographic role.
PROBES: dict[str, tuple[tuple[str, str], ...]] = {
    "1888-10-08": (
        ("24.12", "ma"),
        ("8.20.16", "vie"),
        ("t'a.15.1.4.16", "tadore"),
    ),
    "1888-10-13": (
        ("20.d.16.12.l", "ideal"),
        ("16.5.p.16.4.A.25.c.16", "esperance"),
        ("a.8.e.25.20.R", "avenir"),
        ("15.e.2.a.5.5.e", "depasse"),
        ("4.e.8.e.5", "reves"),
        ("5.7.20.5", "suis"),
        ("5.a.25.5", "sans"),
        ("4.e.5.e.4.8.e", "reserve"),
    ),
    "1888-10-17": (
        ("12.15.1.4.16", "adore"),
        ("2.16.25.5.16e", "pensee"),
        ("3.7.20.6t16", "quitte"),
    ),
    "1888-10-23": (
        ("12.20.me.4", "aimer"),
        ("e.25.c.1.4.e", "encore"),
    ),
    "1888-10-30": (
        ("25.1.7.8.e.23.l.16.5", "nouvelles"),
        ("6.4.1.7.8.e.4.12.5", "trouveras"),
        ("23.16.t.6.4.16", "lettre"),
        ("14.4.16.7.11.1.6", "creuzot"),
        ("7.n.20.3.7.e", "unique"),
        ("2.e.25.5.e.16", "pensee"),
        ("4.e.8.1.20.4", "revoir"),
    ),
    "1888-11-11": (
        ("6.e.25.d.4.e.5.s.16", "tendresse"),
        ("6.4.a.25.5.2.1.4.6.e", "transporte"),
        ("4.e.14.e.8.4.a.5", "recevras"),
        ("20.n.17.20.n.20", "infini"),
        ("4.e.2.1.25.d", "repond"),
        ("a.8.e.25.20.r", "avenir"),
        ("17.20.n.20.4.a", "finira"),
    ),
    "1888-11-20": (
        ("4.e.14.7", "recu"),
        ("E.14.4.20.4.a.20", "ecrirai"),
        ("23.7.25.d.20", "lundi"),
        ("C.1.24.m.16.n.6", "comment"),
        ("8.a.5", "vas"),
        ("20.d.1.23.e", "idole"),
        # The ad mechanically gives chcri; the intended reading is ch(é)ri[e].
        ("14.19.c.4.20", "chcri"),
    ),
    "1888-11-25": (
        ("4.e.14.e.8.4.a.5", "recevras"),
        ("23.7.n.15.20", "lundi"),
        ("5.e.4.a.20", "serai"),
        ("4.1.24.e", "rome"),
        ("8.a.20.5", "vais"),
        ("b.20.e.25", "bien"),
        ("20.8.4.e.5.s.16", "ivresse"),
        ("a.17.f.1.23.16", "affole"),
        ("e.25.8.1.20.16", "envoie"),
        ("13.a.20.s.16.4.5", "baisers"),
        ("2.a.5.s.20.1.25.n.16.5", "passionnes"),
    ),
    "1888-12-05": (
        ("5.7.20.5", "suis"),
        ("d.16.5.16.5.2.16.4.e", "desespere"),
        ("2.a.4.6.20.4.a.20", "partirai"),
        # Printed 7 gives u; context requires 4→r: pour(r)ai.
        ("2.1.7.4.7.12.20", "pouruai"),
        ("24.20.16.7.9", "mieux"),
        ("6.1.7.6.16", "toute"),
        ("24.1.25", "mon"),
    ),
    "1888-12-09": (
        ("6.4.1.7.8.e.4.a.5", "trouveras"),
        ("23.e.6.t.4.e", "lettre"),
        ("2.1.5.6.16", "poste"),
        ("15.20.24.a.25.c.19.e", "dimanche"),
        ("4.e.25.d", "rend"),
        ("17.1.7", "fou"),
        ("13.1.n.19.e.7.4", "bonheur"),
        ("e.25.17.20.n", "enfin"),
        ("24.12.4.15.20", "mardi"),
    ),
    "1889-10-08": (
        ("12.15.1.4.16", "adore"),
        ("5.7.20.5", "suis"),
        ("6.1.20", "toi"),
        ("2.1.7.4", "pour"),
        ("2.12.5.5.20.1.25", "passion"),
    ),
    "1889-10-22": (
        ("20.d.1.23.e", "idole"),
        ("12.d.o.4.e", "adore"),
        ("6.1.20", "toi"),
        ("6.1.7.21.o.7.4.5", "toujours"),
        ("b.12.20.5.e", "baise"),
        ("6.16.5.23.e.8.4.e.5", "teslevres"),
        # The feminine e is absent in print: chéri[e]s.
        ("14.h.16.4.20.5", "cheris"),
    ),
    "1889-10-27": (
        ("4.e.14.7", "recu"),
        # Only one t is printed: let[t]re.
        ("23.e.6.r.16", "letre"),
        ("6.4.1.2", "trop"),
        ("6.a.4.15", "tard"),
        ("15.e.5.20.4.5", "desirs"),
        ("16.9.16.c.7.6.16.5", "executes"),
        ("6.1.7.6", "tout"),
        ("12.20.24.16", "aime"),
    ),
    "1889-11-05": (
        ("17.e.24.m.16", "femme"),
        ("4.16.14.16.8.4.12.5", "recevras"),
        ("12.15.23.16.4", "adler"),
        ("15.7.2.1.25.6", "dupont"),
        ("16.25.8.16.23.1.2", "envelop"),
        ("16.14.4.20.6.16", "ecrite"),
        ("21.1.20.16", "joie"),
        ("15.16.23.20.r.12.n.6.e", "delirante"),
        ("20.15.1.23.12.6.4.16", "idolatre"),
        ("13.20.16.25", "bien"),
        ("12.20.24.e.16", "aimee"),
    ),
}


SOURCES = {
    "1888-10-08": ("1888/18881008-YVES.jpg", "0fd9482209ad81a957a0e6e6622fad8c112b7644956a03e9826ccd7edd094a4d"),
    "1888-10-13": ("1888/18881013-YVES.jpg", "6f491148baf8fb2fd215ce4a4ee695bf59d38ae7023aabbffeabefb219bc6f28"),
    "1888-10-17": ("1888/18881017-YVES.jpg", "873d9750b38bf55f5758b88d13416871b473f2a86f0e274177976547312109b4"),
    "1888-10-23": ("1888/18881023-YVES.jpg", "1a5daec18506c9df550ca41f8c7f9c7aac1df09317058d3cc785208d9c1364f0"),
    "1888-10-30": ("1888/18881030-YVES.jpg", "f04c5af38cb700188f2fa299d198bb3310edb52ec12bcd8c432d15787f7cf712"),
    "1888-11-11": ("1888/18881111-YVES.jpg", "fc58bfa516d3d829a29d962d7c027f23506700d57d25e5a3975c3ef99e94f116"),
    "1888-11-20": ("1888/18881120-YVES.jpg", "bb29e403100038d204de09ced8cfe5e7c7f693491c9c8f6ac9c1256e96f5303e"),
    "1888-11-25": ("1888/18881125-YVES.jpg", "5ad1e049ebff5a7676a68470566f990d32bec6a7ebcd527be653030501d570a3"),
    "1888-12-05": ("1888/18881205-YVES.jpg", "0af8ee7210203d289399e6eb2badc431443c13754dd76d185862f9ddd5e66ae4"),
    "1888-12-09": ("1888/18881209-YVES.jpg", "8929525793d517fbcce92e9071a5c4fc1d24d1416e7972195fa015d8fdbb4c27"),
    "1889-10-08": ("1889/18891008-YVES.jpg", "18a686c6d65412925584718ff49285a8576580d3ce8ab31a765682c834630381"),
    "1889-10-22": ("1889/18891022-YVES.jpg", "1f36815cf351b927c7c9b926f1cd28bdfee9596a432838fdf6bc347e75147007"),
    "1889-10-27": ("1889/18891027-YVES.jpg", "490adb3c969e46ea0540139ac5a7229f36889cde597cd7650b6da25de565e19a"),
    "1889-11-05": ("1889/18891105-YVES.jpg", "c51899578e8e363526fc8615a6348d928d9f565dbf460ed9591afc0190046b9d"),
}


def decipher(text: str) -> str:
    """Replace numerical glyphs; leave ordinary printed letters untouched."""

    def replace_number(match: re.Match[str]) -> str:
        value = int(match.group())
        if 1 <= value <= 25:
            return NUMERIC_PLAINTEXT[value - 1]
        # Dates such as 26 and 29 are printed literally.
        return match.group()

    return re.sub(r"\d+", replace_number, text)


def letters_only(text: str) -> str:
    return "".join(character for character in text.lower() if character.isalpha())


def verify_key() -> None:
    assert len(PLAIN_ALPHABET) == len(NUMERIC_PLAINTEXT) == 25
    assert NUMERIC_PLAINTEXT == PLAIN_ALPHABET[14:] + PLAIN_ALPHABET[:14]
    for probes in PROBES.values():
        for ciphertext, expected in probes:
            assert letters_only(decipher(ciphertext)) == expected, (
                ciphertext,
                decipher(ciphertext),
                expected,
            )


def verify_source_eligibility() -> None:
    """Fail unless the dossier is exactly the archive's source-unsolved set."""
    archive = Path(__file__).resolve().parents[2] / "archive"
    eligible: dict[str, tuple[str, str]] = {}
    with (archive / "records.jsonl").open(encoding="utf-8") as records:
        for line in records:
            record = json.loads(line)
            if record["identifier"] == "YVES" and record["status"] == "unsolved":
                eligible[record["date"]] = (
                    record["image_path"],
                    record["image_sha256"],
                )

    assert len(PROBES) == 14
    assert SOURCES == eligible, (
        f"YVES eligibility mismatch: dossier={sorted(SOURCES)}, "
        f"archive={sorted(eligible)}"
    )


def verify_source_images() -> None:
    archive = Path(__file__).resolve().parents[2] / "archive"
    for path, expected_digest in SOURCES.values():
        actual_digest = hashlib.sha256((archive / path).read_bytes()).hexdigest()
        assert actual_digest == expected_digest, path


if __name__ == "__main__":
    verify_source_eligibility()
    verify_source_images()
    verify_key()
    print("14/14 YVES ads are source-unsolved; all source-image hashes verify.")
    print("key: 1..25 -> " + " ".join(NUMERIC_PLAINTEXT))
    print()
    for date, probes in PROBES.items():
        print(date)
        for ciphertext, expected in probes:
            print(f"  {ciphertext:<28} -> {expected}")
