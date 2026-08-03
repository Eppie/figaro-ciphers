#!/usr/bin/env python3
"""Reproduce the decipherment of the eight L. S. advertisements from 1880.

Most five-digit groups index N.-C. Louis's 1871 French code dictionary.
Exceptional even-length strings over 1–5 use Louis's 5×5 spelling square.
The periods and spaces printed by Le Figaro are preserved in ``GROUPS``.
"""

from __future__ import annotations

from collections import Counter, defaultdict


GROUPS = {
    "1880-10-28": """
        01011 58597 01614 36958 79469 51558 311254111333 26141 12676
    """.split(),
    "1880-10-31": """
        41011 36177 57378 01012 46645 75280 63053 85353 28613
        123554 53498 66542 89323
    """.split(),
    "1880-11-02": """
        07623 14866 82742 03042 01011 58597 01614 311224 01113
        51341343345411 1441 78387 07825 75180 01911 62645 01011
        3112143324355441 75879 12676 5354 03042 01011
        31123545341415 43842 75879 11580
    """.split(),
    "1880-11-04": """
        74368 65421 27314 73768 01314 733 23143 131252111315221333
        34078 28825 08252 36289 13513413515421 83324 92850 85845
        54679 08013 93579 86825 64442 133313 95580 46431
    """.split(),
    "1880-11-08": """
        54098 01114 64331 65421 56290 53768 82742 51558 79469 38958
        28613 76169 02632 36958 71467 27935 01114 13377 37599 86225
        01111 23132 01741 06721 123554 01011 38358 01113 11299
        46714 01111 97968 5314 97770
    """.split(),
    "1880-11-09": """
        11599 85144 42187 94470 27011 76188 59460 11599 65742 22452
        58958 92678 85144 58697 89353 88645 3435 3352 22023 82742
    """.split(),
    "1880-12-23": """
        28613 77689 82742 75598 51489 51957 68432 83923 22123 95170
        36958 92350 03042 02643 03042 78969 36958 79469 41011 01113
    """.split(),
    "1880-12-25": """
        93988 94656 25723 63632 85144 27011 78770 78560 26141 12676
        58697 68514 41011 68943 07825 95768 07623 54096 51558
    """.split(),
}


# Manually verified clear/cipher context. Braces mark numerical strings.
CONTEXT = {
    "1880-10-28": (
        "Espère qu'as reçu mes plis impor., mon télégr. et m. chif. "
        "{all groups above}"
    ),
    "1880-10-31": "{all groups above}",
    "1880-11-02": "{all groups above}",
    "1880-11-04": (
        "Nom de {74368} que voyez souv. nommé est celui de {65421}. "
        "Signal. de {27314} reçu {73768}. a dû {01314}. Pas 2 3 {733}. "
        "ni {23143}. {131252111315221333}. pas {34078}. {28825}. "
        "{08252}. {36289}. pas pré {13513413515421}. {83324}. {92850}. "
        "un peu {85845}. assez {54679}. pour être {08013}. Humeur "
        "{93579}. {86825} cachée. Physion. gén. bonne. pas {64442}. "
        "ven {133313}. déjà {95580}. a dû {46431}."
    ),
    "1880-11-08": (
        "Il n'av. pas dit Vu, j'av. dit voir {54098}. c'ét. avis à "
        "{01114}. p. ma {64331}. {65421}. ignore autres. {56290}. "
        "{53768}. {82742}. mon {51558}. {79469}. ne {38958}. pas. "
        "T. est {28613}. {76169}. {02632}. de {36958}. {71467}. "
        "{27935}. {01114}. Ce q. me {13377}. c'est q. les {37599}. "
        "du {86225}. ne {01111}. {23132} pas. oui {01741}. {06721}. "
        "{123554}. {01011}. {38358}. voilà com. les rens. et {01113}. "
        "qui {11299}. la lett. {46714}. p. {01111}. faire {97968}. "
        "{5314}. ai b. {97770}."
    ),
    "1880-11-09": (
        "Dimanche. Chaque fois que je {11599}. {85144}. avec {42187}. "
        "{94470}. il y aura lettres {27011}. dep. la {76188}. {59460}. "
        "{11599}. le 1er {65742}. Ne pas tenir en {22452}. ni sur "
        "{58958}. mais sous {92678}. dit {85144}. Lu hier {58697}. "
        "lettre {89353}. {88645}. {3435}. {3352}. attendre mes avis, "
        "ma {22023}. {82742}. samedi."
    ),
    "1880-12-23": (
        "J'avais dit. {28613}. peut-être vous. {77689}. donc rien "
        "trahi pourquoi mal lire. Dois-je {82742}. te dire en {75598}. "
        "de ne pas {51489}. {51957}. ma {68432}. et {83923}. {22123}. "
        "{95170}. de {36958}. {92350}. à présent {03042}. {02643}. "
        "{03042}. {78969}. {36958}. {79469}. {41011}. {01113}."
    ),
    "1880-12-25": (
        "Vous ne comprîtes pas que. {93988}. à la {94656}. des {25723}. "
        "voulait dire gardez. {63632}. {85144}. Si vous jugez que mon "
        "{27011}. a ainsi disparu sans {78770}. Je mets. {78560}. "
        "{26141}. {12676}. de {58697}. {68514}. {41011}. {68943}. "
        "{07825}. {95768}. {07623}. {54096}. {51558}."
    ),
}

