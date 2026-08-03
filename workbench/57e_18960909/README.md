# 57 E — 9 September 1896

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with identifier `57E`. Its
initial status is `unsolved`, and both source solution fields are empty:

```text
../../archive/1896/18960909-57E.jpg
```

The image-checked transcription distinguishes the encrypted spans from the
French printed in clear. `source-sha256.txt` pins the clipping.

Run:

```sh
python3 workbench/57e_18960909/solve_57e.py
```

## Exact system

The encrypted spans use a one-place Caesar shift on the traditional 25-letter
French alphabet without `w`:

```text
alphabet: abcdefghijklmnopqrstuvxyz
decrypt:  advance each cipher letter by one place
```

The decisive check is `dvokhb -> explic`: this requires `v->x`. On the
ordinary 26-letter alphabet it would begin `ew...`, so the alphabet convention
is exact rather than assumed.

## Reading

The complete literal text, retaining private abbreviation, is:

> « Imposs. acc. rupture. tt. explic. Ecr. de s. »

Probable expansions include `Imposs[ible]`, `explic[ation]`,
`Écr[is] de s[uite]`. The meaning of `acc.` and `tt.` is private or uncertain,
so it is not silently expanded.

English, conservatively:

> “Impossible ... break/rupture ... explanation. Write at once.”
