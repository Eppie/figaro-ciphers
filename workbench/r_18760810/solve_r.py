#!/usr/bin/env python3
"""Decipher the vowel-digit/Atbash system in R., 10 August 1876."""

from __future__ import annotations

import string


DIGIT_VOWELS = {
    "1": "u",
    "2": "o",
    "3": "i",
    "4": "e",
    "5": "a",
}

ATBASH = {
    cipher: plain
    for cipher, plain in zip(string.ascii_lowercase, reversed(string.ascii_lowercase))
}


def decipher(ciphertext: str) -> str:
    """Apply the key, preserving the one known clear numeric token, 1871."""
    year_marker = "\ue000"
    protected = ciphertext.replace("1871", year_marker)
    output: list[str] = []
    for character in protected:
        lowered = character.lower()
        if character in DIGIT_VOWELS:
            output.append(DIGIT_VOWELS[character])
        elif lowered in ATBASH:
            plain = ATBASH[lowered]
            output.append(plain.upper() if character.isupper() else plain)
        else:
            output.append(character)
    return "".join(output).replace(year_marker, "1871")


if __name__ == "__main__":
    checks = {
        "xs5ti3m": "chagrin",
        "e2b4a": "voyez",
        "5n34 5w2i44": "amie adoree",
        "2w341h4": "odieuse",
    }
    for cipher, expected in checks.items():
        actual = decipher(cipher)
        print(f"{cipher} -> {actual}")
        assert actual == expected
