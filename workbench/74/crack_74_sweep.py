#!/usr/bin/env python3
"""Retained discovery script for the "74"/"47" series.

The series was found by sweeping every built corpus transcription with the
established workbench/2f/ key and ranking the decodes by French quadgram
score (model built from research/sources/corpora/monte-cristo-t1/). The
members separate cleanly: every ad scoring better than about -5.7 per letter
deciphers to telegraphic French (or the couple's occasional English) under
the key, and the next-best non-member scores below -5.85. The sweep is how
the family membership list in solve_74.py was enumerated; the two key cells
this series adds (l->h, j->k) were recovered from the residual words
(dimanche, tache, souhaits, bonheur, huit, his / jack, kisses).

Run from the repository root:  python3 workbench/74/crack_74_sweep.py
"""
import csv
import glob
import math
import re
import unicodedata
from collections import Counter

KEY = {"0": "r", "o": "r", "1": "m", "2": "o", "3": "d", "4": "a", "5": "l",
       "6": "b", "7": "s", "8": "i", "9": "u", "b": "n", "g": "p", "h": "j",
       "i": "q", "k": "v", "m": "e", "n": "g", "q": "z", "s": "x", "v": "t",
       "x": "y", "y": "f", "z": "c",
       "l": "h", "j": "k"}  # the two cells added by this series


def quadgram_model():
    raw = open(
        "research/sources/corpora/monte-cristo-t1/pg17989.txt", encoding="utf-8"
    ).read().lower()
    raw = unicodedata.normalize("NFD", raw)
    raw = "".join(c for c in raw if not unicodedata.combining(c))
    seq = " " + " ".join(re.findall(r"[a-z]+", raw)) + " "
    counts = Counter(seq[i:i + 4] for i in range(len(seq) - 3))
    total = sum(counts.values())
    return {g: math.log10(c / total) for g, c in counts.items()}, math.log10(0.01 / total)


def decode(ciphertext):
    out, literal = [], False
    for ch in ciphertext:
        if ch == "<":
            literal = True
        elif ch == ">":
            literal = False
        elif not literal:
            out.append(KEY.get(ch.lower(), ch.lower()))
    return "".join(out)


def main():
    table, floor = quadgram_model()
    rows = []
    for tsv in glob.glob("corpus/transcriptions/*.tsv"):
        for row in csv.DictReader(open(tsv), delimiter="\t"):
            stream = " ".join(re.findall(r"[a-z]+", decode(row["ciphertext"])))
            if len(stream) < 15:
                continue
            padded = " " + stream + " "
            score = sum(table.get(padded[i:i + 4], floor) for i in range(len(stream) + 1))
            rows.append((score / len(stream), row["record_id"], stream[:70]))
    rows.sort(reverse=True)
    for avg, rid, preview in rows[:35]:
        print(f"{avg:7.3f} {rid:18s} {preview}")


if __name__ == "__main__":
    main()
