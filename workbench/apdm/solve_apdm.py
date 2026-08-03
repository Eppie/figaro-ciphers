#!/usr/bin/env python3
"""Reproduce the partial decryptions of the APDM Le Figaro series.

The base key comes from the solved 1893-08-16 APDM entry in Didier Müller's
database. Three additional homophones are inferred from unambiguous words in
the companion messages:

    7 -> g  from 7ar56 = GRACE
    i -> o  from b.i4f = M ONT
    n -> l  from z3ka4rn = JOURNAL

Periods in the ciphertext are being used as word separators. The function
below deliberately does not correct spelling, grammar, or encryption errors.
"""

from __future__ import annotations


KEY = {
    "1": "p",
    "2": "s",
    "3": "o",
    "4": "n",
    "5": "c",
    "6": "e",
    "7": "g",  # inferred
    "8": "i",
    "9": "d",
    "a": "r",
    "b": "m",
    "d": "q",
    "f": "t",
    "h": "v",
    "i": "o",  # inferred homophone of 3
    "j": "z",
    "k": "u",
    "l": "x",
    "m": "b",
    "n": "l",  # inferred homophone of x
    "q": "d",  # homophone of 9
    "r": "a",
    "t": "f",
    "u": "k",
    "v": "h",
    "w": "w",
    "x": "l",
    "y": "y",
    "z": "j",
}


CIPHERTEXTS = {
    "1893-07-05": (
        "1raq34.76.23ktta6.fa31.2r42.43kh6xn62."
        "1ra.7ar56.93446j.26kn.t382.rqa226.534k6.rb8."
    ),
    "1893-07-12": (
        "fa62.6bk.1ra.h32.q6kl.64h382.z.3m68ar8."
        "b6a58.z.65a82.b34.z3ka4rx.46.64h6aar8.132f6."
        "a62fr4f6.1a8h6.dk6.28.q6br4q6j.r.a6h38a.rb8."
    ),
    "1893-07-26": (
        "h32.5v6a2.16f8f2.b3f2.34f.k4.16k.5rxb6.br."
        "fa82f6226.b6a58.9k.t349.96.x.rh6.z.64h6aar8.b34."
        "z3ka4rn.r1a62.e.r3kf.f3kz3ka2.fr4f.fraf.28.5658."
        "h3k2.raa8h6.1a86a6.tra8a6.2rh38a.rb8."
    ),
    "1893-09-06": (
        "h32.qk6l.x6ffa62.b.i4f.tr8f.f6aa8mn6b64f."
        "q6.brx.h3k2.6f62.6453a6.23kttar4f6.6f.h3fa6."
        "1rkha6.rb8f86.13ka.b38.q8b84k6.z6.h6kl.f3kf."
        "f3kf.23ktta8a.br82.1ra.7ar56.1a3b6ff6j.b38.q6."
        "238746a.xr.5v6a6.8q3n6.64h3y6j.b38.1ra.x6ffa6."
        "5vra76.rqa6226.vrm8fk6xn6.x6.f85u6f.q."
        "rm3446b64f.z.r8.x6.b3y64.q'3mf648a.br."
        "53aa62134qr456.m864.brxv6ka6kl.6f.r8br4f.rb8."
    ),
}


def decipher(ciphertext: str) -> str:
    result: list[str] = []
    for character in ciphertext:
        lowered = character.lower()
        if lowered in KEY:
            plaintext = KEY[lowered]
            result.append(plaintext.upper() if character.isupper() else plaintext)
        elif character == ".":
            result.append(" ")
        elif character.isalnum():
            result.append("{" + character + "}")
        else:
            result.append(character)
    return " ".join("".join(result).split())


if __name__ == "__main__":
    for date, ciphertext in CIPHERTEXTS.items():
        print(date)
        print("  ciphertext:", ciphertext)
        print("  literal:   ", decipher(ciphertext))
        print()
