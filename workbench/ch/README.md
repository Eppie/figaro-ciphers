# CH series — November 1882 to May 1887

Status: **40 of 41 advertisements solved;
one remains unresolved**. All 41 CH records were marked `unsolved` in the
source archive before this work. The unresolved 11 November 1882 clipping is
preserved and tested.

## Eligibility and preservation

`solve_ch.py` checks its 41 dates against the complete set of source-`unsolved`
CH records in `../../archive/records.jsonl` every time it runs.
`source-sha256.txt` records all 41 archived image digests; all verify.
`ocr/` contains 41 Tesseract locating aids, not authoritative transcriptions.
Ciphertexts in the solver were checked against the source images.

The general-French tetragram data used during key discovery was downloaded
from Pierre Hyvernat's Université Savoie Mont Blanc cryptology course:

```text
https://pierre-hyvernat.apps.math.cnrs.fr/data/Enseignement/2425/info002/TP0/4-grams-francais-ALPHA.save.zip
```

A public-domain French text, Balzac's *Eugénie Grandet* (Project Gutenberg
ebook 11049), was retained only for unsuccessful dictionary-key screening of
the anomalous first clipping. `reference-sha256.txt` fixes both local
reference copies. No plaintext from a previously solved Figaro advertisement
was consulted or used as a language model, crib, or verifier.

Run:

```sh
python3 workbench/ch/solve_ch.py
```

## Exact system

The operative system is Vigenère subtraction with repeating key:

```text
CEAD
```

It uses the traditional 25-letter French alphabet with `w` omitted:

```text
abcdefghijklmnopqrstuvxyz
```

For each encrypted letter:

```text
plain_index = (cipher_index - key_index) mod 25
```

Spaces, punctuation, and digits are left unchanged and do not consume a key
position. Most encrypted passages begin on phase 0 (`C`), but several resume
at another cyclic phase after cleartext or an apparent dropped glyph. The
starting phase is recorded explicitly for every passage in `solve_ch.py`.
These rotations do not introduce additional keys: `CEAD`, `EADC`, `ADCE`, and
`DCEA` are the four phases of the same periodic key.

## Independent exact checks

The key and 25-letter alphabet reproduce many passages exactly, across the
full chronology:

```text
Yeivrerxk          → vais parti
Yingtidlpiui       → vendredi neuf
Sziqbi             → quinze
ggrlyizdxglyd      → écrivez au club
qigk xoohirlps     → midi Solférino       (starting phase 1)
gqbucxsh vsuv fiua → embrasse tous deux
osnitirh           → mon frère
kgi ogsncg         → ici le onze
yingtidl            → vendredi
```

The omitted-`w` alphabet is essential. A 26-letter alphabet gives rough
near-French such as `wendredi` and `dmbrztse`; the historical 25-letter
alphabet gives exact `vendredi` and `embrasse`.

The 31 March 1884 ciphertext is damaged or contains private shorthand at its
opening, but phase 3 gives the exact terminal `pour moi`. Together with its
date, identifier, and matching cyclic system, that is sufficient to establish
the operative cipher even though the complete plaintext is not recoverable.

## Reading notes

The writers mix clear and encrypted French, omit letters, abbreviate heavily,
and sometimes make genuine enciphering errors. Damaged or omitted printed
glyphs can shift the Vigenère phase. The solver therefore emits literal
mechanical output rather than silently rewriting it. Especially clear
passages include:

```text
1884-04-10  ... le témoignage ...
1884-07-03  ici je vais dix et vendredi
1884-09-25  forme lettre de pauvre ... rue François ... en Lorraine
1884-12-22  tout arrangé par Schmitz ... fausse interprétation ...
1885-01-02  je vous embrasse tous deux
1885-02-07  désolé de vous savoir souffrante ... à tous deux
1885-05-06  samedi rue Balzac — embrasse tous deux
1885-07-22  le trente et après au club, je t'aime
1885-11-21  serai à P. du vingt-deux au vingt-sept
1885-12-26  pour Londres, serai ici le huit, écr[ivez] club
1886-06-29  tâchez éviter sans refuser
1887-05-06  mal disposé
```

The last reading is confirmed by re-encipherment: `maldispose` gives
`oelgkxprui`; the clipping prints `oelgkxpui`, with one dropped `r`.

## Unresolved clipping

The 11 November 1882 ciphertext is:

```text
Xgrdmkclnquurgegzfiaxgpx
```

None of the four CEAD phases produces a coherent continuous reading. Phase 3
begins `tend...`, which fits the surrounding sentimental cleartext, but four
letters are not definitive evidence. Vigenère keys of length four, dictionary
keywords, Beaufort/variant-Beaufort readings, and the CEAD Playfair square
were also screened without a reproducible solution. This individual ad
therefore remains unsolved and contributes zero.
