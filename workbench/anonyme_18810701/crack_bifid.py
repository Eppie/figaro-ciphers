#!/usr/bin/env python3
"""Test ANONYME against keyed 5x5 Bifid ciphers.

This is a search tool, not a claimed solution. It tests both continuous-period
and word-reset Bifid conventions on the traditional French alphabet without w.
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
    "el bjd sjglh rkln kij br hlbieala itpreti elnhd bsj "
    "pteatevi grjxijh rtdlj"
)


def fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).casefold()
    return "".join(character for character in text if not unicodedata.combining(character))


def gram_table() -> np.ndarray:
    corpus = ROOT / "research/sources/corpora/monte-cristo-t1/pg17989.txt"
    data = np.fromiter(
        (ord(character) - 97 for character in fold(corpus.read_text(errors="ignore"))
         if "a" <= character <= "z" and character != "w"),
        dtype=np.int64,
    )
    indices = (((data[:-3] * 26 + data[1:-2]) * 26 + data[2:-1]) * 26 + data[3:])
    counts = np.bincount(indices, minlength=26**4)
    return np.log(counts.astype(float) + 0.02)


def blocks(period: int, reset_words: bool) -> list[str]:
    if reset_words:
        return CIPHERTEXT.split()
    joined = CIPHERTEXT.replace(" ", "")
    return [joined[start:start + period] for start in range(0, len(joined), period)]


def decipher_block(cipher: str, square: list[str]) -> str:
    position = {letter: index for index, letter in enumerate(square)}
    coordinates: list[int] = []
    for letter in cipher:
        index = position[letter]
        coordinates.extend(divmod(index, 5))
    length = len(cipher)
    rows = coordinates[:length]
    columns = coordinates[length:]
    return "".join(square[5 * row + column] for row, column in zip(rows, columns))


def decipher(period: int, reset_words: bool, square: list[str]) -> str:
    return " ".join(decipher_block(block, square) for block in blocks(period, reset_words))


def score(text: str, table: np.ndarray) -> float:
    data = np.fromiter(
        (ord(character) - 97 for character in text if "a" <= character <= "z"),
        dtype=np.int64,
    )
    indices = (((data[:-3] * 26 + data[1:-2]) * 26 + data[2:-1]) * 26 + data[3:])
    return float(table[indices].sum())


def search(
    period: int,
    reset_words: bool,
    table: np.ndarray,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[float, str, str]:
    rng = random.Random(seed)
    best = (-math.inf, "", "")
    for _ in range(restarts):
        square = list(ALPHABET)
        rng.shuffle(square)
        plaintext = decipher(period, reset_words, square)
        current = score(plaintext, table)
        for step in range(steps):
            temperature = 18.0 * (0.08 / 18.0) ** (step / max(steps - 1, 1))
            first, second = rng.sample(range(25), 2)
            square[first], square[second] = square[second], square[first]
            candidate_text = decipher(period, reset_words, square)
            candidate = score(candidate_text, table)
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current, plaintext = candidate, candidate_text
                if current > best[0]:
                    best = current, plaintext, "".join(square)
            else:
                square[first], square[second] = square[second], square[first]
    return best


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--restarts", type=int, default=12)
    parser.add_argument("--steps", type=int, default=40_000)
    parser.add_argument("--max-period", type=int, default=24)
    args = parser.parse_args()
    table = gram_table()
    results = []
    for period in range(2, args.max_period + 1):
        result = search(
            period,
            False,
            table,
            args.restarts,
            args.steps,
            18810701 + period,
        )
        results.append((result[0], f"continuous period {period}", result[1], result[2]))
        print(results[-1], flush=True)
    word_result = search(
        1,
        True,
        table,
        args.restarts,
        args.steps,
        18810701,
    )
    results.append((word_result[0], "reset at each word", word_result[1], word_result[2]))
    print(results[-1], flush=True)
    print("\nTOP")
    for result in sorted(results, reverse=True)[:10]:
        print(result)


if __name__ == "__main__":
    main()
