#!/usr/bin/env python3
"""French-quadgram discovery aid for the seven source-unsolved 2F ads."""

from __future__ import annotations

import argparse
import math
import random
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np


PLAIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CIPHER_ALPHABET = "0123456789bghijkmnosvyz"
PLAIN_SIZE = len(PLAIN_ALPHABET)
GRAM_SPACE = PLAIN_SIZE**4

MESSAGES = {
    "1886-03-07": "114032b3mv29v12bz2m906087mvmb30m6487",
    "1886-05-08": "761m90kmbmg1mv0413mk4b62bg403m7m7",
    "1886-05-15": "1m3m7gomykmbmy08km08vgob1437yj68y095",
    "1887-01-25": (
        "z2m90v29h29071m1m8048k297k2807m9529b2b"
        "798k4bvg277865m0mz95mvyvomvmb30729kmb"
    ),
    "1888-04-20": "310874b5mvg290iyv4b31452963mogonm",
    "1889-01-09": "v8160m145187g404zz83mbvmb30m6487m07",
    "1889-06-06": "ks79gkmb4k140383m780z2b7380mz81g20v",
}


def ascii_letters(text: str) -> str:
    folded = unicodedata.normalize("NFKD", text).casefold()
    return "".join(
        character
        for character in folded
        if character.isascii() and character.isalpha()
    )


def plain_array(text: str) -> np.ndarray:
    return np.fromiter(
        (ord(character) - ord("a") for character in ascii_letters(text)),
        dtype=np.int64,
    )


def cipher_array(text: str) -> np.ndarray:
    return np.fromiter(
        (CIPHER_ALPHABET.index(character) for character in text.casefold()),
        dtype=np.int64,
    )


def gram_indices(letters: np.ndarray) -> np.ndarray:
    return (
        (
            (letters[:-3] * PLAIN_SIZE + letters[1:-2]) * PLAIN_SIZE
            + letters[2:-1]
        )
        * PLAIN_SIZE
        + letters[3:]
    )


def train_quadgrams(corpus: Path) -> tuple[np.ndarray, Counter[str]]:
    letters = plain_array(corpus.read_text(encoding="utf-8", errors="ignore"))
    counts = np.bincount(gram_indices(letters), minlength=GRAM_SPACE)
    return np.log(counts.astype(np.float64) + 0.01), Counter(
        PLAIN_ALPHABET[index] for index in letters
    )


def frequency_seed(
    ciphertext: np.ndarray,
    plain_frequencies: Counter[str],
) -> np.ndarray:
    cipher_counts = np.bincount(ciphertext, minlength=len(CIPHER_ALPHABET))
    cipher_order = list(np.argsort(-cipher_counts))
    plain_order = [
        ord(character) - ord("a")
        for character, _ in plain_frequencies.most_common()
    ]
    key = np.full(len(CIPHER_ALPHABET), -1, dtype=np.int64)
    for cipher_symbol, plain_letter in zip(cipher_order, plain_order):
        key[cipher_symbol] = plain_letter
    return key


def score(ciphertext: np.ndarray, key: np.ndarray, grams: np.ndarray) -> float:
    return float(grams[gram_indices(key[ciphertext])].sum())


def anneal(
    ciphertext: np.ndarray,
    grams: np.ndarray,
    seed_key: np.ndarray,
    *,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[np.ndarray, float]:
    rng = random.Random(seed)
    best_key = seed_key.copy()
    best_score = score(ciphertext, best_key, grams)
    for restart in range(restarts):
        key = (
            seed_key.copy()
            if restart == 0
            else np.array(
                rng.sample(range(PLAIN_SIZE), len(CIPHER_ALPHABET)),
                dtype=np.int64,
            )
        )
        current = score(ciphertext, key, grams)
        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 18.0 * (0.08 / 18.0) ** fraction
            first, second = rng.sample(range(len(CIPHER_ALPHABET)), 2)
            key[first], key[second] = key[second], key[first]
            candidate = score(ciphertext, key, grams)
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current = candidate
                if current > best_score:
                    best_key = key.copy()
                    best_score = current
            else:
                key[first], key[second] = key[second], key[first]
        print(
            f"restart {restart + 1:02d}/{restarts}: "
            f"local {current:.1f}, best {best_score:.1f}",
            flush=True,
        )
    return best_key, best_score


def decrypt(text: str, key: np.ndarray) -> str:
    return "".join(
        PLAIN_ALPHABET[key[CIPHER_ALPHABET.index(character)]]
        for character in text.casefold()
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--corpus",
        type=Path,
        default=Path(
            "research/sources/corpora/monte-cristo-t1/pg17989.txt"
        ),
    )
    parser.add_argument("--restarts", type=int, default=80)
    parser.add_argument("--steps", type=int, default=80_000)
    parser.add_argument("--seed", type=int, default=18860307)
    args = parser.parse_args()
    joined = cipher_array("".join(MESSAGES.values()))
    grams, frequencies = train_quadgrams(args.corpus)
    key, best = anneal(
        joined,
        grams,
        frequency_seed(joined, frequencies),
        restarts=args.restarts,
        steps=args.steps,
        seed=args.seed,
    )
    print(f"\nbest score: {best:.1f}")
    print(f"cipher: {CIPHER_ALPHABET}")
    print("plain:  " + "".join(PLAIN_ALPHABET[index] for index in key))
    for date, message in MESSAGES.items():
        print(f"\n{date}\n{decrypt(message, key)}")


if __name__ == "__main__":
    main()