# Entries read from the exact Louis codebook cells.  Inflection is selected
# from the printed alternatives when reconstructing a sentence.
CODEBOOK = {
    "01011": "je",
    "01012": "tu",
    "01111": "te",
    "01113": "moi",
    "01114": "toi",
    "01314": "aimer",
    "01614": "aime",
    "01741": "fût",
    "01911": "est",
    "02632": "auprès",
    "02643": "avant",
    "03042": "comme",
    "06721": "malheureux",
    "07623": "petit",
    "07825": "pied",
    "08013": "sage",
    "08252": "sagace",
    "11299": "envoyais",
    "11580": "faire",
    "11599": "enverrai",
    "12676": "baiser",
    "13377": "confondre",
    "14866": "enfant",
    "22023": "bien",
    "22123": "bien-aimé",
    "22452": "bibliothèque",
    "23132": "convaincre",
    "23143": "coquin",
    "25723": "illustration",
    "26141": "mes",
    "27011": "pointage",
    "27314": "portrait",
    "27935": "pour",
    "28613": "si",
    "28825": "soigneux",
    "34078": "évaporer",
    "36177": "moins",
    "36289": "moquer",
    "36958": "mon",
    "37599": "preuve",
    "38358": "souffre",
    "38958": "soufre [= souffre]",
    "41011": "A",
    "42187": "couverture",
    "43842": "de",
    "46431": "mourir",
    "46645": "ne",
    "46714": "N",
    "51489": "affranchir",
    "51558": "adorer",
    "51957": "adieu",
    "53498": "demande",
    "53768": "délétère",
    "54096": "femme",
    "54098": "Figaro",
    "54679": "fin",
    "56290": "Q",
    "57378": "quatuor",
    "58597": "T",
    "58697": "ta",
    "58958": "table",
    "59460": "cinquante-cinq",
    "62645": "cavité",
    "63053": "désir",
    "63632": "dernier",
    "64331": "foi",
    "64442": "forme",
    "65421": "J",
    "65742": "jeudi",
    "66542": "officiel",
    "68432": "tendre",
    "68514": "tête",
    "68943": "tes",
    "71467": "amour",
    "73768": "dimanche",
    "74368": "G",
    "75180": "lequel",
    "75280": "les",
    "75598": "latin",
    "75879": "le",
    "76169": "pâle",
    "76188": "page",
    "77689": "relier",
    "78387": "torsion",
    "78560": "tout",
    "78770": "trace",
    "78969": "toujours",
    "79469": "Garonne",
    "82742": "chéri",
    "83324": "dû",
    "83923": "doux",
    "85144": "livre",
    "85353": "lire",
    "85845": "loquace",
    "86225": "passé",
    "86825": "passion",
    "88645": "tripotage",
    "89323": "Louis",
    "89353": "Marie",
    "92350": "cœur",
    "92678": "clé",
    "92850": "cœur",
    "93579": "égal",
    "93988": "effacer",
    "94470": "gris",
    "94656": "gomme",
    "95170": "maître",
    "95580": "malade",
    "95768": "ma",
    "97770": "rouer",
    "97968": "rieur",
}

# The short square alphabet is keyed independently of the main dictionary.
# Its letters read right to left.  One stable key accounts for 28 and 31 Oct.,
# 2, 8, and 9 Nov.; the descriptive message of 4 Nov. uses a changed key.
# The arrangement differs from Louis's printed specimen (11=a, 31=c there;
# 11=C, 31=S here), so this is a privately keyed square.  Two cells are
# single-attestation uncertainties rather than established homophones:
# 51=U only in the final letter of contenu (35 expected; possibly an
# enciphering or printing error) and 52=H only in the tentative hr block.
SQUARE_PLAINTEXT = {
    ("1880-10-28", "311254111333"): "reçois",
    ("1880-10-31", "123554"): "oui",
    ("1880-11-02", "311224"): "dis",
    ("1880-11-02", "51341343345411"): "contenu",
    ("1880-11-02", "1441"): "va",
    ("1880-11-02", "3112143324355441"): "voudrais",
    ("1880-11-02", "5354"): "oh",
    ("1880-11-02", "31123545341415"): "languis",
    ("1880-11-04", "131252111315221333"): "réfléchie",
    ("1880-11-04", "13513413515421"): "poseuse",
    ("1880-11-04", "133313"): "ère",
    ("1880-11-08", "123554"): "oui",
    ("1880-11-08", "5314"): "ah",
    ("1880-11-09", "3435"): "un",
    ("1880-11-09", "3352"): "hr",
}

