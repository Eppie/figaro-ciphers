#!/usr/bin/env python3
"""Apply the recovered VTA substitution key to manually checked cipher spans.

The output is intentionally literal. The VTA writer made frequent substitution
errors, and the newspaper introduced additional typographical errors. Readable
editorial reconstructions therefore belong in README.md, not in this function.
"""

from __future__ import annotations


# High-confidence mappings are supported by repeated words and long cribs:
# nvd8 pl843 = BLUE DRESS; qvxf8l4 = FLOWERS;
# +x5pmh +xl5t6r = MONDAY MORNING; pmlvt5r = DARLING.
#
# Plaintext I/J share cipher t. The literal output below uses "i", with the
# contextual J readings documented in README.md. Cipher u normally reads K,
# although the writer repeatedly used u where I was intended.
KEY = {
    "+": "m",
    "0": "c",
    "1": "r",
    "2": "t",
    "3": "s",
    "4": "s",
    "5": "n",
    "6": "n",
    "7": "e",
    "8": "e",
    "9": "f",
    "a": "h",
    "c": "r",
    "d": "u",
    "e": "v",
    "f": "w",
    "g": "x",
    "h": "y",
    "l": "r",
    "m": "a",
    "n": "b",
    "o": "c",
    "p": "d",
    "q": "f",
    "r": "g",
    "s": "h",
    "t": "i",
    "u": "k",
    "v": "l",
    "x": "o",
    "y": "p",
}


CIPHER_SPANS = {
    "1877-08-28 / VTAJ": (
        "4do8 m vx5r 2t+8 4t508 t sme85'2 q802 hxdl vty4 x5 +h vty4"
    ),
    "1877-09-01": "n8l5m6p Oxv+m52 +x52 4mt528 R857et9f8",
    "1877-09-14": "p8ml y82tl7 osx48 x9 +t58 n8md2h n87t5r+t58",
    "1877-09-18": "nlx2s8c4+ mlctmr8",
    "1877-09-27": "4t508 hxdl et4u2 vxe8 hxd n82l7l 2sm5 8e7l",
    "1877-10-03": (
        "ft2u5r 2x yxlzvt48 mrt5 t fx52 l8mp t2 nd2 "
        "m+ pht5r ft2s t8mvxd4h fah 2x st+ 5x2 2x +8 "
        "t vxe8 hxd 4x f8vg m5p 4x 2ldvh +h xr5 pmlvt5r "
        "o4t48 oxdvp ft28 m5p 28vg hxd 2s8l7 t4 t5 +h s8ml2"
    ),
    "1877-10-04": (
        "FAvg yd2 v82l7l t52x + tpq8 x58 48mlos f8vg "
        "+m os8l7 y82tl7 98 + x7 +mt5286mms 82 2xdtyel4"
    ),
    "1877-10-09": "V8td427 fst28 qvxf8l4",
    "1877-10-12": "y82tl7 osx48 nt85mt+ 87 tvxe8 hxd 4x",
    "1877-10-17": (
        "2d 5m4 ym4 8d p8t7d50l yvd4t8el3 txdl4 + mt4 "
        "v82817 y82 Osx48 t82mu + 7 nt 85 Tm2185p4 5xde8vg74"
    ),
    "1877-10-20": "hxdl+x2a8l4 v82l7l m2 t8d+x52",
    "1877-10-23": "m2 mnxd2 2f8vf7",
    "1877-10-31": "nvd8 pl843 4tg2s 2x + xlcyh 2d84pmh",
    "1877-11-06": (
        "tmou4 m5f8l 2x stx t5 ymlo8v ptq hxd vtu8 "
        "y82tl7 osx48 os8ltr"
    ),
    "1877-11-09": "fxyv qltpmf +xl5t6r",
    "1877-11-11": (
        "+x5pmh +xl5t4r qxl hxdl vd5o8 +h pmlvt5r "
        "y82tl7 osx48 t vxe8 hxd e8lh +dos"
    ),
    "1877-12-07": (
        "Hdx ml7 vt2ll7 pmlvt57 m5p vxe7 hdx ft2s mvl s7ml2s "
        "Ftvl 27vl mvl mnxd2 xdl 4sxy2t57 f75 ftvl"
    ),
    "1877-12-20": (
        "ost8 y82tl7 gxvg8 ad8 5x2l8 m+xdl 58 "
        "28 l85p7 ym5 +mvs8dl7e49 58+8 9mt4 ym4 ft4s "
        "ad8 2d +m tx84+ xt54"
    ),
    "1877-12-22": "Rlxft5s ft2s t+ym2u8507 m5p fm52 xq 487t5r fxd",
}


def decipher(ciphertext: str) -> str:
    output: list[str] = []
    for character in ciphertext:
        lower = character.lower()
        if lower in KEY:
            plain = KEY[lower]
            output.append(plain.upper() if character.isupper() else plain)
        elif character.isalnum():
            output.append("{" + character + "}")
        else:
            output.append(character)
    return " ".join("".join(output).split())


if __name__ == "__main__":
    for date, ciphertext in CIPHER_SPANS.items():
        print(date)
        print("  cipher: ", ciphertext)
        print("  literal:", decipher(ciphertext))
        print()
