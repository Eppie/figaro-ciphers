# FFCC — 3 September 1898

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with identifier `FFCC`. Its
initial status is `unsolved`, and its source solution fields are empty:

```text
../../archive/1898/18980903-FFCC.jpg
```

The transcription was checked directly against the clipping and
`source-sha256.txt` pins that image. Text already in clear is marked with angle
brackets in `transcription.tsv`.

Run:

```sh
python3 workbench/ffcc_18980903/solve_ffcc.py
```

## Exact system

The final encrypted passage uses Caesar −5 on the traditional 25-letter French
alphabet without `w`:

```text
alphabet: abcdefghijklmnopqrstuvxyz
decrypt:  move each cipher letter five places backward
```

The two exact place names make the key independently checkable:

```text
Xfxjhtaxz  -> Rarecourt  (Rarécourt)
hqjxrtsz   -> clermont
js         -> en
fxltssj    -> argonne
```

An ordinary 26-letter shift produces nonsense; the 25-letter convention gives
both `Rarécourt` and `Clermont-en-Argonne` without adjustment.

## Reading

With the opening clear abbreviations retained, the complete mechanical text is:

> « Trist. ss. nouv. de t. Pens. te quit. pas. Libr. 18. Paris. Rarecourt.
> clermont en argonne. Oyn. »

A cautious normalized reading is:

> « Trist[e], s[an]s nouv[elles] de t[oi]. [Ma] pens[ée] [ne] te quitt[e]
> pas. Libr[airie] 18, Paris. Rarécourt, Clermont-en-Argonne. Oyn. »

`Oyn` is the literal output of the final `Tds` and is probably private initials
or shorthand.

English:

> “Sad, without news from you. My thoughts never leave you. Bookshop 18,
> Paris. Rarécourt, Clermont-en-Argonne. Oyn.”