CODE_ERRORS = {
    "38358": (
        "invalid row 53 on an odd page; 38858 reaches souffrir at p83 r58 c7"
    ),
    "42187": (
        "invalid coordinates; sentence requires couverture "
        "(the regular group would be 33787)"
    ),
    "59460": (
        "blank p95 r64 c9; 59469 reaches cinquante-cinq in c8"
    ),
    "79469": (
        "blank p97 r64 c8; 79460 reaches Garonne in c9; "
        "the recurring contextual sense may be the pet name garçon"
    ),
    "92350": (
        "invalid row 53 on an odd page; 92850 reaches cœur at p29 r58 c9"
    ),
}


def repeated_groups() -> list[tuple[str, int, list[str]]]:
    """Return exact printed groups occurring at least twice."""

    dates: defaultdict[str, list[str]] = defaultdict(list)
    for date, groups in GROUPS.items():
        for group in groups:
            dates[group].append(date)
    return sorted(
        (
            (group, len(group_dates), group_dates)
            for group, group_dates in dates.items()
            if len(group_dates) > 1
        ),
        key=lambda item: (-item[1], item[0]),
    )


def length_statistics() -> Counter[int]:
    return Counter(len(group) for groups in GROUPS.values() for group in groups)


def is_square_spelling(group: str) -> bool:
    """Recognize an unambiguously letter-spelled 5x5-square block."""

    return len(group) != 5 and len(group) % 2 == 0 and set(group) <= set("12345")


def square_pairs(group: str) -> list[str]:
    if not is_square_spelling(group):
        raise ValueError(f"not an unambiguous square spelling: {group}")
    return [group[index : index + 2] for index in range(0, len(group), 2)]


def decode_square(date: str, group: str) -> str:
    return SQUARE_PLAINTEXT.get(
        (date, group),
        "".join(f"[{pair}]" for pair in reversed(square_pairs(group))),
    )


def segment(stream: str, width: int, offset: int = 0) -> list[str]:
    """Split a digit stream at a fixed width, retaining only full units."""

    return [
        stream[start : start + width]
        for start in range(offset, len(stream) - width + 1, width)
    ]


def fixed_width_repeats(width: int) -> list[tuple[int, str, int]]:
    """Find fixed-width units repeated within messages at each possible offset."""

    result = []
    for offset in range(width):
        counts = Counter()
        for groups in GROUPS.values():
            counts.update(segment("".join(groups), width, offset))
        for unit, count in counts.items():
            if count > 1:
                result.append((offset, unit, count))
    return sorted(result, key=lambda item: (-item[2], item[0], item[1]))


def report() -> None:
    print("Printed-group lengths:", dict(sorted(length_statistics().items())))
    print()
    for date, groups in GROUPS.items():
        total = sum(map(len, groups))
        print(
            f"{date}: {len(groups):2d} printed groups, {total:3d} digits; "
            f"mod 4 = {total % 4}, mod 5 = {total % 5}"
        )

    print("\nExact repeated printed groups:")
    for group, count, dates in repeated_groups():
        print(f"  {group}: {count} × ({', '.join(dates)})")

    print("\nMost frequent four-digit units after blind concatenation:")
    for offset, unit, count in fixed_width_repeats(4)[:30]:
        print(f"  offset {offset}: {unit} ({count} ×)")

    print("\n5x5-square spellings (printed pairs, then plaintext):")
    seen = set()
    for date, groups in GROUPS.items():
        for group in groups:
            if is_square_spelling(group) and (date, group) not in seen:
                seen.add((date, group))
                print(
                    f"  {date}  {group:<18} "
                    f"{' '.join(square_pairs(group)):<26} {decode_square(date, group)}"
                )

    print("\nCodebook-layer reading:")
    for date, groups in GROUPS.items():
        reading = [
            CODEBOOK.get(
                group,
                decode_square(date, group) if is_square_spelling(group) else f"[{group}]",
            )
            for group in groups
        ]
        print(f"  {date}: {' '.join(reading)}")

    print("\nPrinted code errors:")
    for group, explanation in CODE_ERRORS.items():
        print(f"  {group}: {explanation}")


if __name__ == "__main__":
    report()
