#!/usr/bin/env python3
"""Apply the recovered E-series substitution to the 22 source transcriptions."""

from __future__ import annotations


# Ciphertext -> plaintext.  This is a simple monoalphabetic substitution, not
# a codebook.  The correspondents use digits 0-8 as nine of their cipher
# symbols.  Plaintext x and z do not occur in the E corpus, so their unused
# cipher equivalents cannot be recovered from these ads.
KEY = {
    "0": "l",
    "1": "b",
    "2": "f",
    "3": "c",
    "4": "d",
    "5": "i",
    "6": "e",
    "7": "a",
    "8": "m",
    "a": "g",
    "b": "p",
    "c": "n",
    "d": "k",
    "e": "r",
    "f": "t",
    "g": "y",
    "h": "w",
    "j": "v",
    "m": "h",
    "n": "j",
    "p": "u",
    "r": "o",
    "s": "q",
    "t": "s",
}


# These are conservative, image-checked readings.  A question mark represents
# a genuinely damaged glyph.  Obvious plaintext abbreviations and apparent
# enciphering/typesetting errors are left untouched.
CIPHERTEXTS = {
    "1884-01-12": "86e35 b6f 2688 mr880 b7t je75 s?5t g f56ct b7t.",
    "1884-01-13": "46t s f75 45f 06 e786c 86 e6b6ct 7 fr5 j56 3m6e56.",
    "1884-01-21": "067j n6p45 1rp0 8rc4 tr5e 70rc5 rp jr5? f7586.",
    "1884-02-27": "36 tr5e 7p 170 b6ct6 7 8r5 87 26886 n6 f7586 b7tt.",
    "1884-03-03": "f6cj 8rc trpj 4p 87f5c 87 3m6e56 fp.6t 8rc 78rpe.",
    "1884-03-14": "A074 grp m7j6 m60 m6pe 6fe6 b0 be6t fr5 8rc 78rpe.",
    "1884-05-03": (
        "a6c6 535 722 6f 5c36ef f6 2 e6j 458 3m70 rp 0pc4 "
        "41p0 tr5a 156c 1e6500 f681e 87 2688 74 87 f500g."
    ),
    "1884-06-09": "6cc f6 t7j trp22 87 3m6e56 e7tt 8r5 f7586.",
    "1884-12-20": (
        "8rfm t7gt 3r86t 87e45 5 7cth fm7f 5 8ptf 16 173d "
        "162re6 6c4 g67e e6j ber171 t78 27 72f 0rj."
    ),
    "1885-02-09": "8rc 1rcn 87 3m6e56 sp5 f6 45e7 n6 f74re6.",
    "1885-02-12": "F681e 6c 86 06j7cf 8rc 78rpe 87 26886 b7tt.",
    "1885-02-17": "E6f6cp 173d h64c 5 r'30r 3r86 9 r'30r b7b5 0rj.",
    "1885-05-04": "Rp5 n6 f7586 87 3m6e56 6f tp5t t6p0 t7ct fr5.",
    "1885-06-03": (
        "Hm6c 4p00 rc 63e 1rcn rc be5j b7t 87e5 b75c sprf "
        "5 0rj6 grp 8c 467e6tf h52 2re 6j6e 16 3708."
    ),
    "1885-06-21": "173d 850 h664 brpe j6c j6c4e 87f rp 7be 854.",
    "1885-06-25": "06f 2 2r5t b7e e54 87 3m6e56 mrh 5 85tt grp.",
    "1886-01-21": "36ef 0pc4 b7e n6 f74 87 26886 c6 b6ct6 sp7 fr5.",
    "1886-02-02": "17 h64 re fm j5 275e tr506f j6c4 87f rp 7be 854.",
    "1886-04-05": "Fm5t 25fm hre4 700 47gt b75cf 6f b6ct6 fr5.",
    "1886-05-31": "6cj b0p8 m5 7pe jrpo 6fe 7j c0 f74 87 268 3m6.",
    "1886-11-26": "7f t?h 36 ar 5t 5f bep4 he 5 0rj grp 467e0g.",
    "1886-12-18": "f6 j6ee rp sp7c4 jrp4e 8.5tre rp ep6 87 268 74.",
}


def decipher(ciphertext: str) -> str:
    output: list[str] = []
    for character in ciphertext:
        lower = character.lower()
        if lower in KEY:
            plain = KEY[lower]
            output.append(plain.upper() if character.isupper() else plain)
        else:
            output.append(character)
    return " ".join("".join(output).split())


if __name__ == "__main__":
    for date, ciphertext in CIPHERTEXTS.items():
        print(date)
        print(f"  cipher:  {ciphertext}")
        print(f"  literal: {decipher(ciphertext)}")
        print()
