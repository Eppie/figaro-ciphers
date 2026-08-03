#!/usr/bin/env python3
"""Verify F.5 and print deterministic first-line screening transforms.

This is a negative-results aid, not a decipherer. It deliberately avoids
selecting a stochastic "best" answer from a 41-letter sample.
"""

from __future__ import annotations

import hashlib
import json
import unicodedata
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RECORD_ID = "18800910-F5"
SOURCE = ROOT / "archive/1880/18800910-F5.jpg"
SOURCE_SHA256 = "28484396877bf2ff3af13632788e18c7dc8a8067f23b7a1236a187db492d82d6"
TRANSCRIPTION = "Allév’onpômi? gifvensivolümibinamé."


def fold(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text.casefold())
    return "".join(
        char for char in normalized
        if "a" <= char <= "z" and not unicodedata.combining(char)
    )


def caesar(text: str, shift: int) -> str:
    return "".join(chr((ord(char) - 97 - shift) % 26 + 97) for char in text)


def bacon_candidates(text: str) -> list[tuple[int, bool, str]]:
    bits = "".join("0" if char in "aeiouy" else "1" for char in text)
    output = []
    for offset in range(5):
        for inverted in (False, True):
            stream = bits[offset:]
            if inverted:
                stream = stream.translate(str.maketrans("01", "10"))
            values = [int(stream[index:index + 5], 2) for index in range(0, len(stream) - 4, 5)]
            reading = "".join(chr(97 + value) if value < 26 else "?" for value in values)
            output.append((offset, inverted, reading))
    return output


def main() -> None:
    records = []
    with (ROOT / "archive/records.jsonl").open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["record_id"] == RECORD_ID:
                records.append(record)
    assert len(records) == 1
    record = records[0]
    assert record["status"] == "unsolved"
    assert record["cipher_details"] == ""
    assert record["solution_or_note"] == ""
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == SOURCE_SHA256

    letters = fold(TRANSCRIPTION)
    print(f"verified {RECORD_ID}: {len(letters)} letters; source initially unsolved")
    print("odd:", letters[::2])
    print("even:", letters[1::2])
    print("pair-swap:", "".join(letters[index:index + 2][::-1] for index in range(0, len(letters), 2)))
    print("Caesar candidates:")
    for shift in range(26):
        print(f"  {shift:2d}: {caesar(letters, shift)}")
    print("vowel/consonant Bacon candidates:")
    for offset, inverted, reading in bacon_candidates(letters):
        print(f"  offset={offset} inverted={int(inverted)}: {reading}")


if __name__ == "__main__":
    main()
