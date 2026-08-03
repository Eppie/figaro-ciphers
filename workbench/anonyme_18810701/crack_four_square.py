#!/usr/bin/env python3
"""Test ANONYME against keyed Four-square digraphic ciphers.

The ordinary plaintext squares use the traditional French alphabet without w;
the two ciphertext squares are optimized independently. This is a search tool,
not a claimed solution.
"""

from __future__ import annotations

import argparse
import math
import random
import unicodedata
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
ALPHABET = "abcdefghijklmnopqrstuvxyz"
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


def decipher(first: list[str], second: list[str]) -> str:
    first_position = {letter: index for index, letter in enumerate(first)}
    second_position = {letter: index for index, letter in enumerate(second)}
    output = []
    for index in range(0, len(CIPHERTEXT), 2):
        left = first_position[CIPHERTEXT[index]]
        right = second_position[CIPHERTEXT[index + 1]]
        left_row, _ = divmod(left, 5)
        right_row, right_column = divmod(right, 5)
        left_column = left % 5
        output.append(ALPHABET[5 * left_row + right_column])
        output.append(ALPHABET[5 * right_row + left_column])
    return "".join(output)


def score(text: str, table: np.ndarray) -> float:
    data = np.fromiter((ord(c) - 97 for c in text), dtype=np.int64)
    indices = (((data[:-3] * 26 + data[1:-2]) * 26 + data[2:-1]) * 26 + data[3:])
    return float(table[indices].sum())


def search(
    table: np.ndarray,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[float, str, str, str]:
    rng = random.Random(seed)
    best = (-math.inf, "", "", "")
    for _ in range(restarts):
        first = list(ALPHABET)
        second = list(ALPHABET)
        rng.shuffle(first)
        rng.shuffle(second)
        plaintext = decipher(first, second)
        current = score(plaintext, table)
        for step in range(steps):
            temperature = 18.0 * (0.08 / 18.0) ** (step / max(steps - 1, 1))
            square = first if rng.randrange(2) == 0 else second
            left, right = rng.sample(range(25), 2)
            square[left], square[right] = square[right], square[left]
            candidate_text = decipher(first, second)
            candidate = score(candidate_text, table)
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current, plaintext = candidate, candidate_text
                if current > best[0]:
                    best = current, plaintext, "".join(first), "".join(second)
            else:
                square[left], square[right] = square[right], square[left]
    return best


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--restarts", type=int, default=30)
    parser.add_argument("--steps", type=int, default=100_000)
    args = parser.parse_args()
    print(search(gram_table(), args.restarts, args.steps, 18810701))


if __name__ == "__main__":
    main()
