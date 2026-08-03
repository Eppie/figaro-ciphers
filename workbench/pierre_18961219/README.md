# PIERRE — 19 December 1896

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement whose case-sensitive identifier
is `Pierre`, and its initial status is `unsolved`:

```text
../../archive/1896/18961219-Pierre.jpg
```

The transcription was checked directly against the clipping, whose hash is
pinned in `source-sha256.txt`.

Run:

```sh
python3 workbench/pierre_18961219/solve_pierre.py
```

## Exact system

Only vowels are enciphered. Each is replaced by a fixed consonant; all
consonants remain unchanged:

```text
plain:   a  e  i  o  u
cipher:  b  f  k  p  x
```

The cipher is deliberately non-injective because `b`, `f`, `k`, `p`, and `x`
can also be unchanged plaintext consonants. Context disambiguates them when
reading, while enciphering is fully deterministic. Re-enciphering the recovered
plaintext reproduces every character of the clipping exactly.

Examples:

```text
Indispensable -> Kndkspfnsbblf
voir           -> vpkr
personne       -> pfrspnnf
pour           -> ppxr
supplie        -> sxpplkf
troisieme      -> trpkskfmf
rendez         -> rfndfz
```

## Reading

The literal output, without supplying the telegram-like omissions, is:

> « Indispensable te voir en personne mais non pour d'Antin te supplie pour
> la troisième fois fixer rendez vous. »

A cautious normalized reading is:

> « Indispensable [de] te voir en personne, mais non ?pour d'Antin?. [Je] te
> supplie pour la troisième fois [de] fixer rendez-vous. »

English:

> “It is essential to see you in person, but not ?for/at d'Antin?. I beg you
> for the third time to arrange a meeting.”
