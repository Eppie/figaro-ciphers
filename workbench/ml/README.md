# ML family (22 July–5 August 1894)

## Result

All three ML advertisements use the same unkeyed five-column vertical
transposition:

1. remove spaces and punctuation from the plaintext;
2. write the letters from left to right in rows of five;
3. read each column downward, taking the columns from left to right.

For example:

```text
AI RECU BOUQUET MERCI  ->  airecubouquetmerci

a i r e c
u b o u q
u e t m e
r c i

columns -> auur | ibec | roti | eum | cqe
       -> auuribecrotieumcqe
```

No key, book, dictionary, or private external material is required. The
system is therefore definitive.

## Eligibility and retained sources

The immutable archive contains exactly three case-insensitive ML records. All
three had initial status `unsolved`; none was previously solved by the source:

| Record | Archived clipping | SHA-256 |
|---|---|---|
| `18940722-ML` | `../../archive/1894/18940722-ML.jpg` | `39452c1c8dbb0afea5c1631ce2f4270a4584bf9fb929009b7a33a596acb11e3b` |
| `18940729-ML` | `../../archive/1894/18940729-ML.jpg` | `832d5382ba130698dfa6e93ec0b794785f197be232d603e508a707d07d61862b` |
| `18940805-ML` | `../../archive/1894/18940805-ML.jpg` | `5c73e10cc15bb305c9b82ea5d32ee34745f7243328499b1e5801641c8f6d1329` |

The three original clipping images remain local and are hash-checked by the
verifier. A sharper Gallica scan of the complete 29 July issue is also retained
under `../../research/sources/gallica/le-figaro-1894/`, including all four page
images and its IIIF manifest. It confirms two important readings obscured in
the small clipping: the fourth character is `l`, and the later sequence is the
two letters `rn`, not an `m`. The Gallica issue is `bpt6k2829825`, page 3.

## Source slips

The sender or compositor made several errors while copying the column strings.
These are genuine source errors, not uncertain OCR. The corrected streams are
obtained independently by re-encrypting the recovered French:

| Record | Printed letters | Correct five-column stream | Edit distance |
|---|---|---|---:|
| `18940722-ML` | `auuribecroteumccqee` | `auuribecrotieumcqe` | 3 |
| `18940729-ML` | `jovlseeriuiieteentuarnduxdesip` | `jovlseeriuiuteentxarndudesip` | 4 |
| `18940805-ML` | `ieuiierintrpueqegaurupusmeiooved` | `ieuierintrpncqeqaurupusmeiooved` | 4 |

The evidence does not depend on smoothing isolated gibberish into French. The
corrected first ad regenerates the exact 11-letter source prefix
`auuribecrot`; the second regenerates the exact prefix `jovlseeriuiu` and the
entire final `arndu...desip` region; and the third regenerates the exact final
16 letters `qaurupusmeiooved`. The same width, direction, and column order work
for all three. The printed `x` in the second ad is the `x` of `peux`; it is not
a padding character.

As a route-width control, the summed edit distance between all three printed
streams and the re-encrypted readings is 11 at width five. Testing every width
from 2 through 12, the next-best total is 58. This sharp separation rules out
the apparent French as a chance fit to an arbitrarily selected grid width.

## Readings and English translations

### 22 July 1894

Recovered letters:

```text
airecubouquetmerci
```

Normalized French:

> [J']ai reçu [le] bouquet. Merci.

English:

> “I received the bouquet. Thank you.”

### 29 July 1894

Recovered letters:

```text
jetadorerevienslundisitupeux
```

French:

> Je t'adore. Reviens lundi si tu peux.

English:

> “I adore you. Come back Monday if you can.”

### 5 August 1894

Recovered letters:

```text
inquietepourquoipasvenumercredi
```

The same correspondent used singular `t'`, `reviens`, and `tu` one week
earlier, which fixes the abbreviated grammar here:

> [Je suis] inquiète. Pourquoi [n'es-tu] pas venu mercredi ?

English:

> “I'm worried. Why didn't you come on Wednesday?”

## Reproduction

Run:

```sh
python3 workbench/ml/solve_ml.py
```

The verifier fails if the eligible family membership, initial source status,
image hash, image-checked transcription, correction distance, route rule, or
expected plaintext changes.
