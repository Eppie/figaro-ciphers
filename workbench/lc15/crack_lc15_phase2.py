#!/usr/bin/env python3
"""Explore LC15's revised August 1881–July 1882 homophonic table."""

from __future__ import annotations

import argparse
import csv
import math
import random
from collections import Counter
from pathlib import Path

import numpy as np

from crack_lc15 import (
    GRAM_SPACE,
    PLAIN_ALPHABET,
    PLAIN_SIZE,
    gram_indices,
    plain_array,
)


CIPHER_ALPHABET = "23456789abcdeghiklmnopqrstuvwyz"
FIRST_RECORD = "18810816-LC15"
LOCKS = {
    # The exact repeated block trianv reads T'ADORE; the first message begins
    # one symbol later with rianv = ADORE.
    "t": "t",
    "r": "a",
    "i": "d",
    "a": "o",
    "n": "r",
    "v": "e",
    # Strong working cribs: unpnz = ORDRE and the following tnzg = TRÈS.
    "u": "o",
    "p": "d",
    "z": "e",
    "g": "s",
}


def cipher_array(text: str) -> np.ndarray:
    folded = text.casefold()
    unexpected = set(folded) - set(CIPHER_ALPHABET) - set(" .;?\t¶")
    assert not unexpected, f"unexpected transcription glyphs: {unexpected}"
    return np.fromiter(
        (
            CIPHER_ALPHABET.index(character)
            for character in folded
            if character in CIPHER_ALPHABET
        ),
        dtype=np.int64,
    )


def load_messages(directory: Path) -> list[tuple[str, str, np.ndarray]]:
    messages = []
    for path in sorted(directory.glob("*.tsv")):
        with path.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                if row["identifier"] != "LC15" or row["record_id"] < FIRST_RECORD:
                    continue
                messages.append(
                    (
                        row["record_id"],
                        row["ciphertext"],
                        cipher_array(row["ciphertext"]),
                    )
                )
    assert len(messages) == 6
    return sorted(messages)


def train_quadgrams(corpus: Path) -> tuple[np.ndarray, Counter[str]]:
    letters = plain_array(corpus.read_text(encoding="utf-8", errors="ignore"))
    counts = np.bincount(gram_indices(letters), minlength=GRAM_SPACE)
    return np.log(counts.astype(np.float64) + 0.05), Counter(
        PLAIN_ALPHABET[index] for index in letters
    )


def score(
    messages: list[np.ndarray],
    key: np.ndarray,
    grams: np.ndarray,
    expected_frequencies: np.ndarray,
    frequency_weight: float,
) -> float:
    quadgram_score = float(
        sum(grams[gram_indices(key[text])].sum() for text in messages)
    )
    plaintext = key[np.concatenate(messages)]
    observed = np.bincount(plaintext, minlength=PLAIN_SIZE).astype(np.float64)
    expected = expected_frequencies * len(plaintext)
    chi_square = float(((observed - expected) ** 2 / (expected + 1.0)).sum())
    return quadgram_score - frequency_weight * chi_square


def initial_key(
    messages: list[np.ndarray],
    frequencies: Counter[str],
    rng: random.Random,
) -> np.ndarray:
    joined = np.concatenate(messages)
    cipher_counts = np.bincount(joined, minlength=len(CIPHER_ALPHABET))
    cipher_order = list(np.argsort(-cipher_counts))
    plain_order = [
        ord(character) - ord("a")
        for character, _ in frequencies.most_common()
    ]
    plain_order.extend(index for index in range(PLAIN_SIZE) if index not in plain_order)
    key = np.empty(len(CIPHER_ALPHABET), dtype=np.int64)
    for position, cipher_index in enumerate(cipher_order):
        if position < PLAIN_SIZE:
            key[cipher_index] = plain_order[position]
        else:
            key[cipher_index] = rng.choice(plain_order[:8])
    for cipher_symbol, plain_letter in LOCKS.items():
        key[CIPHER_ALPHABET.index(cipher_symbol)] = PLAIN_ALPHABET.index(plain_letter)
    return key


