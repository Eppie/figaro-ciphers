# 54 — October 1893

Status: **three source-unsolved advertisements solved**.

## Result

The advertisements of 12, 15 and 19 October 1893 use Vigenère with the
numeric key `2,3` on the traditional 25-letter French alphabet without `w`.
The key runs continuously over the letters of each advertisement; spaces,
punctuation and the isolated printed figure `9` do not advance it.

The three initial phases are respectively `+2`, `+3`, `+2`. The 12 October
ad advances the key once before its fifth printed cipher letter, so its first
word uses `+2,+3,+2,+3` and the rest starts on `+3`. This is the same kind of
one-step stream slip already documented in the later `25` family.

The system is exact even though the writers' private abbreviations and six
bad cipher cells leave localized editorial uncertainties. The mechanical
output is kept separate from the intended reading below.

## Eligibility and source control

The immutable archive has exactly three source-unsolved records with the
case-sensitive identifier `54`:

```text
../../archive/1893/18931012-54.jpg
../../archive/1893/18931015-54.jpg
../../archive/1893/18931019-54.jpg
```

`source-sha256.txt` pins all three images. The diplomatic transcription in
`transcription.tsv` was checked directly against the clippings; in particular,
the `9` in `Dlg9` is a figure, and the three suspension points after `dxx` are
printed punctuation.

Two source-solved advertisements also use the bare identifier `54` in 1900.
They use a different one-step Caesar system and are an identifier collision;
`solve_54.py` asserts that they remain excluded.

## Exact system

Cipher is plaintext plus the active shift:

```text
plain      a b c d e f g h i j k l m n o p q r s t u v x y z
odd  (+2)  c d e f g h i j k l m n o p q r s t u v x y z a b
even (+3)  d e f g h i j k l m n o p q r s t u v x y z a b c
```

The alphabet and both rows are independently fixed by clean words:

```text
yrxg       -> voud
syg        -> que
ork        -> moi
xx         -> tu       (when the word starts on +3)
x'cloh     -> t'aime   (when the phrase starts on +3)
```

The two readings of cipher `x` are diagnostic. On the alphabet without `w`,
`x−3=t` and `x−2=u`; the ordinary 26-letter alphabet would instead give `u`
and `v`.

## Mechanical output and readings

Notation follows the source site: `[...]` supplies omitted or expanded text,
`(x)` gives the intended letter in place of a malformed cipher cell, and
`?...?` marks private shorthand that remains opaque.

### Thursday 12 October 1893

```text
CT  Rhpv xx d ork p' clohg xx dxx... syg mg¶x' cloh ddkygu.
PT  pens tu a moi m' aimee tu aut... que je¶t' aime baiuer.
```

Reading:

> « Pens[e]-tu à moi ? M'aime(s)-tu aut[ant]… que je t'aime ? Bai(s)er. »

The final letter of mechanical `aimee` and the fourth letter of `baiuer` are
bad cipher cells. The intended question is nevertheless transparent from the
exact surrounding words.

### Sunday 15 October 1893

```text
CT  Dlg9 gqpyahg dkegvqlp dtj v'dkpg eclvhtv.
PT  ajd9 ennuyee aibesoin arg t'aime baiters.
```

Reading:

> « ?Ajd9? Ennuyée. Ai besoin arg[ent]. T'aime. Bai(s)ers. »

`ai besoin` is printed as one cipher group, which does not affect a stream
that skips spaces. `arg` is the ordinary truncation of *argent*. No period
source found in the retained corpus establishes what `ajd9` means, so it is
not expanded. The final word has one adjacent cipher-cell error.

### Thursday 19 October 1893

```text
CT  Yrxg gxth nqpg ndkv rugqf xqyu ogv ddkogu.
PT  voud etre lnnd lais prend tous les bailer.
```

Conservative reading:

> « Voud[rais] être [à] L(o)nd[res], (m)ais prend[s] tous les bai(s)er[s]. »

*Londres* is strongly suggested but remains an editorial reading: `nqpg` is
one cipher cell from the exact `nrpg` for `lond`, while the archive frequently
truncates the city name. `lais` is one adjacent cipher cell from *mais*.
The final `s` of *prends* and plural *baisers* are supplied rather than
pretended to be printed.

## Residual audit

Positions count cipher letters only, from one; spaces, punctuation and `9`
are skipped.

| Record | Position | Printed | Expected | Mechanical | Intended |
|---|---:|---|---|---|---|
| 18931012-54 | 16 | `g` | `u` | `m'aimee` | *m'aimes* |
| 18931012-54 | 35 | `y` | `v` | `baiuer` | *baiser* |
| 18931015-54 | 30 | `v` | `u` | `baiters` | *baisers* |
| 18931019-54 | 10 | `q` | `r` | `lnnd` | *lond[res]* |
| 18931019-54 | 13 | `n` | `o` | `lais` | *mais* |
| 18931019-54 | 32 | `o` | `v` | `bailer` | *baiser* |

All three closing `bai?er(s)` groups corrupt the same plaintext `s` position,
but they print three different cipher letters (`y`, `v`, `o`). That pattern is
real, but it does not define a stable third row or a recoverable secondary
message; its cause is left open.

## Relationship to `25` and the earlier `5` ads

The five September–October 1894 advertisements in `../25/` use this exact
system. More decisively, they repeat diagnostic ciphertext/plaintext pairs
from `54`, including `yrxg = voud`, `xx = tu`, `syg = que`, `ork = moi`, and
`x'cloh = t'aime`. The later ads also share the truncation `voud` and repeated
*baisers* signoff. This is strong evidence that `54` is an earlier label of
the same correspondents, not merely an independent use of a common Caesar row.

Two source-solved advertisements labelled `5` on 3 and 12 October 1891 use a
simple one-step Caesar cipher but have the same unusually close wording:
*T'aime plus que jamais. A toi tous mes baisers* and *T'aime. Voudr[ais]
donner tous les baisers q[ue] j[e] t'env[oie]*. They are contextual predecessors
only and are neither counted nor required to derive the `54` solution.

## Reproduction

```sh
python3 workbench/54/solve_54.py
```

The verifier asserts source eligibility, re-hashes all three images, checks
glyph coverage and the two excluded 1900 collisions, reproduces every
mechanical plaintext character, and pins all six residual cipher cells.
