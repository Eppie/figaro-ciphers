# FL series, 1895–1900 — solved

Status: **all 28 advertisements solved**. Every one was marked
`unsolved` in the source archive before this work. The archive groups 27 under
identifier `FL`; the second clipping on 13 September 1895 is indexed as
`b-FL`, although its printed label is also `FL`, and belongs to the same
correspondence and cipher.

All 28 clippings use one stable numerical monoalphabetic substitution. The
table continues without a change from 10 August 1895 through 5 September
1900. Values are printed either with points or concatenated despite being one
or two decimal digits. Syntax determines the boundaries. Rare letters needed
inside coded words are simply left in clear.

## Exact observed table

```text
chiffré  1  2  3  4  5  6  8  9  10 11 13 15 16 18 19 22 23
clair    n  o  t  r  e  p  u  i  s  a  c  m  f  l  d  h  b

inchangé g  j  q  v  x  y  z
```

`k` and `w` do not occur in an encrypted run, so no unobserved cell is
invented for them. This does not leave an observed ciphertext glyph
unexplained. Printed dates, hours, street numbers and private initials remain
ordinary numbers where syntax identifies them as such.

## Decisive continuous readings

```text
3.11.9.15.5                 -> T'AIME
6.11.4.9.10                 -> PARIS
5.6.9.19.5.15.9.5           -> ÉPIDÉMIE
13.22.11.4.18.5.10          -> CHARLES
V2819411910                  -> VOUDRAIS
134119135                    -> 13|4|11|9|1|3|5 -> CRAINTE
188119910                    -> 18|8|1|19|9|10 -> LUNDIS
45v95110                     -> REVIENS
1511-13225495-11192455       -> MA CHÉRIE ADORÉE
328j28410                    -> TOUJOURS
V511945199                   -> VENDREDI
```

The long concatenations are especially strong evidence: their only sensible
segmentation repeatedly gives ordinary French under exactly the same table.
The unchanged letters are independently anchored by `gorge`, `jour`, `cinq`,
`voudrais`, `fixer`, `Boncy` and `czar`.

## Literal and damaged passages

Knowing the cipher does not make every private abbreviation or compositor
error into normal prose. Two examples should remain literal in any reported reading:

- 28 August 1897 prints `155103`, which mechanically gives `MEST`; context
  requires `METS`, so this is a transposition in the advertisement.
- 8 September 1897 ends one coded place/passage with
  `185101341148954`, mechanically `LESCRARUIER`. The table is fully fixed by
  the rest of that clipping and the series, but this particular source run is
  corrupt or privately abbreviated and should be marked uncertain rather
  than silently normalized.

Other isolated numbers can be literal dates or addresses. For example, the
opening `3` in `3.131110. 195. 134286` on 16 September 1896 is the clear
numeral in “3 cas de croup”, while the following `13|11|10` is coded `CAS`.

## Reproduction and retained evidence

The archive images are retained under `archive/`; the 15 transcriptions added
during this solve are in `corpus/passes/` and the built diplomatic corpus is
in `corpus/transcriptions/`. `source-sha256.txt` pins every one of the 28
clippings.

Run:

```console
python3 workbench/fl/solve_fl.py
```

The verifier asserts that all 28 records were source-unsolved, checks every
image digest, and reproduces 124 independently readable cipher fragments
spanning every advertisement. OCR was not used as transcription authority.
