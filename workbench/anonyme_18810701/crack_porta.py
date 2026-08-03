#!/usr/bin/env python3
"""Test periodic Porta ciphers against the ANONYME ciphertext.

This is a negative-hypothesis search tool, not a claimed solution.
"""

from __future__ import annotations

import argparse
import math
import random
import unicodedata
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
CIPHERTEXT = (
    "elbjdsjglhrklnkijbrhlbiealaitpretielnhdbsjpteatevigrjxijhrtdlj"
)


def fold(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text).casefold()
    return "".join(c for c in normalized if not unicodedata.combining(c))


def gram_table() -> np.ndarray:
    corpus = ROOT / "research/sources/corpora/monte-cristo-t1/pg17989.txt"
    data = np.fromiter(
        (ord(c) - 97 for c in fold(corpus.read_text(errors="ignore")) if "a" <= c <= "z"),
        dtype=np.int64,
    )
    indices = (((data[:-3] * 26 + data[1:-2]) * 26 + data[2:-1]) * 26 + data[3:])
    counts = np.bincount(indices, minlength=26**4)
    return np.log(counts.astype(float) + 0.02)


def decipher(key: list[int]) -> str:
    output = []
    for position, character in enumerate(CIPHERTEXT):
        value = ord(character) - 97
        row = key[position % len(key)]
        if value < 13:
            plain = 13 + (value + row) % 13
        else:
            plain = (value - 13 - row) % 13
        output.append(chr(97 + plain))
    return "".join(output)


def score(text: str, table: np.ndarray) -> float:
    data = np.fromiter((ord(c) - 97 for c in text), dtype=np.int64)
    indices = (((data[:-3] * 26 + data[1:-2]) * 26 + data[2:-1]) * 26 + data[3:])
    return float(table[indices].sum())


def search(
    period: int,
    table: np.ndarray,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[float, str, str]:
    rng = random.Random(seed)
    best = (-math.inf, "", "")
    for _ in range(restarts):
        key = [rng.randrange(13) for _ in range(period)]
        plaintext = decipher(key)
        current = score(plaintext, table)
        for step in range(steps):
            temperature = 12.0 * (0.08 / 12.0) ** (step / max(steps - 1, 1))
            index = rng.randrange(period)
            old = key[index]
            key[index] = rng.randrange(13)
            candidate_text = decipher(key)
            candidate = score(candidate_text, table)
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current, plaintext = candidate, candidate_text
                if current > best[0]:
                    key_letters = "".join(chr(97 + 2 * value) for value in key)
                    best = current, plaintext, key_letters
            else:
                key[index] = old
    return best


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-period", type=int, default=20)
    parser.add_argument("--restarts", type=int, default=20)
    parser.add_argument("--steps", type=int, default=30_000)
    args = parser.parse_args()
    table = gram_table()
    results = []
    for period in range(1, args.max_period + 1):
        result = search(period, table, args.restarts, args.steps, 18810701 + period)
        row = result[0], period, result[1], result[2]
        results.append(row)
        print(row, flush=True)
    print("\nTOP")
    for row in sorted(results, reverse=True)[:10]:
        print(row)


if __name__ == "__main__":
    main()
