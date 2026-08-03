#!/usr/bin/env python3
"""Reproduce the half-Atbash decipherments of the 1889 ETOILE pair."""

from __future__ import annotations


FIRST_HALF = "abcdefghijklm"
SECOND_HALF = "nopqrstuvwxyz"
KEY = {
    **dict(zip(FIRST_HALF, reversed(FIRST_HALF))),
    **dict(zip(SECOND_HALF, reversed(SECOND_HALF))),
}

CIPHERTEXTS = {
    "1889-02-03": (
        "Evme ti ryev bszje rivu szi fisvi it jiaei. "
        "Tysti ayz mai xysv tye."
    ),
    "1889-02-09": (
        "T'ialvmuui ji tysti ayz mai. Ti rysjvmeu leiz itvi "
        "m bszje xysv itvi xviu ji tye."
    ),
}


def transform(text: str) -> str:
    output: list[str] = []
    for character in text:
        lowered = character.lower()
        if lowered in KEY:
            transformed = KEY[lowered]
            output.append(
                transformed.upper() if character.isupper() else transformed
            )
        else:
            output.append(character)
    return "".join(output)


if __name__ == "__main__":
    for date, ciphertext in CIPHERTEXTS.items():
        print(date)
        print("  cipher:   ", ciphertext)
        print("  plaintext:", transform(ciphertext))
