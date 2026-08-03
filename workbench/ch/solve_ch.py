#!/usr/bin/env python3
"""Decipher the source-unsolved CH advertisements with the verified CEAD system."""

from __future__ import annotations

import json
from pathlib import Path


# Traditional 25-letter French alphabet: W is omitted.
ALPHABET = "abcdefghijklmnopqrstuvxyz"
KEY = "cead"

# Each tuple is (starting phase in CEAD, image-checked ciphertext). Separate
# tuples mark separately started or interrupted encrypted passages.
CIPHERTEXTS: dict[str, tuple[tuple[int, str], ...]] = {
    "1882-11-11": ((3, "Xgrdmkclnquurgegzfiaxgpx"),),
    "1883-01-14": ((0, "Yeivrerxk"),),
    "1883-11-02": ((0, "Yingtidlpiui"),),
    "1884-01-31": ((0, "Tzepqrtkef"), (0, "Sziqbi")),
    "1884-03-31": ((3, "lingktrigktrigdprxvmrk"),),
    "1884-04-10": ((0, "qr phtgex ni thosijpegh fi mde vingtisv9"),),
    "1884-07-03": ((0, "kgimgzalfmx, hvaeqfvegk"),),
    "1884-07-17": ((0, "Uzive xghtaalu"), (0, "limduxoy oi")),
    "1884-07-30": ((0, "evickgetxijdkjalvcroxtieghenx"),),
    "1884-08-05": ((0, "Lipdtx"), (0, "yaoltghbqol")),
    "1884-08-18": ((2, "ssx9vevy e ayvzn"), (0, "qoqghveugmel")),
    "1884-08-31": ((0, "dirqevd"), (0, "osnitirhkgi")),
    "1884-09-18": (
        (0, "hyeugtauvm"),
        (0, "ggrlyizdcztyp"),
        (3, "scvsog"),
    ),
    "1884-09-25": (
        (0, "hsrpg pexyve gg tayyve"),
        (0, "tzoitentqms"),
        (0, "yeiveyuukr exgr lrtvalpi"),
    ),
    "1884-10-16": (
        (0, "Lipdtxvhpthrhtm oqbi"),
        (0, "ggrlyizdxglyd"),
    ),
    "1884-10-26": ((1, "qigk xoohirlps"),),
    "1884-11-26": (
        (0, "Li nh fsuxg tay"),
        (0, "osnlpheokaxgxsh"),
        (0, "grtug royn"),
    ),
    "1884-12-16": ((0, "Liugkin xqzs fexvhphrhim"),),
    "1884-12-22": (
        (
            0,
            "Vsux cvrdpke scv sfjqixb ilog nuuh xiogrch gy trxy "
            "earpitxi pdt jayuxe lpyeurvexcyirp he fg uuh urn "
            "pevidyeix fmt vxv eyene kkxtrk ve gg xckomte. "
            "Li yrxx aloi trxxdhxd",
        ),
    ),
    "1885-01-02": (
        (0, "Li yrxx epdvavui trxxdhxb"),
        (0, "Li rhym lqu pevegtt"),
    ),
    "1885-02-07": (
        (0, "Fisrni dh ysuv ulvrkv srxjfucrth"),
        (0, "Cyoyu heyz"),
    ),
    "1885-02-14": ((0, "pisrxjf ugdpoxx"),),
    "1885-05-06": (
        (0, "uemhfm ryg faobec"),
        (0, "gqbucxsh vsuv fiua"),
    ),
    "1885-07-22": ((0, "nitugrth gy astis dx glydnexcmmh"),),
    "1885-08-04": ((0, "Yeivefoytpepqrt"),),
    "1885-08-27": ((0, "gqbucxsh vsuv fiua"),),
    "1885-09-07": ((0, "Uzivetaukx"),),
    "1885-10-10": (
        (0, "Fmmdpghh gy pdtx lh yingtidl uziu uiice toyt yrrkx jrxvs"),
    ),
    "1885-10-15": ((0, "Osn egeusgve xtispep jhtisxg"),),
    "1885-11-03": ((0, "Rerv yingtidl"), (0, "Liugk")),
    "1885-11-21": ((0, "uirdk e P. gx aiqiy dhxbay ymnjv xesy"),),
    "1885-11-24": (
        (0, "oetxtmsxg"),
        (0, "ysuycmmh"),
        (0, "kgi ogsncg"),
    ),
    "1885-12-26": (
        (0, "rsuu nsngtis vgval kgi og lulv icu epue"),
        (0, "vsnv"),
    ),
    "1886-01-27": ((0, "fijhxhi"),),
    "1886-02-15": (
        (0, "fmrh rersgvsrpre rppe xcyeuc"),
        (0, "usy fepmh"),
    ),
    "1886-06-29": (
        (0, "Veckgd ezkyeu uenvtifyuiz"),
        (0, "nihylty"),
    ),
    "1886-07-26": ((0, "Uzive vajcyz pkiuc"),),
    "1886-08-20": (
        (0, "osnitirh"),
        (0, "jssdhjaltis"),
        (0, "gpbucxshvruy fiua"),
    ),
    "1886-09-10": ((0, "Hveugtauv petxmneq"),),
    "1886-12-19": ((0, "yingtidl"),),
    "1887-05-06": ((0, "oel gkxpui"),),
}

