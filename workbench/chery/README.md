# CHERY family (October–November 1889)

## Result

Both CHERY advertisements use the same exact numerical Caesar alphabet.  The
numbers `1–25` index the traditional 25-letter French alphabet (ordinary
alphabet without `w`), and decryption advances fourteen positions.  Letters
printed as letters are already in clear and are copied unchanged.

```text
cipher number:  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25
plain letter:   O  P  Q  R  S  T  U  V  X  Y  Z  A  B  C  D  E  F  G  H  I  J  K  L  M  N
```

Equivalently, the deciphering alphabet is
`OPQRSTUVXYZABCDEFGHIJKLMN`.  No dictionary, private table, or external
edition is required.  The system is therefore definitive.

## Eligibility and retained sources

The immutable `archive/records.jsonl` contains exactly two CHERY records, and
both have initial status `unsolved`:

| Record | Source image | SHA-256 |
|---|---|---|
| `18891019-CHERY` | `../../archive/1889/18891019-CHERY.jpg` | `5e5e57907fe603e5bb042b937dd2d5e045870ea1965a55de995510dce6b603ac` |
| `18891108-CHERY` | `../../archive/1889/18891108-CHERY.jpg` | `c5ec82343417b2bf8646357ad56889beaee28d83cdb7215ed463b63f93bcf531` |

The original clipping images remain in the local archive.  Their manual,
image-checked transcriptions are in `transcription.tsv`; OCR was used only as
a locating aid and is not evidence.  `solve_chery.py` checks eligibility,
image hashes, the full arithmetic table, and both mechanical readings.

## Evidence

The first ad supplies several exact anchors:

```text
5.7.20.5                 -> SUIS
R.1m16                   -> ROME
25.1.7.8e23l16.5         -> NOUVELLES
16.14,4.20.5             -> ECRIS
2.16,25.5.16e            -> PENSEE
17.16.24m16              -> FEMME
```

The second independently continues the same table, including the long run
that was evidently intended as `IDOLATRANT`.  Nineteen distinct numerical
values occur across the pair;
every one follows the same rotation, on both sides of its wrap.  The clear
lowercase letters (`a`, `e`, `f`, `l`, `m`, `t`) behave uniformly as literal
plaintext.

Colons and spaces are inconsistent word dividers, and dots or occasional
commas divide numerical symbols.  The token stream records the decipherable
grouping rather than pretending that this typography is grammatical
punctuation.

## 19 October 1889

Mechanical output:

```text
SUIS ROME DESIRE NOUVELLES ECRIS AMIE PENSEE A TOI SEULE FEMME ADOREE
```

Cautious reading in the project conventions:

> Suis [à] Rome. Désire nouvelles. Écris. Amie, pensée à toi seule,
> femme adorée.

English:

> “I am in Rome. I want news. Write. My love, my thoughts are for you
> alone, adored woman.”

## 8 November 1889

Mechanical output:

```text
TAQ LETTREE J AFFOLE MAIS JE NE PEUX T AIME RDAVANTAGE ME RETROVERAS
T IDOLATRANV NE DOUTE PAS DE MOI T ADORE
```

Cautious reading in the project conventions:

> Ta lettre. J'affole, mais je ne peux t'aimer davantage ; me
> retro[u]veras t'idolâtran(t). Ne doute pas de moi. [Je] t'adore.

The print mechanically gives an extra `3→q` after *ta*, an extra `e` in
*lettre*, an extra `r` before *davantage*, *retroveras* without the `u`, and
final `8→v` where *idolâtrant* requires `6→t`.
The intervening `21→j` is crisp in the image, so it must not be silently
changed to `24→m`: the terse text really reads `J'affole`.  These are localized
copying, enciphering, or telegraphic-language problems; none requires an
exception to the cipher table.

English:

> “Your letter. I'm frantic, but I cannot love you any more; you will find
> me again idolizing you. Do not doubt me. I adore you.”

## Reproduction

Run:

```sh
python3 workbench/chery/solve_chery.py
```

The verifier refuses to count either record if its archived eligibility or
source-image hash changes.
