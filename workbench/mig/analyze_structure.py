#!/usr/bin/env python3
"""Measure terminal and symmetry structure in verified MIG/BMA sequences.

The null model independently shuffles the verified digit multiset inside each
advertisement.  It therefore preserves every ad's length and symbol counts and
asks whether the observed final and palindromic layouts can be explained by
the extreme abundance of ``1`` alone.
"""

from __future__ import annotations

import math
import re
from collections import Counter

from analyze_verified import RUN, collapsed, early_sequences, later_sequences


def poisson_binomial_tail(probabilities: list[float], observed: int) -> float:
    """Return P(X >= observed) for independent unequal Bernoulli trials."""

    distribution = [1.0] + [0.0] * len(probabilities)
    for probability in probabilities:
        for successes in range(len(probabilities), -1, -1):
            distribution[successes] = distribution[successes] * (1.0 - probability) + (
                distribution[successes - 1] * probability if successes else 0.0
            )
    return sum(distribution[observed:])


def palindrome_probability(digits: str) -> float:
    """Probability a uniform random distinct multiset permutation is a palindrome."""

    counts = Counter(digits)
    if sum(count % 2 for count in counts.values()) > 1:
        return 0.0

    # Number of palindromic multiset arrangements divided by all arrangements,
    # evaluated in log-space so long runs do not overflow factorials.
    log_probability = math.lgamma(len(digits) // 2 + 1) - math.lgamma(len(digits) + 1)
    for count in counts.values():
        log_probability += math.lgamma(count + 1) - math.lgamma(count // 2 + 1)
    return math.exp(log_probability)


def main() -> None:
    rows = early_sequences() + later_sequences()
    verified = [
        (record_id, re.sub(r"\D", "", sequence), collapsed(sequence))
        for record_id, sequence in rows
    ]
    assert len(verified) == 141
    assert all(digits and contour for _record_id, digits, contour in verified)

    final_digits = Counter(digits[-1] for _record_id, digits, _contour in verified)
    terminal_one_predecessors: Counter[str] = Counter()
    terminal_one_lengths: Counter[int] = Counter()
    for _record_id, digits, _contour in verified:
        match = re.search(r"1+$", digits)
        if match is None:
            continue
        terminal_one_lengths[len(match.group())] += 1
        predecessor = digits[match.start() - 1] if match.start() else "only 1"
        terminal_one_predecessors[predecessor] += 1

    suffixes = {
        suffix: sum(contour.endswith(suffix) for _record_id, _digits, contour in verified)
        for suffix in ("1", "51", "91", "951", "451", "31")
    }

    final_one_probabilities = [
        digits.count("1") / len(digits) for _record_id, digits, _contour in verified
    ]
    final_one_observed = final_digits["1"]
    final_one_expected = sum(final_one_probabilities)
    final_one_tail = poisson_binomial_tail(final_one_probabilities, final_one_observed)

    palindrome_probabilities = [
        palindrome_probability(digits) for _record_id, digits, _contour in verified
    ]
    palindrome_observed = sum(
        digits == digits[::-1] for _record_id, digits, _contour in verified
    )
    palindrome_expected = sum(palindrome_probabilities)
    palindrome_tail = poisson_binomial_tail(palindrome_probabilities, palindrome_observed)

    same_boundary_digit = 0
    same_boundary_run = 0
    for _record_id, digits, _contour in verified:
        runs = [(match.group(2), len(match.group(1))) for match in RUN.finditer(digits)]
        same_boundary_digit += runs[0][0] == runs[-1][0]
        same_boundary_run += runs[0] == runs[-1]

    contour_palindromes = sum(
        contour == contour[::-1] for _record_id, _digits, contour in verified
    )
    common_contours = Counter(contour for _record_id, _digits, contour in verified)
    by_label: dict[str, list[tuple[str, str, str]]] = {
        "MIG": [row for row in verified if row[0].endswith("-MIG")],
        "BMA": [row for row in verified if row[0].endswith("-BMA")],
    }
    rare = [
        (record_id, digits)
        for record_id, digits, _contour in verified
        if set(digits) - {"1", "5", "9"}
    ]

    within_group_transitions: Counter[str] = Counter()
    for _record_id, sequence in rows:
        for group in re.findall(r"\d+", sequence):
            group_contour = collapsed(group)
            within_group_transitions.update(
                first + second for first, second in zip(group_contour, group_contour[1:])
            )
    augmented_set_transitions = sum(
        count
        for transition, count in within_group_transitions.items()
        if set(transition) <= {"1", "5", "9"}
    )

    # These assertions guard the image-verified corpus and the calculations
    # quoted in README.md against accidental transcription or parser drift.
    assert final_digits == Counter({"1": 133, "5": 6, "9": 2})
    assert terminal_one_predecessors == Counter(
        {"5": 96, "9": 26, "only 1": 10, "3": 1}
    )
    assert suffixes == {"1": 133, "51": 96, "91": 26, "951": 24, "451": 3, "31": 1}
    assert palindrome_observed == 26
    assert contour_palindromes == 90
    assert len(rare) == 14
    assert sum(within_group_transitions.values()) == 205
    assert augmented_set_transitions == 183

    print(f"verified numerical ads: {len(verified)}")
    print(
        "final raw digit:",
        " ".join(f"{digit}={count}" for digit, count in final_digits.most_common()),
    )
    print(
        "terminal 1-run predecessor:",
        " ".join(f"{digit}={count}" for digit, count in terminal_one_predecessors.most_common()),
    )
    print(
        "terminal 1-run lengths:",
        " ".join(f"{length}={count}" for length, count in terminal_one_lengths.most_common()),
    )
    print(
        "ad-contour suffixes:",
        " ".join(f"{suffix}={count}" for suffix, count in suffixes.items()),
    )
    print(
        "final-1 shuffle null:"
        f" observed={final_one_observed} expected={final_one_expected:.3f}"
        f" P(X>=observed)={final_one_tail:.6g}"
    )
    print(
        "raw palindrome shuffle null:"
        f" observed={palindrome_observed} expected={palindrome_expected:.3f}"
        f" P(X>=observed)={palindrome_tail:.6g}"
    )
    print(f"run-collapsed palindromes: {contour_palindromes}")
    print(f"same first/final symbol: {same_boundary_digit}")
    print(f"same first/final symbol and run length: {same_boundary_run}")
    print(
        "most common ad contours:",
        " ".join(f"{contour}={count}" for contour, count in common_contours.most_common(12)),
    )
    print(
        "within-group contour transitions confined to {1,5,9}:"
        f" {augmented_set_transitions}/{sum(within_group_transitions.values())}"
    )
    print("continuity by label:")
    for label, label_rows in by_label.items():
        label_finals = Counter(
            digits[-1] for _record_id, digits, _contour in label_rows
        )
        label_contour_palindromes = sum(
            contour == contour[::-1] for _record_id, _digits, contour in label_rows
        )
        print(
            f"  {label}: ads={len(label_rows)}"
            f" finals={dict(label_finals)}"
            f" contour_palindromes={label_contour_palindromes}"
        )
    print("ads containing a verified symbol outside {1,5,9}:")
    for record_id, digits in rare:
        print(f"  {record_id}: {digits}")


if __name__ == "__main__":
    main()
