# LC15 series, 1879–1882 — partial decipherment

Status: **10 of 22 advertisements solved**. All 22 were marked
`unsolved` in the source archive before this work. The clippings divide into
two homophonic-substitution periods:

- 9 August 1879–24 April 1881: one stable mixed digit/letter table, used in
  sixteen ads. Every observed cell is secure except cipher `i`; the ten ads
  that do not contain that cell are therefore solved.
- 16 August 1881–2 July 1882: a revised table used in six ads. Its blocks
  `rianv` and `trianv` give `adore` and `t'adore`; `unpnz; tnzg…` also has the
  strong working reading `ordre; très…`. Too many cells remain underdetermined
  for any of these six ads to be solved.

The complete 22-ad transcription is retained in `corpus/transcriptions/`.
The final twelve transcriptions were read manually from the clipping images;
OCR was not used as authority. Source hashes for every ad are in
`source-sha256.txt`.

## First table

The secure cipher-to-plaintext table is:

```text
0=s  1=i  2=l  3=a  4=e  5=v  6=r  7=i  8=p  9=t
a=c  b=g  d=u  g=n  h=c       m=e  n=z  o=m  p=d
q=s  r=h  s=b  t=o  u=j  y=m
```

Cipher `i` is provisionally `e`, but all its occurrences lie in compressed
initial sequences and do not establish that cell independently. It is omitted
from the verifier's authoritative key. This leaves six first-table ads
unresolved rather than promoting a statistical guess to a solution.

The system deliberately has homophones: `0/q→s`, `1/7→i`, `a/h→c`,
`4/m→e`, and `o/y→m`. Rare French letters do not occur in the recovered
table. Printed spacing in the 1880 ads is largely compositor letterspacing,
not word division.

## Decisive cribs

These continuous runs fix the system independently of the statistical
discovery scripts:

```text
s7mg 93pt6m              -> bien t'adore
omqad70m0 g37 8d mh676m  -> mes cuise(s), n'ai pu écrire
2tgb                     -> long
hrm6 3pt6m               -> cher adoré
6m54                     -> rêve
mh675mn                  -> écrivez
```

The newspaper's `cuises` has one `s` where normal French requires `cuisses`;
the mechanical output is preserved. Other passages are highly abbreviated or
appear to consist of private initials, but that does not affect the exact
table for the ten counted ads.

## Counted mechanical readings

```text
1879-09-17  lu lettre merci vais trem bien t'adore
1879-09-24  Benis lettre m conmolent vais bien t'adore
1879-10-07  reçu lettre mes cuises n'ai pu écrire / vais bien revenu Paris
            t'adore bai jeune triste m
1879-10-15  Oncle mort suis si l'écrivez vais bien mb
1879-10-21  Merc cher adoré cu bon h rêve m revenu Emil b
1880-09-05  rec letr ste / ben t'ad v bmb rev bie n t par
1880-09-12  E c r i v p a r p r a v v e n d t a d v bmb re c let
1880-09-19  part lund craig n pa m e cr t ad v b m b
1880-09-26  rec let nul c h a mm p e n m c t o i t ad e o l v bmb
1880-10-03  Merc let ami ados rentr lund par v bmb
```

These are literal mechanical streams with only spacing supplied for
readability; private expansions are not asserted.

## Reproduction

```console
python3 workbench/lc15/solve_lc15.py
```

The verifier checks that all 22 records were source-unsolved, verifies every
clipping against the retained SHA-256 list, asserts exact family coverage,
checks complete observed-glyph coverage for the ten counted ads, and reproduces
the continuous cribs and mechanical readings.

The retained `crack_lc15.py` and `crack_lc15_phase2.py` scripts document the
quadgram and crib-assisted discovery work. Their statistical output is not
treated as authoritative.
