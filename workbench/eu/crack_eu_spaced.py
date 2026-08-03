#!/usr/bin/env python3
"""Word-boundary-aware substitution search for the EU advertisements."""

from __future__ import annotations

import argparse
import math
import random
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np


PLAIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"
TEXT_ALPHABET = PLAIN_ALPHABET + " "
CIPHER_ALPHABET = "39adefghijklnqstuvxyz"
BASE = len(TEXT_ALPHABET)
GRAM_SPACE = BASE**4

MESSAGES = {
    # Standalone clear initials T., J.H., and P. are deliberately omitted.
    "1889-09-19": "zg n fulv yzqg jh f uf y 3z julgu ugf zd dg",
    "1889-10-15": "93j u3jn ulxh zyq3 zd n ulxh khvql jhev",
    "1889-10-31": (
        "vuguj qltz3 q3j juhv j xkeh zex jhue lqua fkeh d "
        "kyuq zdues zeh jn nuf jzhg vu3 yzq g"
    ),
    "1889-11-01": "huxnz3 fhkq n zex ulieuf xkehzs",
}


def normalize(text: str) -> str:
    folded = unicodedata.normalize("NFKD", text).casefold()
    output: list[str] = []
    pending_space = False
    for character in folded:
        if character.isascii() and character.isalpha():
            if pending_space and output:
                output.append(" ")
            output.append(character)
            pending_space = False
        else:
            pending_space = bool(output)
    return "".join(output).strip()


def train(corpus: Path) -> tuple[np.ndarray, Counter[str]]:
    text = normalize(corpus.read_text(encoding="utf-8", errors="ignore"))
    letters = np.fromiter(
        (TEXT_ALPHABET.index(character) for character in text),
        dtype=np.int64,
    )
    indices = gram_indices(letters)
    counts = np.bincount(indices, minlength=GRAM_SPACE)
    return np.log(counts.astype(np.float64) + 0.01), Counter(
        character for character in text if character != " "
    )


def cipher_array(text: str) -> np.ndarray:
    return np.fromiter(
        (
            BASE - 1
            if character == " "
            else CIPHER_ALPHABET.index(character)
            for character in text
        ),
        dtype=np.int64,
    )


def gram_indices(letters: np.ndarray) -> np.ndarray:
    return (
        (
            (letters[:-3] * BASE + letters[1:-2]) * BASE
            + letters[2:-1]
        )
        * BASE
        + letters[3:]
    )


def frequency_seed(
    ciphertexts: list[np.ndarray],
    frequencies: Counter[str],
) -> np.ndarray:
    joined = np.concatenate(
        [text[text != BASE - 1] for text in ciphertexts]
    )
    counts = np.bincount(joined, minlength=len(CIPHER_ALPHABET))
    cipher_order = list(np.argsort(-counts))
    plain_order = [
        ord(character) - ord("a")
        for character, _ in frequencies.most_common()
    ]
    key = np.full(len(CIPHER_ALPHABET), -1, dtype=np.int64)
    for cipher_symbol, plain_letter in zip(cipher_order, plain_order):
        key[cipher_symbol] = plain_letter
    return key


def decrypt_array(ciphertext: np.ndarray, key: np.ndarray) -> np.ndarray:
    result = ciphertext.copy()
    mask = result != BASE - 1
    result[mask] = key[result[mask]]
    return result


def score(
    ciphertexts: list[np.ndarray],
    key: np.ndarray,
    grams: np.ndarray,
) -> float:
    return float(
        sum(
            grams[gram_indices(decrypt_array(ciphertext, key))].sum()
            for ciphertext in ciphertexts
        )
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
            else np.array(
                rng.sample(range(26), len(CIPHER_ALPHABET)),
                dtype=np.int64,
            )
        )
        current = score(ciphertexts, key, grams)
        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 18.0 * (0.08 / 18.0) ** fraction
            first, second = rng.sample(range(len(CIPHER_ALPHABET)), 2)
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


def decipher(text: str, key: np.ndarray) -> str:
    return "".join(
        " "
        if character == " "
        else PLAIN_ALPHABET[key[CIPHER_ALPHABET.index(character)]]
        for character in text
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
    parser.add_argument("--seed", type=int, default=18890919)
    args = parser.parse_args()
    ciphertexts = [cipher_array(text) for text in MESSAGES.values()]
    grams, frequencies = train(args.corpus)
    key, best = anneal(
        ciphertexts,
        grams,
        frequency_seed(ciphertexts, frequencies),
        restarts=args.restarts,
        steps=args.steps,
        seed=args.seed,
    )
    print(f"\nbest score: {best:.1f}")
    print(f"cipher: {CIPHER_ALPHABET}")
    print("plain:  " + "".join(PLAIN_ALPHABET[index] for index in key))
    for date, message in MESSAGES.items():
        print(f"\n{date}\n{decipher(message, key)}")


if __name__ == "__main__":
    main()