def anneal(
    messages: list[np.ndarray],
    grams: np.ndarray,
    frequencies: Counter[str],
    *,
    restarts: int,
    steps: int,
    min_unique: int,
    seed: int,
    frequency_weight: float,
) -> tuple[np.ndarray, float]:
    rng = random.Random(seed)
    locked = {CIPHER_ALPHABET.index(symbol) for symbol in LOCKS}
    mutable = [index for index in range(len(CIPHER_ALPHABET)) if index not in locked]
    best_key: np.ndarray | None = None
    best_score = -math.inf
    expected_frequencies = np.array(
        [frequencies.get(character, 0) for character in PLAIN_ALPHABET],
        dtype=np.float64,
    )
    expected_frequencies /= expected_frequencies.sum()

    for restart in range(restarts):
        key = initial_key(messages, frequencies, rng)
        for _ in range(restart % 17):
            candidate = key.copy()
            candidate[rng.choice(mutable)] = rng.randrange(PLAIN_SIZE)
            if len(set(candidate)) >= min_unique:
                key = candidate
        current = score(
            messages, key, grams, expected_frequencies, frequency_weight
        )

        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 22.0 * (0.08 / 22.0) ** fraction
            cipher_index = rng.choice(mutable)
            old_plain = int(key[cipher_index])
            new_plain = rng.randrange(PLAIN_SIZE)
            if new_plain == old_plain:
                continue
            key[cipher_index] = new_plain
            if len(set(key)) < min_unique:
                key[cipher_index] = old_plain
                continue
            candidate = score(
                messages, key, grams, expected_frequencies, frequency_weight
            )
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current = candidate
                if current > best_score:
                    best_score = current
                    best_key = key.copy()
            else:
                key[cipher_index] = old_plain

        print(
            f"restart {restart + 1:02d}/{restarts}: "
            f"local {current:.1f}, best {best_score:.1f}",
            flush=True,
        )

    assert best_key is not None
    return best_key, best_score


def decrypt(text: str, key: np.ndarray) -> str:
    return "".join(
        PLAIN_ALPHABET[key[CIPHER_ALPHABET.index(character.casefold())]]
        if character.casefold() in CIPHER_ALPHABET
        else character
        for character in text
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--transcriptions", type=Path, default=Path("corpus/transcriptions")
    )
    parser.add_argument(
        "--corpus",
        type=Path,
        default=Path(
            "research/sources/dictionary-candidates/larousse/larousse1883.txt"
        ),
    )
    parser.add_argument("--restarts", type=int, default=80)
    parser.add_argument("--steps", type=int, default=100_000)
    parser.add_argument("--min-unique", type=int, default=20)
    parser.add_argument("--frequency-weight", type=float, default=3.0)
    parser.add_argument("--seed", type=int, default=18810816)
    args = parser.parse_args()

    messages = load_messages(args.transcriptions)
    arrays = [message[2] for message in messages]
    observed = "".join(
        sorted(
            character.casefold()
            for _, text, _ in messages
            for character in set(text)
            if character.casefold() in CIPHER_ALPHABET
        )
    )
    assert set(observed) == set(CIPHER_ALPHABET)
    grams, frequencies = train_quadgrams(args.corpus)
    key, best = anneal(
        arrays,
        grams,
        frequencies,
        restarts=args.restarts,
        steps=args.steps,
        min_unique=args.min_unique,
        seed=args.seed,
        frequency_weight=args.frequency_weight,
    )

    print(f"\nscore: {best:.1f}; distinct plaintext letters: {len(set(key))}")
    print(f"cipher: {CIPHER_ALPHABET}")
    print("plain:  " + "".join(PLAIN_ALPHABET[index] for index in key))
    for record_id, text, _ in messages:
        print(f"\n{record_id}\n{decrypt(text, key)}")


if __name__ == "__main__":
    main()
