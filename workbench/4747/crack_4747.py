#!/usr/bin/env python3
"""Retained recovery script for the 4747 trio of late 1879.

How the system fell out, reproducibly:

1. The 1879-11-25 advertisement separates every cipher number with a point
   and leaves "Je suis" and "de" in clear, giving three clean word patterns:
   [24 11 7 16 21] / [8 17 23] / [6 7 21 7 21 18 17 11 20].
2. The nine-number word repeats numbers at positions 2=4 and 3=5 with all
   other positions distinct.  Exactly one word in the Monte Cristo corpus
   lexicon (research/sources/corpora/monte-cristo-t1/) matches that
   pattern: DESESPOIR.  Propagating its letters makes [8 17 23] = ?o? and
   [24 11 7 16 21] = ?ie?s; an injective-key lexicon search leaves 19
   candidate fillings (viens/liens/tiens..., fou/cou/tou...).
3. Exactly one candidate's cells all satisfy a single linear rule, number =
   position + 2 in the traditional 25-letter French alphabet without w:
   viens / fou / ou, giving d6 e7 f8 i11 n16 o17 p18 r20 s21 u23 v24.
   Extending that rule to the whole alphabet (a=3 ..
   z=27) deciphers every remaining group: the concatenated 1879-12-19 ad
   parses uniquely (1 and 2 are never letter values, 0 occurs only inside
   10 and 20) as "venez et ecris chez casalta", and the label itself reads
   4747 = bebe.

Rejected along the way, kept here so they are not retried:

- The source database's partial note "Ecris. Je suis..." for 1879-11-25.
  The first word is VIENS; "ecris" is 75201121, printed with those numbers
  in the 1879-12-19 advertisement.
- Direct A=1..Z=26 and reversed Z=1..A=26 numbering (fail the 11-25
  patterns), an affine fit (no consistent solution on 25 or 26 letters),
  and 5x5 Polybius-style column numbering (C=11 matches but E, R, I, S do
  not).
- Reading the 1879-12-10 lowercase glyphs as damaged digits.  At high
  magnification the s/t/t/i match the face's cleartext letters in "Je suis"
  (and t twice with a worn crossbar), and their positions complete es-tu,
  et, and pitie as unenciphered letters.

Run from the repository root:  python3 workbench/4747/crack_4747.py
"""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CORPUS = ROOT / "research/sources/corpora/monte-cristo-t1/pg17989.txt"

WORD_A1 = [24, 11, 7, 16, 21]
WORD_A2 = [8, 17, 23]
WORD_A3 = [6, 7, 21, 7, 21, 18, 17, 11, 20]
WORD_B1 = [17, 23]

FRENCH_ALPHABET = "abcdefghijklmnopqrstuvxyz"


def lexicon() -> dict[int, set[str]]:
    text = CORPUS.read_text(encoding="utf-8").lower()
    text = unicodedata.normalize("NFD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    by_length: dict[int, set[str]] = {}
    for word in Counter(re.findall(r"[a-z]+", text)):
        by_length.setdefault(len(word), set()).add(word)
    return by_length


def extend(assignment: dict[int, str], numbers: list[int], word: str):
    new = dict(assignment)
    for number, letter in zip(numbers, word):
        if new.get(number, letter) != letter:
            return None
        if number not in new and letter in new.values():
            return None
        new[number] = letter
    return new


def main() -> None:
    by_length = lexicon()

    nine = [
        word
        for word in by_length[9]
        if word[1] == word[3]
        and word[2] == word[4]
        and len({word[0], word[1], word[2], *word[5:]}) == 7
    ]
    print("nine-number pattern matches:", nine)
    assert nine == ["desespoir"]

    solutions = []
    for w9 in nine:
        base = extend({}, WORD_A3, w9)
        for w5 in by_length[5]:
            a = extend(base, WORD_A1, w5)
            if not a:
                continue
            for w3 in by_length[3]:
                b = extend(a, WORD_A2, w3)
                if not b:
                    continue
                for w2 in by_length[2]:
                    c = extend(b, WORD_B1, w2)
                    if c:
                        solutions.append((w5, w3, w2, c))
    print(f"{len(solutions)} lexicon-consistent candidates, e.g.:")
    for w5, w3, w2, _ in solutions[:4]:
        print("  candidate:", w5, w3, w2)

    # The words alone leave lookalikes (liens/miens/tiens, cou/tou/you...).
    # The decisive observation: one candidate's cells all obey a single
    # linear rule, number = position + 2 in the no-w alphabet.
    regular = [
        (w5, w3, w2)
        for w5, w3, w2, key in solutions
        if all(
            number == FRENCH_ALPHABET.index(letter) + 3
            for number, letter in key.items()
        )
    ]
    print("candidates whose every cell fits number = position + 2:", regular)
    assert regular == [("viens", "fou", "ou")]

    full = {index + 3: letter for index, letter in enumerate(FRENCH_ALPHABET)}
    for run, expected in [
        ("24716727", "venez"),
        ("722", "et"),
        ("75201121", "ecris"),
        ("510727", "chez"),
        ("5321314223", "casalta"),
        ("4747", "bebe"),
    ]:
        parses = []

        def descend(position: int, prefix: str, digits: str = run) -> None:
            if position == len(digits):
                parses.append(prefix)
                return
            for width in (1, 2):
                chunk = digits[position : position + width]
                if len(chunk) == width and chunk[0] != "0" and int(chunk) in full:
                    descend(position + width, prefix + full[int(chunk)], digits)

        descend(0, "")
        print(f"{run} -> {parses}")
        assert parses == [expected]


if __name__ == "__main__":
    main()
