# LB48 — 31 July 1881

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with the case-sensitive
identifier `LB48`, and its initial status is `unsolved`:

```text
../../archive/1881/18810731-LB48.jpg
```

`source-sha256.txt` pins the image. The transcription was checked directly
against it; `St-` is clear print and is therefore marked with angle brackets
in `transcription.tsv`.

Run:

```sh
python3 workbench/lb48_18810731/solve_lb48.py
```

## Exact system

Every encrypted letter uses ordinary 26-letter Atbash:

```text
a <-> z  b <-> y  c <-> x  d <-> w  e <-> v  f <-> u  g <-> t
h <-> s  i <-> r  j <-> q  k <-> p  l <-> o  m <-> n
```

The printed `St-` before the first encrypted word is left in clear. Applying
the table twice restores every encrypted character exactly, so no external
key material is needed.

## Reading

The literal output is:

> « St-Valery, caux, rue du havre, maison capitaine Rizher. »

With capitalization and accents restored, and the apparent `z`-for-`c`
enciphering slip marked using the site's convention:

> « St-Valéry, Caux, rue du Havre, maison capitaine Ri(c)her. »

English:

> “Saint-Valery, Caux, rue du Havre, Captain Richer's house.”
