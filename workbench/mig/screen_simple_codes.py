#!/usr/bin/env python3
"""Screen direct Morse and fixed five-bit readings of verified MIG/BMA digits.

This is deliberately a narrow falsification script.  It exhausts all six
assignments of the common symbols 1, 5, and 9 to dot, dash, and separator.
Printed group boundaries and verified rare symbols are also treated as hard
separators.  It does not claim to exhaust arbitrary private binary protocols.
"""

from __future__ import annotations

import itertools
import re
from collections import Counter

from analyze_verified import early_sequences, later_sequences


MORSE = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E",
    "..-.": "F", "--.": "G", "....": "H", "..": "I", ".---": "J",
    "-.-": "K", ".-..": "L", "--": "M", "-.": "N", "---": "O",
    ".--.": "P", "--.-": "Q", ".-.": "R", "...": "S", "-": "T",
    "..-": "U", "...-": "V", ".--": "W", "-..-": "X", "-.--": "Y",
    "--..": "Z", "-----": "0", ".----": "1", "..---": "2",
    "...--": "3", "....-": "4", ".....": "5", "-....": "6",
    "--...": "7", "---..": "8", "----.": "9",
}


def morse_screen(rows: list[tuple[str, str]]) -> None:
    print("direct ternary Morse models (rare symbols and printed bars are separators):")
    results = []
    for assignment in itertools.permutations((".", "-", "|")):
        mapping = dict(zip("159", assignment))
        valid = 0
        invalid = 0
        letters: Counter[str] = Counter()
        rendered: list[str] = []
        for _record_id, sequence in rows:
            encoded = "".join(mapping.get(character, "|") for character in sequence)
            for token in filter(None, re.split(r"\|+", encoded)):
                letter = MORSE.get(token)
                if letter is None:
                    invalid += 1
                    rendered.append("?")
                else:
                    valid += 1
                    letters[letter] += 1
                    rendered.append(letter)
        result = (
            valid / (valid + invalid),
            mapping,
            valid,
            invalid,
            letters,
            "".join(rendered[:80]),
        )
        results.append(result)

    assert len(results) == 6
    for ratio, mapping, valid, invalid, letters, sample in sorted(
        results, key=lambda result: result[0], reverse=True
    ):
        map_text = " ".join(f"{digit}->{mapping[digit]}" for digit in "159")
        frequent = " ".join(f"{letter}={count}" for letter, count in letters.most_common(8))
        print(
            f"  {map_text}: valid={valid} invalid={invalid} ratio={ratio:.3f};"
            f" top={frequent}; sample={sample}"
        )


def five_bit_screen(rows: list[tuple[str, str]]) -> None:
    # A Bacon/Baudot-like reading needs boundaries every five binary signs.
    # Check two natural policies: discard non-binary digits while continuing
    # within an ad, or treat every non-binary digit as a hard boundary.
    per_ad_lengths = []
    segmented_lengths = []
    for _record_id, sequence in rows:
        digits = re.sub(r"\D", "", sequence)
        per_ad_lengths.append(len(re.sub(r"[^15]", "", digits)))
        segmented_lengths.extend(len(part) for part in re.split(r"[^15]+", digits) if part)

    per_ad_moduli = Counter(length % 5 for length in per_ad_lengths)
    segmented_moduli = Counter(length % 5 for length in segmented_lengths)
    assert len(per_ad_lengths) == 141
    assert len(segmented_lengths) == 206
    assert per_ad_moduli[0] == 29
    assert segmented_moduli[0] == 33

    print("fixed five-bit boundary test for symbols {1,5}:")
    print(
        "  one stream per ad:"
        f" aligned={per_ad_moduli[0]}/{len(per_ad_lengths)};"
        f" length mod 5={dict(sorted(per_ad_moduli.items()))}"
    )
    print(
        "  split at 9/rare symbols:"
        f" aligned={segmented_moduli[0]}/{len(segmented_lengths)};"
        f" length mod 5={dict(sorted(segmented_moduli.items()))}"
    )


def main() -> None:
    rows = early_sequences() + later_sequences()
    assert len(rows) == 141
    morse_screen(rows)
    five_bit_screen(rows)


if __name__ == "__main__":
    main()
