# E. F. G. H. — 3 December 1880

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with identifier `EFGH`. Its
initial status is `unsolved`, and both its source solution and cipher-detail
fields are empty:

```text
../../archive/1880/18801203-EFGH.jpg
```

The transcription was checked directly against the clipping and
`source-sha256.txt` pins that image.

Run:

```sh
python3 workbench/efgh_18801203/solve_efgh.py
```

## Exact system

The encrypted text uses Atbash on the traditional 25-letter French alphabet
without `w`:

```text
alphabet: abcdefghijklmnopqrstuvxyz
pairs:    a-z b-y c-x d-v e-u f-t g-s h-r i-q j-p k-o l-n
fixed:    m
```

The table is reciprocal. Applying it twice restores every printed cipher
letter exactly, and no external material is needed.

## Reading

The exact mechanical output is:

> « coeurt. a. toi, jamaisrien autre. Pen. t. a toi, »

The source omits word boundaries around its abbreviations. A cautious reading
using the site's addition convention is:

> « Cœur t[oujours] à toi, jamais rien autre. Pen[sée] t[oujours] à toi. »

English:

> “My heart is always yours, never anything else. My thoughts are always with
> you.”
