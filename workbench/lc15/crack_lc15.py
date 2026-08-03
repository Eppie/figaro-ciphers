#!/usr/bin/env python3
"""Explore the source-unsolved LC15 series as monoalphabetic substitution.

The input is the diplomatic transcription corpus.  This is a discovery aid,
not an authoritative solution: any recovered key must be verified against the
clipping images and every observed glyph before the family can count.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np


PLAIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
CIPHER_ALPHABET = "0123456789abdghimnopqrstuy"
PLAIN_SIZE = len(PLAIN_ALPHABET)
GRAM_SPACE = PLAIN_SIZE**4
PHASE1_LAST_RECORD = "18810424-LC15"

# Fixed by repeated continuous cribs in the 1879–April 1881 phase.  The
# duplicate values are evidence that this is homophonic, not bijective.
KNOWN_PLAIN_BY_CIPHER = {
    "0": "s",
    "2": "l",
    "3": "a",
    "5": "v",
    "6": "r",
    "7": "i",
    "8": "p",
    "9": "t",
    "a": "c",
    "d": "u",
    "g": "n",
    "h": "c",
    "m": "e",
    "o": "m",
    "p": "d",
    "q": "s",
    "s": "b",
    "t": "o",
    "u": "j",
    "y": "m",
}


def plain_letters(text: str) -> str:
    folded = unicodedata.normalize("NFKD", text).casefold()
    return "".join(
        character
        for character in folded
        if character in PLAIN_ALPHABET
    )


def plain_array(text: str) -> np.ndarray:
    return np.fromiter(
        (ord(character) - ord("a") for character in plain_letters(text)),
        dtype=np.int64,
    )


def cipher_array(text: str) -> np.ndarray:
    folded = text.casefold()
    unexpected = set(folded) - set(CIPHER_ALPHABET) - set(" .\t¶")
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
    messages: list[tuple[str, str, np.ndarray]] = []
    for path in sorted(directory.glob("*.tsv")):
        with path.open(encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t"):
                if row["identifier"] == "LC15":
                    if row["record_id"] > PHASE1_LAST_RECORD:
                        continue
                    messages.append(
                        (
                            row["record_id"],
                            row["ciphertext"],
                            cipher_array(row["ciphertext"]),
                        )
                    )
    assert messages, "no LC15 corpus transcriptions found"
    return sorted(messages)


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
    ciphertexts: list[np.ndarray],
    frequencies: Counter[str],
) -> np.ndarray:
    joined = np.concatenate(ciphertexts)
    cipher_counts = np.bincount(joined, minlength=len(CIPHER_ALPHABET))
    cipher_order = list(np.argsort(-cipher_counts))
    plain_order = [
        ord(character) - ord("a")
        for character, _ in frequencies.most_common()
    ]
    plain_order.extend(
        index for index in range(PLAIN_SIZE) if index not in plain_order
    )
    assert len(CIPHER_ALPHABET) == PLAIN_SIZE
    key = np.empty(PLAIN_SIZE, dtype=np.int64)
    for cipher_index, plain_index in zip(cipher_order, plain_order):
        key[cipher_index] = plain_index
    return key


def score(
    ciphertexts: list[np.ndarray],
    key: np.ndarray,
    grams: np.ndarray,
) -> float:
    return float(
        sum(grams[gram_indices(key[text])].sum() for text in ciphertexts)
    )


def anneal(
    ciphertexts: list[np.ndarray],
    grams: np.ndarray,
    seed_key: np.ndarray,
    *,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[np.ndarray, float]:
    rng = random.Random(seed)
    best_key = seed_key.copy()
    best_score = score(ciphertexts, best_key, grams)

    for restart in range(restarts):
        key = (
            seed_key.copy()
            if restart == 0
            else np.array(rng.sample(range(PLAIN_SIZE), PLAIN_SIZE))
        )
        current = score(ciphertexts, key, grams)

        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 24.0 * (0.12 / 24.0) ** fraction
            first, second = rng.sample(range(PLAIN_SIZE), 2)
            key[first], key[second] = key[second], key[first]
            candidate = score(ciphertexts, key, grams)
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
    ciphertexts: list[np.ndarray],
    grams: np.ndarray,
    seed_key: np.ndarray,
    *,
    restarts: int,
    steps: int,
    seed: int,
    min_unique: int,
    locked: set[int],
) -> tuple[np.ndarray, float]:
    """Relax the key while preventing language-score collapse to a few letters."""
    rng = random.Random(seed)
    best_key = seed_key.copy()
    best_score = score(ciphertexts, best_key, grams)

    for restart in range(restarts):
        key = seed_key.copy()
        for _ in range(restart % 13):
            candidate = key.copy()
            mutable_index = rng.choice(
                [
                    index
                    for index in range(len(CIPHER_ALPHABET))
                    if index not in locked
                ]
            )
            candidate[mutable_index] = rng.randrange(PLAIN_SIZE)
            if len(set(candidate)) >= min_unique:
                key = candidate
        current = score(ciphertexts, key, grams)

        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 20.0 * (0.08 / 20.0) ** fraction
            cipher_index = rng.choice(
                [
                    index
                    for index in range(len(CIPHER_ALPHABET))
                    if index not in locked
                ]
            )
            old_plain = int(key[cipher_index])
            new_plain = rng.randrange(PLAIN_SIZE)
            if new_plain == old_plain:
                continue
            key[cipher_index] = new_plain
            if len(set(key)) < min_unique:
                key[cipher_index] = old_plain
                continue
            candidate = score(ciphertexts, key, grams)
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current = candidate
                if current > best_score:
                    best_key = key.copy()
                    best_score = current
            else:
                key[cipher_index] = old_plain

        print(
            f"homophonic {restart + 1:02d}/{restarts}: "
            f"local {current:.1f}, best {best_score:.1f}",
            flush=True,
        )

    return best_key, best_score


def decrypt(text: str, key: np.ndarray) -> str:
    output = []
    for character in text:
        folded = character.casefold()
        if folded in CIPHER_ALPHABET:
            output.append(
                PLAIN_ALPHABET[key[CIPHER_ALPHABET.index(folded)]]
            )
        else:
            output.append(character)
    return "".join(output)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--transcriptions",
        type=Path,
        default=Path("corpus/transcriptions"),
    )
    parser.add_argument(
        "--corpus",
        type=Path,
        default=Path(
            "research/sources/dictionary-candidates/"
            "larousse/larousse1883.txt"
        ),
    )
    parser.add_argument("--restarts", type=int, default=40)
    parser.add_argument("--steps", type=int, default=60_000)
    parser.add_argument("--homophonic-restarts", type=int, default=40)
    parser.add_argument("--homophonic-steps", type=int, default=60_000)
    parser.add_argument(
        "--min-unique",
        type=int,
        default=22,
        help="minimum distinct plaintext letters in the relaxed key",
    )
    parser.add_argument("--seed", type=int, default=18790809)
    args = parser.parse_args()

    messages = load_messages(args.transcriptions)
    ciphertexts = [message[2] for message in messages]
    observed = "".join(
        sorted(
            {
                character.casefold()
                for _, text, _ in messages
                for character in text
                if character.casefold() in CIPHER_ALPHABET
            }
        )
    )
    assert observed == CIPHER_ALPHABET

    grams, frequencies = train_quadgrams(args.corpus)
    bijective_key, bijective_best = anneal(
        ciphertexts,
        grams,
        frequency_seed(ciphertexts, frequencies),
        restarts=args.restarts,
        steps=args.steps,
        seed=args.seed,
    )
    locked = {CIPHER_ALPHABET.index(symbol) for symbol in KNOWN_PLAIN_BY_CIPHER}
    constrained_seed = bijective_key.copy()
    for cipher_symbol, plain_letter in KNOWN_PLAIN_BY_CIPHER.items():
        constrained_seed[CIPHER_ALPHABET.index(cipher_symbol)] = (
            PLAIN_ALPHABET.index(plain_letter)
        )
    assert len(set(constrained_seed)) >= args.min_unique
    key, best = anneal_homophonic(
        ciphertexts,
        grams,
        constrained_seed,
        restarts=args.homophonic_restarts,
        steps=args.homophonic_steps,
        seed=args.seed + 1,
        min_unique=args.min_unique,
        locked=locked,
    )

    print(f"\n{len(messages)} messages; {sum(map(len, ciphertexts))} symbols")
    print(f"best bijective score: {bijective_best:.1f}")
    print(f"best homophonic score: {best:.1f}")
    print(f"distinct plaintext letters: {len(set(key))}")
    print(f"cipher: {CIPHER_ALPHABET}")
    print(
        "plain:  "
        + "".join(PLAIN_ALPHABET[index] for index in key[: len(CIPHER_ALPHABET)])
    )
    for record_id, text, _ in messages:
        print(f"\n{record_id}\n{decrypt(text, key)}")


if __name__ == "__main__":
    main()
