#!/usr/bin/env python3
"""Apply the recovered partial key to the numbered 1886–1887 series."""

from __future__ import annotations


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
    # OCR sometimes renders the printed zero as lowercase o.
    "o": "l",
}

CIPHERTEXTS = {
    "1886-12-30 / 1": "87 be68 b6ct brpe fr5 87 268 74 n6 f7586 87 f50.",
    "1887-01-01 / 2": "frc 87e f681 360 46 frpt frpt sp5 f758 06 bopt.",
    "1887-01-04 / 3": "f63e 3m nrpe 8r5 87 268 74 ape 06f 86e3 f7586.",
    "1887-01-08 / 4": "8rc 74 f6cj 87 be68 b6ct 7p 87f 87 f50 06167p.",
    "1887-01-11 / 5": "1rcn 874 6f 3m6e 6brp n6 jl 7536 7 074 87 j56.",
    "1887-01-13 / 6": "87 b6f 268 n6 f68 75c sp6 8rc 785 3m6e5 15 nr05.",
    "1887-01-18 / 7": "Crc n63e 1 7c3 a4e f61b brpes, n6 f74 87 f50 3m6.",
    "1887-01-20 / 8": "8rfm 500 f5 j b7t e54 b6f ep6 rp 3rcf5cp6 b1ef.",
    "1887-01-21 / 9": "58brtt e6j f6e 1rpo opc4 tr5e e5 ae7j 63e o 74.",
}


def decipher(ciphertext: str) -> str:
    output: list[str] = []
    for character in ciphertext:
        lowered = character.lower()
        if lowered in KEY:
            plain = KEY[lowered]
            output.append(plain.upper() if character.isupper() else plain)
        elif character.isalnum():
            output.append("{" + character + "}")
        else:
            output.append(character)
    return " ".join("".join(output).split())


if __name__ == "__main__":
    for label, ciphertext in CIPHERTEXTS.items():
        print(label)
        print("  cipher: ", ciphertext)
        print("  literal:", decipher(ciphertext))
        print()
