#!/usr/bin/env python3
"""Explore the three Y7 advertisements that predate the mirror alphabet.

This is a discovery aid, not an authoritative transcription or solution.  The
texts below were checked directly against the clipping images.  The printed
``3`` is normalized to ``m`` because later Y7 advertisements use both glyphs
for the self-enciphering middle letter of their 25-letter alphabet.

The solver tests the hypothesis that the three texts share an ordinary
monoalphabetic substitution.  Its language model is trained on literal
abbreviations from other solved Figaro advertisements.  Text supplied inside
editorial square brackets is discarded so that, for example, ``malh[eureux]``
contributes the actually printed token ``malh``.
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import re
import unicodedata
from collections import Counter
from pathlib import Path


ALPHABET = "abcdefghijklmnopqrstuvwxyz"
ALPHABET_25 = "abcdefghijklmnopqrstuvxyz"

MESSAGES = {
    "1889-11-08": "egb-b. bpz. B. bbx. sad. f. j. elh. e. maf. f. loa.",
    "1889-11-11": (
        "fd. fdte. f. elh. B. F. ampt. elgq. mlx. Ugz. lmet. "
        "naybda. tybdg. bd. az. Bldftd. lbdpe. Hapg. ldo. fdte. "
        "lzzth. Z. aep. pzh. qx. Ytx. fpzo. mlt."
    ),
    "1889-11-15": (
        "lt. nd. f. nazf. F'amp. ggdt. Bxltze. ml. Up. f. lo."
    ),
}


def ascii_text(text: str) -> str:
    return (
        unicodedata.normalize("NFKD", text.casefold())
        .encode("ascii", "ignore")
        .decode("ascii")
    )


def normalize(text: str) -> str:
    """Keep letters and preserved word boundaries."""
    return " ".join(re.findall(r"[a-z]+", ascii_text(text)))


def literal_solution(note: str) -> str:
    """Remove editorial expansions and database annotations."""
    note = re.sub(r"\[[^]]*]", "", ascii_text(note))
    note = re.sub(r"\(dm\).*", "", note, flags=re.DOTALL)
    note = re.sub(r"^[a-z0-9 .'-]+?\s+-\s+", "", note)
    return normalize(note)


def load_training_texts(records: Path, identifier: str | None) -> list[str]:
    with records.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    texts = []
    for row in rows:
        if not row["solution_or_note"]:
            continue
        if identifier is not None and row["identifier"] != identifier:
            continue
        text = literal_solution(row["solution_or_note"])
        if text:
            texts.append(text)
    return texts


class LanguageModel:
    """Interpolated character n-grams plus literal-token frequencies."""

    def __init__(self, texts: list[str]) -> None:
        self.ngrams: dict[int, Counter[str]] = {
            size: Counter()
            for size in (2, 3, 4, 5)
        }
        self.totals: dict[int, int] = {}
        self.words: Counter[str] = Counter()
        for text in texts:
            padded = f" {text} "
            self.words.update(text.split())
            for size, counts in self.ngrams.items():
                counts.update(
                    padded[index : index + size]
                    for index in range(len(padded) - size + 1)
                )
        self.totals = {
            size: sum(counts.values())
            for size, counts in self.ngrams.items()
        }

    def score(self, text: str) -> float:
        padded = f" {text} "
        result = 0.0
        weights = {2: 0.10, 3: 0.25, 4: 0.45, 5: 0.65}
        for size, counts in self.ngrams.items():
            total = self.totals[size]
            floor = math.log(0.02 / total)
            for index in range(len(padded) - size + 1):
                count = counts.get(padded[index : index + size], 0)
                value = math.log(count / total) if count else floor
                result += weights[size] * value
        # Reward exact reuse of this highly idiosyncratic abbreviation lexicon,
        # but keep the weight low enough to allow previously unseen tokens.
        word_total = sum(self.words.values())
        for word in text.split():
            count = self.words.get(word, 0)
            if count:
                result += 1.3 * math.log((count + 0.2) / word_total)
            else:
                result += 1.3 * math.log(0.05 / word_total)
        return result


def decipher(text: str, key: list[str]) -> str:
    output = []
    for character in normalize(text):
        if character in ALPHABET:
            output.append(key[ord(character) - ord("a")])
        else:
            output.append(character)
    return "".join(output)


def joint_plaintext(key: list[str]) -> str:
    return " ".join(decipher(text, key) for text in MESSAGES.values())


def caesar_plaintext(shift: int) -> str:
    key = {
        cipher: ALPHABET_25[(index + shift) % len(ALPHABET_25)]
        for index, cipher in enumerate(ALPHABET_25)
    }
    return " ".join(
        "".join(key.get(character, character) for character in normalize(text))
        for text in MESSAGES.values()
    )


def rank_caesar_shifts(model: LanguageModel) -> list[tuple[float, int, str]]:
    ranked = [
        (model.score(caesar_plaintext(shift)), shift, caesar_plaintext(shift))
        for shift in range(len(ALPHABET_25))
    ]
    return sorted(ranked, reverse=True)


def anneal(
    model: LanguageModel,
    *,
    restarts: int,
    steps: int,
    seed: int,
) -> tuple[list[str], float]:
    rng = random.Random(seed)
    best_key = list(ALPHABET)
    best_score = -math.inf

    for restart in range(restarts):
        key = list(ALPHABET)
        rng.shuffle(key)
        current = model.score(joint_plaintext(key))
        local_best = current

        for step in range(steps):
            fraction = step / max(steps - 1, 1)
            temperature = 18.0 * (0.05 / 18.0) ** fraction
            first, second = rng.sample(range(26), 2)
            key[first], key[second] = key[second], key[first]
            candidate = model.score(joint_plaintext(key))
            delta = candidate - current
            if delta >= 0 or rng.random() < math.exp(delta / temperature):
                current = candidate
                local_best = max(local_best, current)
                if current > best_score:
                    best_score = current
                    best_key = key.copy()
            else:
                key[first], key[second] = key[second], key[first]

        print(
            f"restart {restart + 1:03d}/{restarts}: "
            f"local {local_best:.1f}, best {best_score:.1f}",
            flush=True,
        )

    return best_key, best_score


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--records",
        type=Path,
        default=Path("archive/records.csv"),
    )
    parser.add_argument(
        "--training-identifier",
        default="Y7",
        help="identifier whose solved literal readings train the model; "
        "use ALL for the whole archive",
    )
    parser.add_argument("--restarts", type=int, default=80)
    parser.add_argument("--steps", type=int, default=30_000)
    parser.add_argument("--seed", type=int, default=711)
    parser.add_argument(
        "--caesar-only",
        action="store_true",
        help="rank all 25-letter shifts without running substitution annealing",
    )
    args = parser.parse_args()

    identifier = (
        None
        if args.training_identifier.upper() == "ALL"
        else args.training_identifier
    )
    training = load_training_texts(args.records, identifier)
    model = LanguageModel(training)
    print("Best 25-letter Caesar candidates:")
    for score, shift, plaintext in rank_caesar_shifts(model)[:3]:
        print(f"shift {shift:02d}: {score:.1f}\n{plaintext}\n")

    if args.caesar_only:
        return

    key, score = anneal(
        model,
        restarts=args.restarts,
        steps=args.steps,
        seed=args.seed,
    )
    print(f"\nscore: {score:.1f}")
    print(f"cipher: {ALPHABET}")
    print(f"plain:  {''.join(key)}")
    for date, message in MESSAGES.items():
        print(f"\n{date}\n{decipher(message, key)}")


if __name__ == "__main__":
    main()
