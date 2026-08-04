#!/usr/bin/env python3
"""Verify and decipher the eight source-unsolved VE advertisements."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
IDENTIFIER = "VE"

# The established CH system: traditional French alphabet without w and CEAD.
ALPHABET = "abcdefghijklmnopqrstuvxyz"
INDEX = {letter: index for index, letter in enumerate(ALPHABET)}
KEY = "cead"

# Each segment is (starting phase, key steps skipped before printed letter
# positions, exact ciphertext, exact mechanical output).  Printed-letter
# positions are one-based and ignore spaces and punctuation.
SEGMENTS = {
    "18870912-VE": (
        (0, frozenset(), "ocricie txetug vevvirdk xesv.",
         "myrfaee quatre resterai sept."),
    ),
    "18871101-VE": (
        (0, frozenset(), "uirdk neyfm shry hhxvev cz coxf.",
         "serai jeudi sept heures au club."),
    ),
    "18880709-VE": (
        (0, frozenset(), "uyiv tsydv", "stis royat"),
        (0, frozenset(), "lzstxeu zkrgx emmt.", "jusquau vingt cimq."),
    ),
    "18880727-VE": (
        (0, frozenset(), "fmxdqzt iqzg.", "dixaout foug."),
        (0, frozenset(), "cplu nemdnsu", "allr lamalou"),
        (0, frozenset(), "cztyp.", "autun."),
    ),
    "18880923-VE": (
        (0, frozenset(), "kgi dosn itirh", "ici amon frere"),
        (0, frozenset({20}), "yinlt hu gqzzh cz alzluv.",
         "venir du douze au aixhut."),
    ),
    "18890720-VE": (
        (0, frozenset(), "oergk qigxmt", "mardi miduit"),
    ),
    "18890808-VE": (
        (0, frozenset(), "oirftidl.", "mercredi."),
    ),
    "18900105-VE": (
        (0, frozenset(), "Diay", "beau"),
        (1, frozenset({3}), "usemeyz issqmr", "qscieux espoir"),
    ),
}

HASHES = {
    "18870912-VE": "97ab7e4daf116940840b5e8d5da21196e926a8d79ec6a3c11747a5fa1fafda34",
    "18871101-VE": "7905cf3659b82ab6c3470f499366187cb3080f773b6d71fd05921c2a78c85e0c",
    "18880709-VE": "6ffe0aa4aa8605224788b821ec10d2c48d69d8498fd8a279ee978052b231b210",
    "18880727-VE": "de5b95d43992faa234f144e6c47426c96a32c13fc51d28f4d4da320d0146f98d",
    "18880923-VE": "27941bd6efa68572f12c67b55cab95b2fa39bc2792eac303581dd5871fc72864",
    "18890720-VE": "225131a2a3561b045f47c1d77ecabd0e064c947a32b0ae569bf6b243e536c144",
    "18890808-VE": "4c46d02a7cc2a98b32b367da0cfcab371537f4695d317464c656e51c85873508",
    "18900105-VE": "2078d36fed5a06ed62cecfd33eb39a5136a5d11d8038aa6d6845651e172ad405",
}

# (segment index, printed-letter position, printed cipher, corrected cipher)
CELL_CORRECTIONS = {
    "18880709-VE": ((0, 2, "y", "z"), (1, 15, "m", "n")),
    "18880923-VE": ((1, 15, "a", "d"),),
    "18890720-VE": ((0, 8, "g", "q"),),
    "18900105-VE": ((1, 1, "u", "t"), (1, 2, "s", "r")),
}

# (segment index, insert before printed-letter position, omitted cipher glyph)
MISSING_CIPHER = {
    "18880923-VE": ((1, 20, "l"),),  # omitted i of dix-huit
    "18900105-VE": ((1, 3, "h"),),   # omitted é/e of précieux
}

CORRECTED_LITERAL = {
    ("18880709-VE", 0): "suis royat",
    ("18880709-VE", 1): "jusquau vingt cinq.",
    ("18880923-VE", 1): "venir du douze au dixhuit.",
    ("18890720-VE", 0): "mardi minuit",
    ("18900105-VE", 1): "precieux espoir",
}

READINGS = {
    "18870912-VE": "?myrfaee? Quatre, resterai sept.",
    "18871101-VE": "Serai jeudi, sept heures, au club.",
    "18880709-VE": "S(u)is [à] Royat jusqu'au vingt ci(n)q.",
    "18880727-VE": (
        "Serai [le] dix août [à] Foug. Esp. v. voir mais v. suppl. "
        "all[e]r [à] Lamalou. Écriv. poste rest., Autun."
    ),
    "18880923-VE": (
        "Auc. lett. de v. Écriv. ici à mon frère vos proj. Tâch. venir "
        "du douze au (d)ix-hu[i]t. Amitiés."
    ),
    "18890720-VE": "Reçu lettre ser. Mardi mi(n)uit. J'écris.",
    "18890808-VE": "Ser. Mercredi. Ai écrit poste restante.",
    "18900105-VE": "Beau (p)(r)[é]cieux espoir — j'écris.",
}


def load_records() -> dict[str, dict[str, object]]:
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as stream:
        return {
            record["record_id"]: record
            for record in (json.loads(line) for line in stream)
        }


def load_transcriptions() -> dict[str, str]:
    with (HERE / "transcription.tsv").open(encoding="utf-8", newline="") as stream:
        return {
            row["record_id"]: row["ciphertext"]
            for row in csv.DictReader(stream, delimiter="\t")
        }


def decipher(
    ciphertext: str,
    starting_phase: int = 0,
    skip_before_letters: frozenset[int] = frozenset(),
) -> str:
    """Subtract CEAD on the 25-letter alphabet; nonletters do not advance."""
    output: list[str] = []
    phase = starting_phase
    printed_letter = 0
    for character in ciphertext:
        folded = character.casefold()
        if folded in INDEX:
            printed_letter += 1
            if printed_letter in skip_before_letters:
                phase += 1
            output.append(
                ALPHABET[(INDEX[folded] - INDEX[KEY[phase % 4]]) % len(ALPHABET)]
            )
            phase += 1
        elif folded.isascii() and folded.isalpha():
            raise ValueError(f"letter outside 25-letter alphabet: {character!r}")
        else:
            output.append(character)
    return "".join(output)


def cipher_letters_from_scoped(transcription: str) -> str:
    """Return letters outside diplomatic <clear-text> spans."""
    output: list[str] = []
    in_clear = False
    for character in transcription:
        if character == "<":
            assert not in_clear
            in_clear = True
        elif character == ">":
            assert in_clear
            in_clear = False
        elif not in_clear and character.casefold() in INDEX:
            output.append(character.casefold())
    assert not in_clear
    return "".join(output)


def repaired_ciphertext(record_id: str, segment_index: int, ciphertext: str) -> str:
    """Apply only the documented cell replacements and missing cipher glyphs."""
    corrections = {
        position: (printed, expected)
        for seg, position, printed, expected in CELL_CORRECTIONS.get(record_id, ())
        if seg == segment_index
    }
    insertions = {
        position: character
        for seg, position, character in MISSING_CIPHER.get(record_id, ())
        if seg == segment_index
    }
    output: list[str] = []
    printed_letter = 0
    for character in ciphertext:
        if character.casefold() in INDEX:
            printed_letter += 1
            if printed_letter in insertions:
                output.append(insertions[printed_letter])
            if printed_letter in corrections:
                printed, expected = corrections[printed_letter]
                assert character.casefold() == printed
                output.append(expected.upper() if character.isupper() else expected)
            else:
                output.append(character)
        else:
            output.append(character)
    assert set(corrections) <= set(range(1, printed_letter + 1))
    assert set(insertions) <= set(range(1, printed_letter + 1))
    return "".join(output)


def verify() -> dict[str, str]:
    records = load_records()
    transcriptions = load_transcriptions()
    eligible = {
        record_id
        for record_id, record in records.items()
        if record["identifier"] == IDENTIFIER and record["status"] == "unsolved"
    }
    assert eligible == set(SEGMENTS) == set(HASHES) == set(transcriptions)
    assert len(eligible) == 8

    assert len(ALPHABET) == 25 and "w" not in ALPHABET and KEY == "cead"
    for record_id in sorted(eligible):
        record = records[record_id]
        assert record["image_sha256"] == HASHES[record_id]
        image = ROOT / "archive" / str(record["image_path"])
        assert hashlib.sha256(image.read_bytes()).hexdigest() == HASHES[record_id]

        scoped_letters = cipher_letters_from_scoped(transcriptions[record_id])
        segment_letters = "".join(
            character.casefold()
            for _, _, ciphertext, _ in SEGMENTS[record_id]
            for character in ciphertext
            if character.casefold() in INDEX
        )
        assert scoped_letters == segment_letters, record_id

        for segment_index, (phase, skips, ciphertext, literal) in enumerate(
            SEGMENTS[record_id]
        ):
            assert decipher(ciphertext, phase, skips) == literal
            corrected_key = (record_id, segment_index)
            if corrected_key in CORRECTED_LITERAL:
                repaired = repaired_ciphertext(record_id, segment_index, ciphertext)
                assert decipher(repaired, phase) == CORRECTED_LITERAL[corrected_key]

    # Exact diagnostic anchors and two direct links to the earlier CH dossier.
    assert decipher("oirftidl") == "mercredi"
    assert decipher("uirdk neyfm shry hhxvev cz coxf") == (
        "serai jeudi sept heures au club"
    )
    assert decipher("cztyp") == "autun"
    assert decipher("osnitirhkgi") == "monfrereici"
    assert decipher("ggrlyizdcztyp") == "ecrivezaautun"
    return transcriptions


def main() -> None:
    transcriptions = verify()
    print("Eligibility, image hashes, cipher scoping and repairs verified: 8/8")
    print("System: CEAD Vigenere on abcdefghijklmnopqrstuvxyz (25 letters, no w)")
    for record_id in sorted(SEGMENTS):
        print(f"\n{record_id}")
        print(f"  source  {transcriptions[record_id]}")
        for phase, skips, ciphertext, literal in SEGMENTS[record_id]:
            print(f"  phase {phase}, skips {sorted(skips)}: {ciphertext}")
            print(f"    -> {literal}")
        print(f"  read  {READINGS[record_id]}")


if __name__ == "__main__":
    main()
