# LABUNOW — 21 June 1877

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with the case-sensitive
identifier `LABUNOW`, and its initial status is `unsolved`:

```text
../../archive/1877/18770621-LABUNOW.jpg
```

`source-sha256.txt` pins the clipping. The transcription was checked directly
against that image. The Polish conjunction `i`, printed between encrypted
passages, and the final pseudonym `Mageroliputy`, printed after the dash, are
clear material and are marked with angle brackets in `transcription.tsv`.

Run:

```sh
python3 workbench/labunow_18770621/solve_labunow.py
```

## Exact system

The Polish text uses a reciprocal monoalphabetic substitution. Six pairs are
swapped, while every other letter stays unchanged:

```text
a <-> m    e <-> g    i <-> l
o <-> r    u <-> p    y <-> t
```

The choice of pairs is especially transparent in Polish:

```text
Urstima      -> Posylam       (Posyłam)
nmjdorzszgj  -> najdrozszej   (najdroższej)
zrngczcg     -> zoneczce      (żoneczce)
eromcta      -> goracym       (gorącym)
ilsyrw       -> listow        (listów)
wtsimiga     -> wyslalem      (wysłałem)
```

Because the table is an involution, applying it twice restores the clipping
exactly. No book, dictionary, or other external key material is required. A
public-domain Polish corpus was useful only for language identification; it is
retained under `research/sources/corpora/polish-gutenberg/` and is not part of
the cipher key.

## Reading

The mechanical output, before restoring Polish diacritics, is:

> Posylam mojej najdrozszej zoneczce i dzieciulom po goracym busiakku.
> Listow wyslalem do Ciebie szesc. — Mageroliputy.

`busiakku` is the literal output. Context requires modern Polish `buziaku`;
the clipping therefore contains `s` for `z` and one extra `k`, rendered below
with the reading conventions. `dzieciulom` is an affectionate/nonstandard
form and is left as printed rather than modernized.

> « Posyłam mojej najdroższej żoneczce i dzieciulom po gorącym
> bu(z)iak(k)u. Listów wysłałem do Ciebie sześć. — Mageroliputy. »

English:

> “I send my dearest little wife and the little children each a warm kiss. I
> have sent you six letters. — Mageroliputy.”
