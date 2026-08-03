#!/usr/bin/env python3
"""Decode the frequency-weighted homophonic alphabet in the Jane ads.

The table assigns one number to each consonant (in alphabetical order,
omitting W) and large contiguous ranges to the five vowels:

    25..37 -> a     38..50 -> e     51..58 -> i
    59..69 -> o     70..74 -> u

Numbers 1..24 carry b..z, again omitting W; those base entries include the
first E, I, O, and U homophones. A begins at 25. The newspaper's spaces often
divide one plaintext word into several chunks, so this script shows both the
source grouping and a mechanical concatenation.
"""

from __future__ import annotations

from collections import Counter


# A vertical bar marks a word break. Full stops inside words separate numbers.
# Question marks are deliberately not used: uncertain readings are documented
# in README.md rather than made silently interchangeable with cipher symbols.
TRANSCRIPTIONS = {
    "1886-09-06": (
        "19|33.55.12.44|4.19|21.59.18|3.37|9.13.18|19.30|"
        "15.4.13.18.42|12.62.13|2|14.4.71.17|18.25.8.6.13.42|"
        "43.19|18.62|72.5|17.4|3.48|13.14.19.17.48|18.4.15|"
        "31.17|32.19.8.14.13|39|15|43.17.15.42|19.74.55.19.4|"
        "6.70.40.17.8.18|19.62.52|18.4.17.25|"
        "2.63.13.18.14.11.36.19.53.13|34|19.25"
    ),
    "1886-09-08": (
        "41.46.5.62.17.12.35.19|3.47|2.48|"
        "9.14.70.17.13.25.11|13.44|15.42.71.19|18.73.5|8|17.4|37|"
        "4.13.21.43.11|63.15|49.17|11.41.18|4.15.31.13.18|3.47|"
        "12.14.13|2.14|4.20.17|11.4.18|4.25.8.18.4.17.18|11.4.18|"
        "2.35.17.43.18|49.18.19.14.20.18|11.42.18|"
        "18.4.13.19.8.12.4.13.19.18|3.47|12.14.13.37.12.62.74.17|"
        "16.70.4|9|47.13.21.63.8.4|7.14.19.4.11|3.45|"
        "6.4.13.4.21.4|38.12.33"
    ),
}

SYMBOLS = "abcdefghijklmnopqrstuvxyz"  # ordinary 25-letter French alphabet

# This is printed before the first ciphertext with a drop-cap 9.  Comparison
# with nearby ads whose identifiers are known (for example, "77.") shows that
# it is one clear three-digit identifier, not the cipher symbols 9 and 48.
IDENTIFIERS = {"1886-09-06": "948", "1886-09-08": None}


def parse(transcription: str) -> list[list[int]]:
    """Parse dot-separated number groups and bar-separated words."""

    return [
        [int(symbol) for symbol in word.split(".")]
        for word in transcription.split("|")
    ]


def collapse(symbol: int) -> int:
    """Map a printed number to a residue for the diagnostic IC calculation."""

    return (symbol - 1) % 25


def collapsed_words(transcription: str) -> list[list[int]]:
    return [[collapse(symbol) for symbol in word] for word in parse(transcription)]


def symbolic(transcription: str) -> str:
    """Render the misleading-but-useful modulo-25 diagnostic ciphertext."""

    return " ".join(
        "".join(SYMBOLS[symbol] for symbol in word)
        for word in collapsed_words(transcription)
    )


def index_of_coincidence(values: list[int]) -> float:
    counts = Counter(values)
    total = len(values)
    if total < 2:
        return 0.0
    return sum(count * (count - 1) for count in counts.values()) / (
        total * (total - 1)
    )


def combined_statistics() -> tuple[float, float]:
    raw: list[int] = []
    reduced: list[int] = []
    for transcription in TRANSCRIPTIONS.values():
        for word in parse(transcription):
            raw.extend(word)
            reduced.extend(collapse(symbol) for symbol in word)
    return index_of_coincidence(raw), index_of_coincidence(reduced)


def decipher_symbol(symbol: int) -> str:
    """Return the mechanically determined plaintext for a number."""

    if not 1 <= symbol <= 74:
        raise ValueError(f"cipher number outside 1..74: {symbol}")
    if 25 <= symbol <= 37:
        return "a"
    if 38 <= symbol <= 50:
        return "e"
    if 51 <= symbol <= 58:
        return "i"
    if 59 <= symbol <= 69:
        return "o"
    if 70 <= symbol <= 74:
        return "u"
    # 1->b, 2->c, ..., with W omitted; 25 would wrap to A but is handled above.
    return SYMBOLS[symbol % len(SYMBOLS)]


def decipher_groups(transcription: str) -> list[str]:
    return [
        "".join(decipher_symbol(symbol) for symbol in word)
        for word in parse(transcription)
    ]


def decipher(transcription: str) -> str:
    return " ".join(decipher_groups(transcription))


if __name__ == "__main__":
    for date, transcription in TRANSCRIPTIONS.items():
        print(date)
        print("  source groups:", " / ".join(decipher_groups(transcription)))
        print("  mechanical:   ", decipher(transcription))
    raw_ic, reduced_ic = combined_statistics()
    print("\nDiagnostic that led to the table (not the deciphering rule):")
    print(f"  combined raw IC:        {raw_ic:.5f}")
    print(f"  combined modulo-25 IC:  {reduced_ic:.5f}")
