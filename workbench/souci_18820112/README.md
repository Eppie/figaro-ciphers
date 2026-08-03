# SOUCI — 12 January 1882

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with the case-sensitive
identifier `SOUCI`. Its initial status is `unsolved`:

```text
../../archive/1882/18820112-SOUCI.jpg
```

`source-sha256.txt` pins the image. The transcription was checked directly
against the clipping; the adjacent business notice beginning `Avis` is not
part of the SOUCI message.

Run:

```sh
python3 workbench/souci_18820112/solve_souci.py
```

## Exact system

The encrypted sentence uses Atbash on the traditional 25-letter French
alphabet without `w`:

```text
cipher: abcdefghijklmnopqrstuvxyz
plain:  zyxvutsrqponmlkjihgfedcba
```

The table is reciprocal. Exact anchors are:

```text
Keynqua  -> Oubliez
mkq      -> moi
jqfqu    -> pitie
luxhqdua -> necrivez
jneg     -> plus
```

The clipping twice prints cipher `n` where `u` is required, producing literal
plaintext `l` where the sentence requires `e`: `plaign(e)z` and `ay(e)z`.
This is the same one-cell writing/setting error in both words and does not
alter the exact mirror alphabet.

## Reading

> SOUCI. — Suis b[ien] malheur[eux], mais ne chang[e] jam[ais]. Oubliez.
> Plaign(e)z-moi, ay(e)z pitié, n'écrivez plus. — 33.

English:

> SOUCI. — I am very unhappy, but never change. Forget me. Pity me, have
> mercy, write no more. — 33.

