#!/usr/bin/env python3
"""Test ANONYME against keyed 3x3x3 Trifid ciphers.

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
ALPHABET = "abcdefghijklmnopqrstuvwxyz#"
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


def decipher_block(cipher: str, cube: list[str]) -> str:
    position = {letter: index for index, letter in enumerate(cube)}
    coordinates: list[int] = []
    for letter in cipher:
        index = position[letter]
        first, remainder = divmod(index, 9)
        second, third = divmod(remainder, 3)
        coordinates.extend((first, second, third))
    length = len(cipher)
    firsts = coordinates[:length]
    seconds = coordinates[length:2 * length]
    thirds = coordinates[2 * length:]
    return "".join(
        cube[9 * first + 3 * second + third]
        for first, second, third in zip(firsts, seconds, thirds)
    )


def decipher(period: int, cube: list[str]) -> str:
    return "".join(
        decipher_block(CIPHERTEXT[start:start + period], cube)
        for start in range(0, len(CIPHERTEXT), period)
    )


def score(text: str, table: np.ndarray) -> float:
    if "#" in text:
        penalty = 18.0 * text.count("#")
        text = text.replace("#", "")
    else:
        penalty = 0.0
    if len(text) < 4:
        return -math.inf
    data = np.fromiter((ord(c) - 97 for c in text), dtype=np.int64)
    indices = (((data[:-3] * 26 + data[1:-2]) * 26 + data[2:-1]) * 26 + data[3:])
    return float(table[indices].sum()) - penalty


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
        cube = list(ALPHABET)
        rng.shuffle(cube)
        plaintext = decipher(period, cube)
        current = score(plaintext, table)
        for step in range(steps):
            temperature = 18.0 * (0.08 / 18.0) ** (step / max(steps - 1, 1))
            first, second = rng.sample(range(27), 2)
            cube[first], cube[second] = cube[second], cube[first]
            candidate_text = decipher(period, cube)
            candidate = score(candidate_text, table)
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current, plaintext = candidate, candidate_text
                if current > best[0]:
                    best = current, plaintext, "".join(cube)
            else:
                cube[first], cube[second] = cube[second], cube[first]
    return best


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--periods", default="5,7,10,15,20,31,62")
    parser.add_argument("--restarts", type=int, default=10)
    parser.add_argument("--steps", type=int, default=30_000)
    args = parser.parse_args()
    table = gram_table()
    results = []
    for period in (int(value) for value in args.periods.split(",")):
        result = search(period, table, args.restarts, args.steps, 18810701 + period)
        row = result[0], period, result[1], result[2]
        results.append(row)
        print(row, flush=True)
    print("\nTOP")
    for row in sorted(results, reverse=True):
        print(row)


if __name__ == "__main__":
    main()
