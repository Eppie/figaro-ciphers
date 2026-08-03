# FIN — 28 October 1888

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with the case-sensitive
identifier `Fin`, and its initial status is `unsolved`:

```text
../../archive/1888/18881028-Fin.jpg
```

`source-sha256.txt` pins the image, and the transcription was manually checked
against it.

Run:

```sh
python3 workbench/fin_18881028/solve_fin.py
```

## Exact system

This is a Caesar shift on the traditional 25-letter French alphabet omitting
`w`:

```text
abcdefghijklmnopqrstuvxyz
```

To decrypt, move every letter one place backward around that alphabet. Thus
`b->a`, `f->e`, `t->s`, `v->u`, and—decisively—`x->v`. The last mapping makes
`xpjs -> voir` and `efxbo -> devan[t]`; an ordinary 26-letter Caesar alphabet
would incorrectly give `woir` and `dewan`.

## Reading

The exact mechanical output is:

> « sera imp ns voir'ap din tach sortir 6 h serai devan 21 ser aus merc 10 h
> ru D en t ca 3 h oq. »

This is heavily abbreviated private shorthand. Secure local expansions include
`tach[e]`, `devan[t]`, and `merc[i]`; `din` is probably a one-letter
enciphering error for `dim[anche]`, and `aus` is probably `au(x)`. The rest is
left literal rather than guessed because the exact Caesar table is already
fully established.

English, only where the abbreviations are secure:

> “... see [you] after ... try to go out at 6 p.m.; I will be in front of 21
> ... thanks ... 10 p.m. ... 3 p.m. ...”
