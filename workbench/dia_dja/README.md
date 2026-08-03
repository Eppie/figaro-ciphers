# DIA / DIAb / DJA — 1879–1883

Status: **40 of 42 advertisements solved;
two opening advertisements remain unresolved**.

## Boundary and status

The immutable archive contains **42 source-unsolved advertisements** in this
correspondence:

- 17 labeled `DIA`;
- one second 20 August 1879 clipping labeled `DIAb`;
- 24 labeled `DJA`.

There are no source-solved DIA/DIAb/DJA records in the dossier.

**Forty advertisements are solved.** The mixed-symbol phase begins
on 14 August 1879 and continues through 31 August 1883. It uses one fixed
monoalphabetic substitution with a rare homophone and requires no external
book or edition.

**Still unsolved: 2.** The opening notices of 24 and 30 July
1879 are a genuinely different digit-only phase. The first has 72 digits and
near-random digit frequencies; the second interleaves two digit strings with
clear French. Tests of direct substitution, periodic digit shifts, pair
coordinates, and two- and three-prefix straddling checkerboards did not
produce a reproducible system. A plausible sentence-level guess is not enough
to establish the exact system.

## Exact mixed-symbol system

Ciphertext to plaintext:

```text
,→l  0→r  1→e  2→t  3→n  4→c  5→i  6→u  7→d  8→o  9→p
d→m  e→g  f→e  i→z  j→s  n→a
```

`f→e` is a rare homophone of the usual `1→e`; the image-checked
`1en0f1j` gives `égarées`. The unusual `i→z` is fixed by
`01371i`→`rendez`. Plaintext letters absent from this compressed
correspondence need no invented assignments.

Printed spaces are unreliable: they often cut through plaintext words.
Ordinary punctuation and the cipher symbol comma can also be typographically
ambiguous. Consequently the program prints a mechanical character stream;
normalization must rejoin phrases rather than treating every source space as
a word boundary.

Run:

```sh
python3 workbench/dia_dja/solve_dia_dja.py
```

The program fails if the archive eligibility boundary, any of the 42 source
checksums, the 2/40 phase split, or any of 20 independent key anchors changes.

## Decisive plaintext anchors

These are all taken from records initially marked unsolved:

```text
d1045       merci
205j21      triste
,85371285   loin de toi
48160       coeur
,n3652      la nuit
2n5d1       t'aime
31j85j      ne sois
nd860       amour
d83nd860    mon amour
0132011     rentrée
j10n5       serai
dn5201jj1   maîtresse
n78011      adorée
n5d1j       aimes
n53j5       ainsi
71285       de toi
en071       garde
nd86016j1   amoureuse
01371i      rendez
1en0f1j     égarées
```

The anchors cover every secure cipher symbol and span 1879, 1880, 1881, and
1883. They also expose genuine source errors. Most notably, the 28 March 1880
clipping prints `9n5j10j`, mechanically `paisers`, where the context requires
`baisers`; `9→p` is independently fixed by the many `9,6...` (`plu...`)
occurrences. This is an enciphering/setting error, not a second key.

## Preserved material

- All 42 original clippings remain local under `archive/1879/`,
  `archive/1880/`, `archive/1881/`, and `archive/1883/`.
- `source-sha256.txt` pins every source image.
- `ocr/` contains all 42 locating OCR files, including the easily missed
  `18790820-DIAb.txt`. OCR is not treated as authoritative.
- `solve_dia_dja.py` contains the image-checked key, locating
  transcriptions, eligibility audit, and mechanical decoder.

Nothing has been written back to the immutable archive.
