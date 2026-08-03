#!/usr/bin/env python3
"""Retained key recovery for the September-October 1892 X advertisements.

Stage 1 brute-forces short numeric (Gronsfeld) keys applied with a per-word
restart, scoring against French quadgrams built from the retained corpus
research/sources/corpora/monte-cristo-t1/pg17989.txt. The best key comes out
as the cycle (3,1,2) - i.e. the 1,2,3 cycle entered at the wrong phase - with
about a third of the words decoding to plain French and the rest garbled.

Stage 2 decodes every word at all three phases of the 1,2,3 cycle. The
French-reading phase of each word turns out to equal (letter offset of the
word in its message) mod 3: the key does not restart per word at all but runs
continuously over the message letters (printed full stops skipped, elision
letters counted). Two single-step key skips (18920911-X before "tendresses",
18921002-X inside "moi") complete the fit; solve_x.py asserts the result
character for character.

Run from the repository root:  python3 workbench/x/crack_x_gronsfeld.py
"""
import math
import re
import unicodedata
from collections import Counter
from itertools import product

A25 = "abcdefghijklmnopqrstuvxyz"
IDX = {c: i for i, c in enumerate(A25)}

ADS = {
    "18920908-X": "xqye gxsg dx vrj v'djoh ug ibvlhxhscl quyt",
    "18920911-X": "txlt gxsgxbv kpv emctvgx fpzpkl vp sfx dsihov "
                  "x'bkpf c'xpk xpxxf xfpgsgvtgv ccltgut",
    "18920916-X": "tgubk uvg s ekpbpfig vpku ppcf jhvtht",
    "18920927-X": "ngudk epp ofvxsgv xqyt clug ejgq bolukht",
    "18921002-X": "cgef vufu vbih nblt opk x'bkpf dhfp xfpgsgx",
}


def quadgram_model():
    raw = open(
        "research/sources/corpora/monte-cristo-t1/pg17989.txt", encoding="utf-8"
    ).read().lower()
    raw = unicodedata.normalize("NFD", raw)
    raw = "".join(c for c in raw if not unicodedata.combining(c))
    seq = " " + " ".join(re.findall(r"[a-z]+", raw)) + " "
    counts = Counter(seq[i : i + 4] for i in range(len(seq) - 3))
    total = sum(counts.values())
    floor = math.log10(0.01 / total)
    return {g: math.log10(c / total) for g, c in counts.items()}, floor


def words():
    out = []
    for ct in ADS.values():
        for w in ct.split():
            out.append(w.replace("'", ""))
    return out


def decode_word(word, key, phase):
    out = []
    i = phase
    for ch in word:
        out.append(A25[(IDX[ch] - key[i % len(key)]) % 25])
        i += 1
    return "".join(out)


def stage1():
    table, floor = quadgram_model()

    def score(text):
        s = " " + text + " "
        return sum(table.get(s[i : i + 4], floor) for i in range(len(s) - 3))

    ws = words()
    best = []
    for length in (1, 2, 3):
        for key in product(range(10), repeat=length):
            text = " ".join(decode_word(w, key, 0) for w in ws)
            best.append((score(text), key))
    best.sort(reverse=True)
    print("stage 1: best per-word-restart keys")
    for sc, key in best[:5]:
        print(f"  {sc:8.1f}  key={key}")
    return best[0][1]


def stage2():
    print("\nstage 2: every word at all three phases of the 1,2,3 cycle")
    for rid, ct in ADS.items():
        print(rid)
        offset = 0
        for w in ct.split():
            core = w.replace("'", "")
            options = [decode_word(core, (1, 2, 3), ph) for ph in range(3)]
            print(
                f"   {w:12s} offset {offset:3d} (stream phase {offset % 3})  "
                f"ph0:{options[0]:12s} ph1:{options[1]:12s} ph2:{options[2]}"
            )
            offset += len(core)
        print()


if __name__ == "__main__":
    stage1()
    stage2()
