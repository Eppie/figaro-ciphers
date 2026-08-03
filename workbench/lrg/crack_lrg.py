#!/usr/bin/env python3
"""French-quadgram discovery aid for the seven source-unsolved LRG ads."""

from __future__ import annotations

import argparse
import math
import random
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np


PLAIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CIPHER_ALPHABET = "0123456789bcdfghjmpsv"
PLAIN_SIZE = len(PLAIN_ALPHABET)
GRAM_SPACE = PLAIN_SIZE**4

MESSAGES = {
    "1879-08-16": (
        "041c80p723g687g636314v6c082j60655926b"
        "649c89pv423p431763b265160b743364v6c40897"
    ),
    "1879-08-29": (
        "p47317651647c1ch85p765d76b4253m67ch"
        "49ds87d76m6d6c25142m616mb74336165d76m651"
    ),
    "1879-09-02": "7h9m6p473996061178236c72347c4ch85p8316",
    "1879-09-15": (
        "m67c2b85560611763b4253f851m40763164c4"
        "936g687g63m655926142m616mb74336m2005f823"
    ),
    "1879-09-25": (
        "176325992616p4376c9061176d6p92306h9211"
        "76mb06193823m404d6v423b2656c72347c4ch85"
    ),
    "1879-10-05": "76c90611763v42b2656c72p4723m200b42367",
    "1880-07-05": "v4ch67ch67061176p831676314516",
}


def ascii_letters(text: str) -> str:
    folded = unicodedata.normalize("NFKD", text).casefold()
    return "".join(character for character in folded if character.isascii() and character.isalpha())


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
        for character in text.casefold()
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
    parser.add_argument("--restarts", type=int, default=40)
    parser.add_argument("--steps", type=int, default=50_000)
    parser.add_argument("--seed", type=int, default=18790816)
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
