# E series — January 1884 to December 1886

Status: **all 22 advertisements solved**.
All 22 advertisements use the same keyed monoalphabetic substitution. No
dictionary, codebook, or other external edition is involved.

## Sources and reproducibility

The source clippings are:

```text
../../archive/1884/18840112-E.jpg
../../archive/1884/18840113-E.jpg
../../archive/1884/18840121-E.jpg
../../archive/1884/18840227-E.jpg
../../archive/1884/18840303-E.jpg
../../archive/1884/18840314-E.jpg
../../archive/1884/18840503-E.jpg
../../archive/1884/18840609-E.jpg
../../archive/1884/18841220-E.jpg
../../archive/1885/18850209-E.jpg
../../archive/1885/18850212-E.jpg
../../archive/1885/18850217-E.jpg
../../archive/1885/18850504-E.jpg
../../archive/1885/18850603-E.jpg
../../archive/1885/18850621-E.jpg
../../archive/1885/18850625-E.jpg
../../archive/1886/18860121-E.jpg
../../archive/1886/18860202-E.jpg
../../archive/1886/18860405-E.jpg
../../archive/1886/18860531-E.jpg
../../archive/1886/18861126-E.jpg
../../archive/1886/18861218-E.jpg
```

`source-sha256.txt` records their current SHA-256 digests; all 22 were
rechecked successfully. `ocr/` contains French Tesseract locating aids, not
authoritative transcriptions. `solve_e.py` contains conservative,
image-checked ciphertexts and emits the mechanical decipherment.

Run:

```sh
python3 workbench/e/solve_e.py
```

## Exact system

Ciphertext to plaintext:

```text
0→l  1→b  2→f  3→c  4→d  5→i  6→e  7→a  8→m
a→g  b→p  c→n  d→k  e→r  f→t  g→y  h→w
j→v  m→h  n→j  p→u  r→o  s→q  t→s
```

Equivalently, for the plaintext alphabet:

```text
plain : a b c d e f g h i j k l m n o p q r s t u v w x y z
cipher: 7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h ? g ?
```

Plaintext `x` and `z` do not occur in this corpus, so their unused cipher
symbols are not observable. That does not prevent exact decipherment of any
of the 22 ads: every cipher symbol that actually occurs is assigned. The
isolated printed `9` on 17 February 1885 is a clear time (“9 o'clock”), not a
cipher symbol. In the same clipping the apostrophe in `r'30r` (*o'clo[ck]*)
can resemble a small `9`.

The longer E corpus fixes two cells that the shorter numbered 1886–1887
corpus leaves ambiguous:

- cipher `4` is **d**, not an `i` homophone (`46t → des`, `4p → du`,
  `45e7 → dira`, `f74re6 → t'adore`);
- cipher `1` is **b**, not an `s` homophone (`170 → bal`, `173d → back`,
  `1rcn → bonj[our]`, `ber171 → probab[lement]`).

## Independent checks

The key is supported repeatedly in French:

```text
86e35       → merci
3m6e56      → chérie
26886       → femme
f7586       → t'aime
8rc 78rpe   → mon amour
sp5         → qui
f74re6      → t'adore
tp5t t6p0  → suis seul
t7ct fr5    → sans toi
```

and independently in English:

```text
A074 grp m7j6  → Glad you have
173d            → back
fm7f 5 8ptf    → that I must
g67e            → year
Hm6c 4p00       → When dull
0rj6 grp        → love you
h52 2re 6j6e   → wife for ever
mrh 5 85tt grp → how I miss you
467e0g          → dearly
```

The writers switch freely between abbreviated French and English. They also
omit letters and occasionally mis-encipher or misprint a glyph. Those defects
explain local roughness in the literal output; they do not alter the
one-symbol/one-letter system.

## Literal readings

The mechanical output deliberately preserves abbreviation and error. Several
especially clear messages normalize as follows:

- 27 February 1884:
  `Ce soir au bal, pense à moi, ma femme. Je t'aime. Pass[e].`
- 3 March 1884:
  `T'env[...], mon souv[enir] du matin, ma chérie. Tu es mon amour.`
- 9 February 1885:
  `Mon bonj[our], ma chérie, qui te dira : je t'adore.`
- 4 May 1885:
  `Oui, je t'aime, ma chérie, et suis seul sans toi.`
- 25 June 1885:
  `... ma chérie, how I miss you.`
- 21 January 1886:
  `Cert[ainement] lund[i]... Je t'ad[ore], ma femme, ne pense qu'à toi.`

The remaining ads are still mechanically decoded in `solve_e.py`, but their
telegraphic abbreviations, code-switching, or source damage make a polished
continuous reading less certain. Complete plaintext is not required once the
exact operative system is secure.
