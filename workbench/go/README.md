# GO — August–September 1894

Status: **two source-unsolved advertisements solved**.

## Eligibility and source control

The immutable archive contains exactly two records with the case-sensitive
identifier `GO`, and both have initial status `unsolved`:

```text
../../archive/1894/18940802-GO.jpg
../../archive/1894/18940903-GO.jpg
```

`source-sha256.txt` pins both images. The diplomatic transcription in
`transcription.tsv` was checked directly against them.

That image check changes the cipher scoping of the second ad. Printed `E` and
`et` are part of the encrypted clause, not clear French: the recovered table
deciphers them as `T` and `te`, producing `je T aime` and `voudrais te`.

Run:

```sh
python3 workbench/go/solve_go.py
```

## Exact system

GO uses a reciprocal substitution made by reversing this 24-letter alphabet:

```text
cipher: a b c d e f g h i j k l m n o p q r s t u v y z
plain:  z y v u t s r q p o n m l k j i h g f e d c b a
```

Equivalently, the pairs are:

```text
a <-> z  b <-> y  c <-> v  d <-> u  e <-> t  f <-> s
g <-> r  h <-> q  i <-> p  j <-> o  k <-> n  l <-> m
```

`w` and `x` are omitted; neither occurs in either encrypted passage. The
table is reciprocal, so applying it twice restores every nondamaged cipher
letter. No external book or key is required.

The long first-ad runs independently establish the table:

```text
Zplt ljp          -> Aime moi
ot fjdssgt        -> je souffre
lzpf z ejp        -> mais a toi
ijdg ozlzpf       -> pour jamais
```

## Literal output

2 August:

> Aime moi je souffre mais a toi pour jamais.

3 September, with the clear opening retained:

> Reçu 2 let envoy 3 pros vais résumer dans
> n’écris souvent je T aime.voudrais te vrendze.

Everything through `voudrais te` is exact. The final printed cipher group
`cgtkuat` mechanically gives `vrendze`, which is not French. The context
requires `prendre`; that word re-enciphers as `igtkugt`. Thus the clipping has
two localized cipher-letter errors:

```text
position:             1           6
printed cipher:       c           a
required cipher:      i           g
literal plaintext:    v           z
intended plaintext:   p           r
```

The two identical offsets in the damaged word do not change the reciprocal
table established by the other 56 encrypted letters.

## Reading

With capitalization, accents, and punctuation restored:

> « Aime-moi, je souffre, mais à toi pour jamais. »

Using the source site's convention to parenthesize only intended replacement
letters:

> « Reçu 2 let envoy 3 pros vais résumer dans n’écris souvent : je t’aime.
> Voudrais te (p)rend(r)e. »

The private abbreviations in the clear opening are retained rather than
expanded speculatively.
