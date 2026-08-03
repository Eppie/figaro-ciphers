#!/usr/bin/env python3
"""Discovery aid for the eleven source-unsolved R19 advertisements.

The source images contain one uninterrupted symbol stream per ad.  This script
tests the ordinary monoalphabetic-substitution hypothesis against French
quadgrams.  The diplomatic transcription and final deterministic verifier are
kept separately once the image readings and key have been settled.
"""

from __future__ import annotations

import argparse
import math
import random
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np


PLAIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CIPHER_ALPHABET = "0123456789abcdefhimnprvy"
PLAIN_SIZE = len(PLAIN_ALPHABET)
GRAM_SPACE = PLAIN_SIZE**4

MESSAGES = {
    "1879-06-01": "n83583b93b6ei3pv5npi7i3b6n278nr367",
    "1879-06-15": "e5i635mdnphbn58r3b87cnee352p7835cd3585r3a",
    "1879-07-01": "i37b6en52p67ybec6brp7i7er3b89ndn883b985r3",
    "1879-07-17": "67ibd76c5e5a7pi7nbee5i6b7ahbn883b9n8e7ba7",
    "1879-07-22": "97e3bva7dn68067c67prdnf57978n5deabh83b8",
    "1879-08-01": "i3b6n285r3an8c76i7b67mbp93b687i3bfr4n5e",
    "1879-08-15": "n8dc7pe77cn683b883b9p763b6f5fe5p7ec768nr36",
    "1879-08-26": "d76i5hb7ad52p3pcn683b1787nf7id359f5r3ai3pv",
    "1879-08-31": "87a5677e8de7ba43p7b6n4e7pid78b75p26n87n3b876",
    "1879-09-08": "7pr7i36r78657p9f5ere3bf7p78r7ec768f3br68nr36",
    "1879-09-17": "87i656r5i5nfnpr7cn6e58f7bmr5e93b69d7b6r8n5d",
}


def ascii_letters(text: str) -> str:
    folded = unicodedata.normalize("NFKD", text.casefold())
    return "".join(character for character in folded if character in PLAIN_ALPHABET)


def plain_array(text: str) -> np.ndarray:
    return np.fromiter(
        (ord(character) - ord("a") for character in ascii_letters(text)),
        dtype=np.int64,
    )


def cipher_array(text: str) -> np.ndarray:
    return np.fromiter(
        (CIPHER_ALPHABET.index(character) for character in text),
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
    return np.log(counts.astype(np.float64) + 0.05), Counter(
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
    plaintext = key[ciphertext]
    return float(grams[gram_indices(plaintext)].sum())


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
        if restart == 0:
            key = seed_key.copy()
        else:
            values = rng.sample(range(PLAIN_SIZE), len(CIPHER_ALPHABET))
            key = np.array(values, dtype=np.int64)
        current = score(ciphertext, key, grams)

        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 24.0 * (0.12 / 24.0) ** fraction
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
        for character in text
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--corpus",
        type=Path,
        default=Path(
            "research/sources/dictionary-candidates/"
            "larousse/larousse1883.txt"
        ),
    )
    parser.add_argument("--restarts", type=int, default=32)
    parser.add_argument("--steps", type=int, default=40_000)
    parser.add_argument("--seed", type=int, default=191879)
    args = parser.parse_args()

    joined = cipher_array("".join(MESSAGES.values()))
    grams, frequencies = train_quadgrams(args.corpus)
    seed_key = frequency_seed(joined, frequencies)
    key, best = anneal(
        joined,
        grams,
        seed_key,
        restarts=args.restarts,
        steps=args.steps,
        seed=args.seed,
    )
    print(f"\nbest score: {best:.1f}")
    print(f"cipher: {CIPHER_ALPHABET}")
    print(
        "plain:  "
        + "".join(PLAIN_ALPHABET[index] for index in key)
    )
    for date, message in MESSAGES.items():
        print(f"\n{date}\n{decrypt(message, key)}")


if __name__ == "__main__":
    main()
