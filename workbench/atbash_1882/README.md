# Two unlabelled Atbash advertisements — April 1882

Status: **two source-unsolved advertisements solved**.

## Eligibility and source control

The two targets are the unlabelled advertisements of 6 and 13 April 1882.
Both archive records are initially `unsolved`; their diplomatic transcriptions
were checked directly against the clippings and their hashes are pinned in
`source-sha256.txt`.

Run:

```sh
python3 workbench/atbash_1882/solve_atbash_1882.py
```

## Exact system

Both encrypted endings use the reciprocal Atbash mirror:

```text
a <-> z  b <-> y  c <-> x  d <-> v  e <-> u  f <-> t
g <-> s  h <-> r  i <-> q  j <-> p  k <-> o  l <-> n
m <-> m
```

This is specifically the period's 25-letter French alphabet without `w`:

```text
abcdefghijklmnopqrstuvxyz
```

Ordinary 26-letter Atbash does not give these readings: for example, its
`q→j` would make `qlef` begin `j`, while the no-`w` mirror gives the required
`q→i` in `inut.`.

## Readings

### 6 April 1882

```text
jqfqu lux. j.! -> pitie nec. p.!
```

Full mechanical reading:

> « Penséc. Rap. vs lett. 25 nov. chan. jam. pitie nec. p.! »

The clear abbreviations and the decrypted `nec. p.` remain private; they are
not expanded by conjecture.

### 13 April 1882

```text
qlef. uxhqh. -> inut. ecrir.
```

Full cautious reading:

> « Êtes s. pitié souff. aff. m. ne chang. pas, inut[ile] écrir[e]. »

The supplied endings are ordinary abbreviation expansions; the mechanical
output is exactly `inut. ecrir.`.
