#!/usr/bin/env python3
"""Decode the dictionary coordinates in the 1881–1882 A.I.M. advertisements.

The matching book is Napoléon Landais, *Petit dictionnaire des dictionnaires
français illustré* (1860).  A coordinate has the form PAGE.ENTRY for the left
column or PAGEaENTRY for the right column.  ENTRY counts bold headwords from
the top of that column; a continued entry from the preceding page is not
counted.

This script deliberately emits dictionary headwords, not silently normalized
French.  Inflection, clear one-letter abbreviations, printing errors, and the
correspondents' private shorthand are discussed in README.md.
"""

from __future__ import annotations

import re


ENTRY_WORDS = {
    "10.16": "adoratif",
    "10.18": "adorer",
    "15a28": "ajustement",
    "37a2": "arrivée",
    "42.14": "attendre",
    "43a18": "aujourd'hui",
    "50a5": "baiser",
    "50a6": "baiser",
    "61.15": "bichette",
    "61.21": "bidet",
    "61.24": "bien",
    "61.25": "bien-aimé",
    "66.20": "bon",
    "98.11": "chagrin",
    "102.2": "châsse",
    "102a22": "chaud",
    "104.13": "cher",
    "119a23": "compatir",
    "137.6": "côtier",
    "138.18": "couleur",
    "156a5": "déchiffrer",
    "163a17": "demi",
    "166.9": "dépêche",
    "173.6": "deux",
    "177a4": "dimanche",
    "184a18": "douteusement",
    "193.24": "écrire",
    "199.5": "embrasse",
    "204a19": "enfant",
    "230.27": "facule",
    "258a17": "gelée",
    "282a8": "heure",
    "302a7": "indiscrétion",
    "317.23": "je",
    "317a5": "jeudi",
    "319a14": "jusque",
    "328a23": "lettre",
    "329.25": "libeller",
    "349.10": "matin",
    "353.12": "merci",
    "356a2": "mignonne",
    "359a30": "moi",
    "373.3": "neuf",
    "380.5": "occasion",
    "397a22": "pardon",
    "400.10": "partout",
    "400.17": "pas",
    "401a19": "patelin",
    "406a7": "pensée",
    "406a9": "penser",
    "411a6": "petit",
    "428a12": "poste",
    "442.12": "prudence",
    "448.14": "quatre",
    "450a5": "quitter",
    "462.2": "reçu",
    "462a25": "redouter",
    "471a32": "répondre",
    "491a24": "sans-souci",
    "523.14": "sur",
    "532a28": "te",
    "534.23": "tendrement",
    "535a24": "terrinée",
    "540a14": "toi",
    "543a1": "toujours",
    "565.21": "vendredi",
    "565a15": "venir",
    "575a4": "vous",
    "575a11": "voyage",
}


TRANSCRIPTIONS = {
    "1881-12-30": (
        "Regret arrêt. 317.23 575a4 199.5 400.10. R.Y."
    ),
    "1881-12-31": (
        "Reçu 328a23 166.9 tous 10.18 compte bien 523.14 ; "
        "575a4 ; 177a4 ; 184a18 282a8. R.Y."
    ),
    "1882-01-20": (
        "258a17 pas 102.2 x 137.6 serai 565.21 d 373.3 r 163a17 "
        "et 448.14 m 163a17 faites votre possible. R.Y."
    ),
    "1882-01-25": (
        "Moi 42.14 t 43a18 de 173.6 r 163a17 m 319a14 d 448.14 "
        "b 565a15 si avez 380.5 x 442.12. R.Y."
    ),
    "1882-02-10": (
        "Ma 411a6 m. [438a?] tâchez de 565a15 r 448.14 m 282a8. "
        "Je vs. 10.18 ne 406a9 qu'à vs. R.Y."
    ),
    "1882-02-16": (
        "vs 406a7 b 411a6 m 353.12 b 401a19 d 535a24 m 575a4 "
        "b 15a28 x 61.21 r 534.23 p 50a5 m 329.25 b 400.10. R.Y."
    ),
    "1882-06-27": (
        "328a23 428a12 61.24 37a2 353.12 ; 61.25 156a5 230.27 "
        "138.18 317.23 406a9 540a14 543a1."
    ),
    "1882-07-05": (
        "61.15 61.25 317.23 10.18 328a23 317a5 349.10."
    ),
    "1882-07-07": (
        "66.20 575a11 61.25 119a23 98.11 450a5 204a19."
    ),
    "1882-08-09": (
        "575a11 491a24 462.2 328a23 359a30 193.24 317a5 356a2 "
        "104.13 317.23 575a4 10.16."
    ),
    "1882-10-04": (
        "462.2 173.6 166.9 397a22 400.17 471a32 462a25 302a7 "
        "532a28 10.18 50a6 102a22."
    ),
}


COORDINATE = re.compile(r"\b\d+(?:a|\.)\d+\b")


def decipher(text: str) -> str:
    """Replace every known coordinate with its literal dictionary headword."""

    def replace(match: re.Match[str]) -> str:
        coordinate = match.group(0)
        return ENTRY_WORDS.get(coordinate, "{" + coordinate + "}")

    return COORDINATE.sub(replace, text)


if __name__ == "__main__":
    for date, ciphertext in TRANSCRIPTIONS.items():
        print(date)
        print("  cipher: ", ciphertext)
        print("  literal:", decipher(ciphertext))
        print()
