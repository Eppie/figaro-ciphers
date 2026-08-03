#!/usr/bin/env python3
"""Apply the two exact Y7 keys and inventory the unenciphered notices.

Y7 has three successive modes:

* 1889-11-08 through 1889-11-15: Caesar shift on a 25-letter alphabet;
* 1889-12-06 through 1894-02-21, with occasional plaintext exceptions:
  reversed 25-letter alphabet (Atbash without W);
* eight individual notices printed as ordinary abbreviated French.

The newspaper sometimes uses the glyph ``3`` in place of the letter ``m``.
It is normalized before decipherment.  Bulk OCR remains deliberately noisy;
the image-checked examples below are the mechanical regression checks.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ALPHABET_25 = "abcdefghijklmnopqrstuvxyz"
EARLY_DATES = {
    "18891108",
    "18891111",
    "18891115",
}
PLAIN_DATES = {
    "18920622",
    "18920623",
    "18930327",
    "18940205",
    "18940309",
    "18940331",
    "18940424",
    "18940814",
}

# Directly checked against the three original clipping images.  The printed
# 3/m glyph is transcribed as ``3`` here and normalized by the decoder.
EARLY_TRANSCRIPTIONS = {
    "18891108": (
        "Y7 egb-b. bpz. B. bbx. sad. f. j. elh. e. 3af. f. loa."
    ),
    "18891111": (
        "Y7. fd. fdte. f. elh. B. F. a3pt. elgq. 3lx. Ugz. l3et. "
        "naybda. tybdg. bd. az. Bldftd. lbdpe. Hapg. ldo. fdte. "
        "lzzth. Z. aep. pzh. qx. Ytx. fpzo. 3lt."
    ),
    "18891115": (
        "Y7. lt. nd. f. nazf. F'amp. ggdt. Bxltze. 3l. Up. f. lo."
    ),
}


def substitution_key(plain_alphabet: str) -> dict[str, str]:
    return dict(zip(ALPHABET_25, plain_alphabet))


EARLY_KEY = substitution_key(ALPHABET_25[14:] + ALPHABET_25[:14])
MIRROR_KEY = substitution_key(ALPHABET_25[::-1])


def decipher(text: str, key: dict[str, str]) -> str:
    """Decipher while retaining capitalization, spacing, and punctuation."""
    output = []
    for character in text:
        if character == "3":
            character = "m"
        lower = character.casefold()
        if lower in key:
            plain = key[lower]
            output.append(plain.upper() if character.isupper() else plain)
        else:
            output.append(character)
    return "".join(output)


def decipher_ad(text: str, key: dict[str, str]) -> str:
    """Leave the identifying Y7 heading clear and decipher only its body."""
    match = re.match(r"(\s*Y\s*\.?\s*7[\s.:-]*)(.*)", text, re.DOTALL)
    if not match:
        return decipher(text, key)
    return match.group(1) + decipher(match.group(2), key)


def decipher_early(text: str) -> str:
    """Advance ciphertext by 14 places in the alphabet without W."""
    return decipher_ad(text, EARLY_KEY)


def decipher_mirror(text: str) -> str:
    """Reverse the alphabet without W; this operation is an involution."""
    return decipher_ad(text, MIRROR_KEY)


def classify(date: str) -> str:
    if date in EARLY_DATES:
        return "caesar-25-plus-14"
    if date in PLAIN_DATES:
        return "plaintext"
    return "mirror-25"


def source_images(archive: Path) -> list[Path]:
    return sorted(archive.glob("*/*-Y7.jpg"))


def verify() -> None:
    assert decipher_early("fd fdte f elh") == "tr tris t sav"
    assert decipher_early("Bldftd lbdpe") == "Partir apres"
    assert decipher_early("Hapg ldo") == "Voeu ard"
    assert decipher_early("Ytx fpzo 3lt") == "Mil tend bai"
    assert decipher_early("lt nd f nazf") == "ai cr t cont"

    assert decipher_mirror("vugkn") == "desol"
    assert decipher_mirror("fh qli") == "tr inq"
    assert decipher_mirror("nuf J H") == "let P R"
    assert decipher_mirror("Fzxr uxh") == "Tach ecr"
    assert decipher_mirror("xklpeh hudul") == "conjur reven"
    assert decipher_mirror("fh 3znr") == "tr malh"
    assert decipher_mirror("Vugkn 3znzv") == "Desol malad"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--archive",
        type=Path,
        default=Path("archive"),
    )
    parser.add_argument(
        "--ocr",
        type=Path,
        default=Path("workbench/y7/ocr"),
    )
    parser.add_argument(
        "--show-ocr",
        action="store_true",
        help="decipher retained locating OCR (output is not authoritative)",
    )
    args = parser.parse_args()

    verify()
    images = source_images(args.archive)
    dates = [path.name[:8] for path in images]
    assert len(images) == 93, f"expected 93 Y7 images, found {len(images)}"
    assert len(set(dates)) == 93
    assert EARLY_DATES <= set(dates)
    assert PLAIN_DATES <= set(dates)

    counts = {
        mode: sum(classify(date) == mode for date in dates)
        for mode in ("caesar-25-plus-14", "mirror-25", "plaintext")
    }
    assert counts == {
        "caesar-25-plus-14": 3,
        "mirror-25": 82,
        "plaintext": 8,
    }

    print("Y7 inventory")
    for mode, count in counts.items():
        print(f"{mode}: {count}")
    print(f"total: {len(images)}")
    print("\nEarly image-checked transcriptions and mechanical outputs:")
    for date, text in EARLY_TRANSCRIPTIONS.items():
        print(f"\n{date}\n{text}\n{decipher_early(text)}")

    if args.show_ocr:
        print("\nNoisy bulk OCR outputs:")
        for path in sorted(args.ocr.glob("*.txt")):
            date = path.name[:8]
            text = path.read_text(encoding="utf-8").strip()
            mode = classify(date)
            if mode == "caesar-25-plus-14":
                plain = decipher_early(text)
            elif mode == "mirror-25":
                plain = decipher_mirror(text)
            else:
                plain = text
            print(f"\n{date} [{mode}]\n{plain}")


if __name__ == "__main__":
    main()
