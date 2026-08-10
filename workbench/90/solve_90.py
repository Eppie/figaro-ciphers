#!/usr/bin/env python3
"""Audit the 1886 ``90`` ads and their shared codebook addresses.

The numeric system is not marked solved: its exact source edition remains to
be identified.  A numeric group is mechanically normalized as ``PPP:LL``
(three-digit printed page plus two-digit line/entry coordinate).  The final
interpretation of LL must be verified from the source book itself.
"""

from __future__ import annotations

from collections import Counter
import re


# Only source-unsolved records belong in the working corpus.  The 23 December
# clipping is already solved in the source catalogue and is recorded below as
# an exclusion rather than silently mixed into the family statistics.
TRANSCRIPTIONS = {
    "1886-07-13": (
        "90. Merci d. t. 65415 d. t. 5522 d. t. 63622 je 1026, "
        "je 24709 t. 12413 pet. 50622; j'av. bes. de le dire."
    ),
    "1886-07-17": (
        "90. Si 15704 néc. pr. 53121 46307 mais 36116; cela 62425 "
        "64325; ap. pl. 43802 on 26924 15105 et 6703 23215; en att. "
        "pr. 5515 tr. 12210 puis de 62528, de 50622 av. 44514 et "
        "62722 sur 37204 d. 18130; d. 8532 tr. 50831; 3 p. 38206 et "
        "36526 p. 2 40020; 18704, 54809; 14923; 26722."
    ),
    "1886-07-18": "90. 37915 2133 44527; q. q. 4403 14624 sur moi.",
    "1886-07-19": (
        "90. Le 17 lis 64835, non 64325; 41501 50831 ap. 5 38206; "
        "p. v. 29013 j. v. 23023 m. 13720; à 67229 m. 1026"
    ),
    "1886-07-21": (
        "90. J. reç. 2 let. le 19. 28211 dit ri. 64835 av. 2. 43802; "
        "47108 20 23 24 28 30? 35742 57908 64821 surt. 59019. "
        "j 69536 qu. 3019. v. 9129 41023 d m. 70119."
    ),
    "1886-07-27": (
        "90. Suis q 49126 53926 tr 21909 q dem et jam 27923 d. v. "
        "13720; éc. p. res. à la 42731; voici 60721 2518; 28 3005 "
        "29 53604 30 54329 31 4405 ens. 7602 1025."
    ),
    "1886-07-31": (
        "90. Sauf contr. abs. j. 4513 38101 même 34202; si v. pas "
        "69536 38101 j 4513 anc 69521 et part. s; serai 12128 ou "
        "34202 suiv. circ; v. 67921 dab. 12128, calc. tem née p rép "
        "ut; j quit 42731 42802 6-h. s; éc. ens m 17129 p. res "
        "64529 v. 12318 ou 34202 si néc."
    ),
    "1886-08-04": (
        "90. j. reç let et j rép lundi s j ren proj si r nouv "
        "j v 3017 p 5524 v 50622; 13720 62323 m 70119 à v."
    ),
    "1886-08-08": (
        "90. Av. v. 45804 27404? env. m. 24608 par occ. 27523 "
        "64835; cr. v. 45736 fer. 65026 16525? nouv. 24224 pl "
        "24209 sem. pr.; j trav 17730 2201 pen. t us 2518 m 1224; "
        "j 68936 40025 50506 d 5522, 23029 45931 77."
    ),
    "1886-10-19": "90. 35742 cep v. inq. m 1224; si cr. 36116 pr. 53121.",
    "1886-10-24": "90. j 24910 52424 6425 j 3121 b. pl. 29535 q. 61323 il.",
    "1886-11-01": (
        "90. sem. long. s. let. j at. p. éc. cr. nouv. en 43301 "
        "5522 p. j."
    ),
    "1886-11-04": (
        "90. qu'arr't il? j ne sai. q. cro. j. cra. t. sui. b. tr. "
        "b. inq."
    ),
    "1886-12-31": (
        "90. Com. an. der. entr. s. cr. main d. mi; pl. q. ja. "
        "v. don. t."
    ),
}


SOURCE_SOLVED_EXCLUSIONS = {
    "1886-12-23": "90. j. tr. temps b. long; j. voud. conn. exact. v. proj.",
}


# Dates in the prose are excluded by requiring 4–5 digits.  The clipping uses
# unpadded coordinates, so 5522 becomes 05522.
CODE_GROUP = re.compile(r"(?<!\d)\d{4,5}(?!\d)")


def address(group: str) -> tuple[int, int]:
    """Normalize one group to its tentative printed-page coordinate."""

    padded = group.zfill(5)
    return int(padded[:3]), int(padded[3:])


def display(group: str) -> str:
    page, line = address(group)
    return f"{{{page:03d}:{line:02d}}}"


def decode(text: str) -> str:
    """Expose coordinates without inventing plaintext."""

    return CODE_GROUP.sub(lambda match: display(match.group()), text)


def groups() -> list[str]:
    return [
        match.group().zfill(5)
        for text in TRANSCRIPTIONS.values()
        for match in CODE_GROUP.finditer(text)
    ]


def verify() -> tuple[int, int, int]:
    all_groups = groups()
    return len(all_groups), len(set(all_groups)), max(int(group[-2:]) for group in all_groups)


if __name__ == "__main__":
    tokens, distinct, max_line = verify()
    print(f"{tokens} code tokens; {distinct} distinct; largest suffix {max_line:02d}")
    repeated = Counter(groups())
    print("Repeated:", " ".join(f"{g}×{n}" for g, n in repeated.items() if n > 1))
    for date, transcription in TRANSCRIPTIONS.items():
        print(f"\n{date}\n{decode(transcription)}")
