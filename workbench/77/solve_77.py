#!/usr/bin/env python3
"""Expose the partial coordinate result for the eight 1886 ``77`` ads.

This is not a complete solution: the exact dictionary edition has not yet
been identified. After left-padding to five digits, every code group is
tentatively ``PPP:LL``, where ``PPP`` is a printed page and ``LL`` is a line
or entry coordinate. Known words below are contextual cribs, not source-book
lookups.
"""

from __future__ import annotations

import re


TRANSCRIPTIONS = {
    "1886-08-14": (
        "77. 2518 12 10707 2330 13 10231 69131 d 25403 14 11614 "
        "66427 15 50606 11614 et dim 52122 16 50606 12419 17 "
        "56923 pl. 18 34805 d 44322 j 7831 jam."
    ),
    "1886-08-15": (
        "77. v 58721 m 4514 prof; si v m 1524 soy 33811; pas 1 min "
        "m 13720 v 55613; 15434 j v 3019 et v parl à 31521; les "
        "43802 les 2510 48806 m 2133 ne 48806 pas; suis 33811 q. v "
        "lis. ceci 2518 d. n. 59231 44017."
    ),
    "1886-08-28": (
        "77. Ma 49126 43216 que j. voud. 69424 à v. 12509 v. 23033 "
        "et v. 32918 pl. vite à f. d. 66415! soy. 27523 57811 62918 "
        "v. 25618; di. m. 69726; 48809 m. v. 63421; j. v. 57142 m. "
        "13720 m. 70119 j. v. 1524 et v. 3010."
    ),
    "1886-09-01": (
        "77. d. v. sol. 62111 v. m. 13720 15803 l. v.? "
        "j. v. 1026 m. 6934"
    ),
    "1886-09-03": (
        "77. j. comp. dif. éc. et j. ap. pr. mais q. 1233 34733! "
        "j'éc. d 3007 20925 j. s. 58030 p. 63820 j. m. 1310 "
        "et j. 1026."
    ),
    "1886-09-07": (
        "77. 21419 av. p. mi. prof. d. 39532 26309 cep. 43425 av. "
        "écr. un mot. hot. 23517 est bi. 40414 mais j. tr. 17004 "
        "d. 63820 d. 26722 j. 5521 v. 41005 22805 m. 5117 1026."
    ),
    "1886-09-10": (
        "77 52932 v. av. p. 54223 39532 p. éc.? "
        "tou. m. inq. m. 6934."
    ),
    "1886-09-17": (
        "77. 23029 90; jam. m. 49609 v. 55613 "
        "j. v. 1026 et v. 3010."
    ),
}


# Contextual cribs only.  None is a source-book lookup, so these substitutions
# are useful for prose analysis but do not count as recovered codebook cells.
CONTEXTUAL_CRIBS = {
    "01026": "adorer",
    "01310": "affliger",
    "01524": "aimer",
    "06934": "chéri",
    "49609": "pensée",
    "55613": "quitter",
}


CODE_GROUP = re.compile(r"(?<!\d)\d{4,5}(?!\d)")


def address(group: str) -> tuple[int, int]:
    """Return the zero-padded ``(block, entry)`` address."""

    padded = group.zfill(5)
    block, entry = int(padded[:3]), int(padded[3:])
    return block, entry


def display(group: str) -> str:
    """Show a known headword or a literal unresolved block address."""

    padded = group.zfill(5)
    if padded in CONTEXTUAL_CRIBS:
        return f"[{CONTEXTUAL_CRIBS[padded]}?]"
    block, entry = address(group)
    return f"{{{block:03d}:{entry:02d}}}"


def decode(text: str) -> str:
    return CODE_GROUP.sub(lambda match: display(match.group()), text)


def verify() -> tuple[int, int]:
    """Return token/distinct-group counts after coordinate parsing."""

    groups = [
        match.group().zfill(5)
        for text in TRANSCRIPTIONS.values()
        for match in CODE_GROUP.finditer(text)
    ]
    for group in groups:
        address(group)
    return len(groups), len(set(groups))


if __name__ == "__main__":
    tokens, distinct = verify()
    print(f"{tokens} code tokens; {distinct} distinct")
    for date, transcription in TRANSCRIPTIONS.items():
        print(f"\n{date}\n{decode(transcription)}")
