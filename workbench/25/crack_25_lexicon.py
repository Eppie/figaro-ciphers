#!/usr/bin/env python3
"""Lexicon candidate search for the residual words of the 1894 '25' family.

Model: encipher plain word with shifts alternating +2/+3 (either start),
on the 25-letter no-w alphabet. Slip types per position:
  ok    : cipher == plain + sched
  varpm : cipher == (plain +/- 1) + sched      (slide read one column off,
                                                or u/v-, m/n-type hand slip)
  swap  : cipher == plain + (5 - sched)        (wrong table)
A candidate is reported with its slip count and slip detail.
"""
import re, sys, unicodedata
from collections import Counter

A25 = "abcdefghijklmnopqrstuvxyz"
IDX = {c: i for i, c in enumerate(A25)}

TARGETS = ["yvclofpy", "sglplig", "rdtfu", "udif", "gvrfth", "elgq", "olmog",
           "yrxg", "ddkvtv", "zgqfugqk", "hocfjdv", "frpqgv", "ecluhtv"]

def strip_accents(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

def load_lexicon(paths):
    words = Counter()
    for p in paths:
        try:
            txt = strip_accents(open(p, encoding="utf-8", errors="replace").read().lower())
        except OSError:
            continue
        for w in re.findall(r"[a-z]+", txt):
            if 2 <= len(w) <= 12 and "w" not in w:
                words[w] += 1
    return words

def slips_for(plain, ct, start):
    """Return list of per-position slip labels or None if impossible."""
    if len(plain) != len(ct):
        return None
    out = []
    for i, (p, c) in enumerate(zip(plain, ct)):
        if p not in IDX or c not in IDX:
            return None
        sched = start if i % 2 == 0 else 5 - start
        pi, ci = IDX[p], IDX[c]
        if (pi + sched) % 25 == ci:
            out.append(".")
        elif (pi + 1 + sched) % 25 == ci:
            out.append("+")          # neighbour above (e.g. u written v)
        elif (pi - 1 + sched) % 25 == ci:
            out.append("-")
        elif (pi + 5 - sched) % 25 == ci:
            out.append("S")          # wrong table
        else:
            return None
    return out

def main():
    lexpaths = [
        "research/sources/corpora/monte-cristo-t1/pg17989.txt",
        "research/sources/dictionary-candidates/petitdictionnai00littgoog/petitdictionnai00littgoog_djvu.txt",
        "research/sources/dictionary-candidates/fre_b2063433b/fre_b2063433b.txt",
        "research/sources/dictionary-candidates/nouveaudictionn00largoog/nouveaudictionn00largoog.txt",
    ]
    lex = load_lexicon(lexpaths)
    print(f"lexicon size: {len(lex)}", file=sys.stderr)
    for ct in TARGETS:
        print(f"\n=== {ct} ===")
        found = []
        for w, freq in lex.items():
            if len(w) != len(ct):
                continue
            for start in (2, 3):
                sl = slips_for(w, ct, start)
                if sl is None:
                    continue
                nsl = sum(1 for s in sl if s != ".")
                if nsl <= 2:
                    found.append((nsl, -freq, w, start, "".join(sl)))
        for nsl, negfreq, w, start, sl in sorted(found)[:12]:
            print(f"  {w:12s} start{start} slips={nsl} [{sl}] freq={-negfreq}")

if __name__ == "__main__":
    main()
