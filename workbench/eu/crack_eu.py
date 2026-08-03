#!/usr/bin/env python3
"""French-quadgram discovery aid for the four source-unsolved EU ads."""

from __future__ import annotations

import argparse
import math
import random
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np


PLAIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CIPHER_ALPHABET = "39adefghijklnqstuvxyz"
PLAIN_SIZE = len(PLAIN_ALPHABET)
GRAM_SPACE = PLAIN_SIZE**4

MESSAGES = {
    # Standalone clear initials T., J.H., and P. are excluded. Sentence-case
    # Z/J at the start of encrypted runs is retained as lowercase cipher.
    "1889-09-19": "zgnfulvyzqgjhfufy3zjulguugfzddg",
    "1889-10-15": "93ju3jnulxhzyq3zdnulxhkhvqljhev",
    "1889-10-31": (
        "vugujqltz3q3jjuhvjxkehzexjhuelquafkehd"
        "kyuqzdueszehjnnufjzhgvu3yzqg"
    ),
    "1889-11-01": "huxnz3fhkqnzexulieufxkehzs",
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
    # Keep a full 26-letter permutation. The unused tail lets annealing swap
    # a previously omitted plaintext letter into an observed cipher cell.
    key = np.full(PLAIN_SIZE, -1, dtype=np.int64)
    for cipher_symbol, plain_letter in zip(cipher_order, plain_order):
        key[cipher_symbol] = plain_letter
    used = set(int(value) for value in key[: len(CIPHER_ALPHABET)])
    remaining = [value for value in range(PLAIN_SIZE) if value not in used]
    key[len(CIPHER_ALPHABET) :] = remaining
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
                rng.sample(range(PLAIN_SIZE), PLAIN_SIZE),
                dtype=np.int64,
            )
        )
        current = score(ciphertext, key, grams)
        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 24.0 * (0.12 / 24.0) ** fraction
            first, second = rng.sample(range(PLAIN_SIZE), 2)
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


def anneal_homophonic(
    ciphertext: np.ndarray,
    grams: np.ndarray,
    seed_key: np.ndarray,
    *,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[np.ndarray, float]:
    """Search without requiring different cipher cells to decode differently."""
    rng = random.Random(seed)
    best_key = seed_key.copy()
    best_score = score(ciphertext, best_key, grams)
    for restart in range(restarts):
        key = (
            seed_key.copy()
            if restart == 0
            else np.array(
                [rng.randrange(PLAIN_SIZE) for _ in CIPHER_ALPHABET],
                dtype=np.int64,
            )
        )
        current = score(ciphertext, key, grams)
        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 24.0 * (0.12 / 24.0) ** fraction
            cell = rng.randrange(len(CIPHER_ALPHABET))
            old_letter = int(key[cell])
            new_letter = rng.randrange(PLAIN_SIZE)
            if new_letter == old_letter:
                continue
            key[cell] = new_letter
            candidate = score(ciphertext, key, grams)
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current = candidate
                if current > best_score:
                    best_key = key.copy()
                    best_score = current
            else:
                key[cell] = old_letter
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
    parser.add_argument("--restarts", type=int, default=50)
    parser.add_argument("--steps", type=int, default=60_000)
    parser.add_argument("--seed", type=int, default=18890919)
    parser.add_argument("--allow-homophones", action="store_true")
    args = parser.parse_args()
    joined = cipher_array("".join(MESSAGES.values()))
    grams, frequencies = train_quadgrams(args.corpus)
    search = anneal_homophonic if args.allow_homophones else anneal
    key, best = search(
        joined,
        grams,
        frequency_seed(joined, frequencies),
        restarts=args.restarts,
        steps=args.steps,
        seed=args.seed,
    )
    print(f"\nbest score: {best:.1f}")
    print(f"cipher: {CIPHER_ALPHABET}")
    print(
        "plain:  "
        + "".join(
            PLAIN_ALPHABET[index] for index in key[: len(CIPHER_ALPHABET)]
        )
    )
    for date, message in MESSAGES.items():
        print(f"\n{date}\n{decrypt(message, key)}")


if __name__ == "__main__":
    main()
