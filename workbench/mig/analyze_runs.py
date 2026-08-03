#!/usr/bin/env python3
"""Inventory repeated-digit runs in the MIG/BMA OCR locating aids.

The OCR is intentionally not treated as authoritative. This script exposes a
testable run-length-coordinate hypothesis and points back to the clippings
whose symbols must be checked manually before any key is claimed.
"""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
TOKEN = re.compile(r"\d+")
RUN = re.compile(r"((\d)\2*)")


def signature(token: str) -> tuple[tuple[str, int], ...]:
    return tuple((match.group(2), len(match.group(1))) for match in RUN.finditer(token))


def main() -> None:
    files = sorted((HERE / "ocr").glob("*.txt"))
    assert len(files) == 147, f"expected 147 OCR aids, found {len(files)}"

    runs: Counter[tuple[str, int]] = Counter()
    signatures: Counter[tuple[tuple[str, int], ...]] = Counter()
    examples: defaultdict[tuple[tuple[str, int], ...], list[str]] = defaultdict(list)
    for path in files:
        for token in TOKEN.findall(path.read_text(encoding="utf-8")):
            token_signature = signature(token)
            signatures[token_signature] += 1
            if len(examples[token_signature]) < 3:
                examples[token_signature].append(f"{path.stem}:{token}")
            runs.update(token_signature)

    print(f"OCR locating aids: {len(files)}")
    print("most frequent maximal same-digit runs:")
    for (digit, length), count in runs.most_common(24):
        print(f"  digit={digit} length={length}: {count}")

    print("most frequent complete token signatures:")
    for token_signature, count in signatures.most_common(24):
        rendered = " ".join(f"{digit}^{length}" for digit, length in token_signature)
        print(f"  {rendered}: {count}; {'; '.join(examples[token_signature])}")


if __name__ == "__main__":
    main()
