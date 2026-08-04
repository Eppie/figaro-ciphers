# VE — September 1887 to January 1890

Status: **all eight source-unsolved VE advertisements solved**.

## Result

VE continues the exact system used by the earlier CH correspondence:
Vigenère subtraction with repeating key `CEAD` on the traditional 25-letter
French alphabet without `w`.

Most separately encrypted runs restart on phase 0 (`C`). Clear French does
not consume key positions. Two damaged settings require explicit bookkeeping:

- on 9 July 1888 the stream restarts at phase 0 between `Royat` and
  `jusqu'au`, although only a word space marks the boundary;
- on 5 January 1890 `beau` uses phase 0, while the following damaged
  `précieux espoir` run begins on phase 1 and contains one dropped cipher
  glyph.

Six wrong printed cells and two dropped cipher glyphs are localized below.
The opening mechanical word `myrfaee` of the first ad remains private or
malformed, but the next 18 letters of that ad and extensive independent runs
in the other seven establish the system exactly.

## Eligibility and source control

The immutable archive contains exactly eight records whose case-sensitive
identifier is `VE`; all eight have initial status `unsolved`:

```text
../../archive/1887/18870912-VE.jpg
../../archive/1887/18871101-VE.jpg
../../archive/1888/18880709-VE.jpg
../../archive/1888/18880727-VE.jpg
../../archive/1888/18880923-VE.jpg
../../archive/1889/18890720-VE.jpg
../../archive/1889/18890808-VE.jpg
../../archive/1890/18900105-VE.jpg
```

`source-sha256.txt` pins every image. The diplomatic `transcription.tsv` was
checked directly against all eight clippings. Angle brackets mark clear
French; the verifier proves that the encrypted segments account for every
letter outside those spans. The separate printed identifier `VE3` is not part
of this dossier.

## Exact system

```text
alphabet: abcdefghijklmnopqrstuvxyz
key:      C E A D  (shifts +2, +4, +0, +3)
```

For each encrypted letter:

```text
plain_index = (cipher_index - key_index) mod 25
```

Spaces, punctuation, digits and clear spans do not consume a key position.
The no-`w` alphabet is essential: `oirftidl` gives exact *mercredi*, whereas
the ordinary 26-letter alphabet does not.

## Mechanical outputs and readings

Notation follows the source site: `[...]` supplies omitted text, `(x)` gives
the intended letter in place of a malformed cipher cell, and `?...?` retains
an unresolved private passage.

### Monday 12 September 1887

```text
CT  ocricie txetug vevvirdk xesv.
PT  myrfaee quatre resterai sept.
```

> « ?myrfaee? Quatre, resterai sept. »

The first seven-letter word is not repaired speculatively. The remaining
three words decipher exactly.

### Tuesday 1 November 1887

```text
CT  uirdk neyfm shry hhxvev cz coxf.
PT  serai jeudi sept heures au club.
```

> « Serai jeudi, sept heures, au club. »

All 27 cipher letters are exact.

### Monday 9 July 1888

Two phase-0 runs:

```text
uyiv tsydv             -> stis royat
lzstxeu zkrgx emmt.    -> jusquau vingt cimq.
```

> « S(u)is [à] Royat jusqu'au vingt ci(n)q. »

`Royat`, `jusqu'au` and `vingt` are exact. The two parenthesized letters each
replace one adjacent cipher-cell error.

### Friday 27 July 1888

The printed clear French is retained; each cipher run restarts at phase 0:

```text
fmxdqzt iqzg.      -> dixaout foug.
cplu nemdnsu       -> allr lamalou
cztyp.             -> autun.
```

> « Serai [le] dix août [à] Foug. Esp. v. voir mais v. suppl.
> all[e]r [à] Lamalou. Écriv. poste rest., Autun. »

Foug, Lamalou and Autun are exact place names; the missing `e` of *aller* is
an omission in the writer's plaintext draft, not a bad printed cell.

### Sunday 23 September 1888

```text
kgi dosn itirh                 -> ici amon frere
yinlt hu gqzzh cz alzluv.      -> venir du douze au aixhut.
```

> « Auc. lett. de v. Écriv. ici à mon frère vos proj. Tâch. venir du douze
> au (d)ix-hu[i]t. Amitiés. »

The date range is mechanically `aixhut`; one cell should be `d`, and a cipher
`l` for the `i` of *dix-huit* was dropped before the final exact `t`.

### Saturday 20 July 1889

```text
oergk qigxmt    -> mardi miduit
```

> « Reçu lettre ser. Mardi mi(n)uit. J'écris. »

One wrong cipher cell changes the `n` of *minuit* to mechanical `d`.

### Thursday 8 August 1889

```text
oirftidl    -> mercredi
```

> « Ser. Mercredi. Ai écrit poste restante. »

All eight encrypted letters are exact.

### Sunday 5 January 1890

```text
Diay                    -> beau              (phase 0)
usemeyz issqmr          -> qscieux espoir    (phase 1, one key skip)
```

The intended second run re-enciphers exactly as `trhemeyz issqmr`. The
clipping prints `usemeyz issqmr`: the first two cells are adjacent errors and
the following `h`, which enciphers the `é/e`, is absent.

> « Beau (p)(r)[é]cieux espoir — j'écris. »

## Residual audit

Positions are one-based within the named encrypted run and count letters
only.

| Record/run | Position | Printed | Expected | Mechanical | Intended |
|---|---:|---|---|---|---|
| 18880709 / 1 | 2 | `y` | `z` | `stis` | *suis* |
| 18880709 / 2 | 15 | `m` | `n` | `cimq` | *cinq* |
| 18880923 / 2 | 15 | `a` | `d` | `aixhut` | *dix-huit* |
| 18890720 / 1 | 8 | `g` | `q` | `miduit` | *minuit* |
| 18900105 / 2 | 1 | `u` | `t` | `qscieux` | *précieux* |
| 18900105 / 2 | 2 | `s` | `r` | `qscieux` | *précieux* |

Two missing glyphs are modeled separately: `l` before printed position 20 of
the second 18880923 run supplies the `i` in *dix-huit*, and `h` before printed
position 3 of the second 18900105 run supplies the `é/e` in *précieux*.

## Relationship to CH

CH ends in May 1887 and VE begins four months later. The chronology, identical
CEAD/no-`w` system, telegraphic style and repeated destinations establish VE
as a continuation of that correspondence. Two ciphertext links are especially
diagnostic:

```text
VE  cztyp                    -> Autun
CH  ggrlyizdcztyp            -> écrivez à Autun

VE  kgi ... itirh            -> ici ... frère
CH  osnitirhkgi              -> mon frère ici
```

This relationship is corroborating evidence, not a dependency: VE itself has
enough exact continuous French to determine the key and alphabet.

## Reproduction

```sh
python3 workbench/ve/solve_ve.py
```

The verifier asserts eligibility, re-hashes all eight clippings, checks that
the scoped runs cover every encrypted letter, reproduces every mechanical
output, applies only the documented corrections, and verifies both direct CH
links.