# This clipping does not yet reproduce enough coherent plaintext to identify
# its operative system definitively. It remains in the source-preservation and
# eligibility checks, but its plaintext is not recovered.
UNRESOLVED_DATES = {"1882-11-11"}


def decipher(ciphertext: str, starting_phase: int = 0) -> str:
    """Apply Vigenere subtraction on the 25-letter alphabet."""
    output: list[str] = []
    phase = starting_phase
    for character in ciphertext:
        lower = character.lower()
        if lower not in ALPHABET:
            output.append(character)
            continue
        cipher_index = ALPHABET.index(lower)
        key_index = ALPHABET.index(KEY[phase % len(KEY)])
        output.append(ALPHABET[(cipher_index - key_index) % len(ALPHABET)])
        phase += 1
    return "".join(output)


def verify_source_eligibility() -> None:
    """Fail if the dossier differs from the archive's source-unsolved CH set."""
    records_path = Path(__file__).resolve().parents[2] / "archive" / "records.jsonl"
    eligible_dates: set[str] = set()
    with records_path.open(encoding="utf-8") as records:
        for line in records:
            record = json.loads(line)
            if record["identifier"] == "CH" and record["status"] == "unsolved":
                eligible_dates.add(record["date"])

    dossier_dates = set(CIPHERTEXTS)
    assert len(CIPHERTEXTS) == 41
    assert dossier_dates == eligible_dates, (
        f"CH eligibility mismatch: dossier-only={sorted(dossier_dates - eligible_dates)}, "
        f"archive-only={sorted(eligible_dates - dossier_dates)}"
    )
    assert len(dossier_dates - UNRESOLVED_DATES) == 40


def verify_key() -> None:
    # Independent checks from source-unsolved advertisements only.
    assert decipher("Yeivrerxk") == "vaisparti"
    assert decipher("Yingtidlpiui") == "vendredineuf"
    assert decipher("Sziqbi") == "quinze"
    assert decipher("ggrlyizdxglyd") == "ecrivezauclub"
    assert decipher("qigk xoohirlps", 1) == "midi solferino"
    assert decipher("gqbucxsh vsuv fiua") == "embrasse tous deux"
    assert decipher("osnitirh") == "monfrere"
    assert decipher("kgi ogsncg") == "ici leonze"
    assert decipher("yingtidl") == "vendredi"
    assert decipher("lingktrigktrigdprxvmrk", 3).endswith("pourmoi")


if __name__ == "__main__":
    verify_source_eligibility()
    verify_key()
    for date, segments in CIPHERTEXTS.items():
        status = "UNRESOLVED" if date in UNRESOLVED_DATES else "SOLVED"
        print(f"{date} / {status}")
        for starting_phase, ciphertext in segments:
            print(f"  phase {starting_phase}: {ciphertext}")
            print(f"            -> {decipher(ciphertext, starting_phase)}")
        print()
