# 234 — four repeated advertisements, November 1883

## Result

All four advertisements identified as `234` in the source archive were
initially unsolved. They repeat the same message under the literal initials
`H.` and `B.` and use a Vigenère/Caesar cycle with key `BCD`: subtract
successive shifts `1, 2, 3`, continuously across the encrypted run. Spaces
and punctuation do not advance the key.

The printed label `234` states the same key in a one-indexed alphabet:
`2=B`, `3=C`, `4=D`. In the leading identifier the small `34` is set as a
superscript beside the large `2`; the closing identifier is printed normally.

No external dictionary or codebook is involved. The system, phase, and one
printing/enciphering correction are exact, so all **four** advertisements are
solved.

## Eligibility and sources

- Immutable manifest: `archive/records.jsonl`
- Included: `18831111-234`, `18831113-234`, `18831115-234`, and
  `18831118-234`
- Initial source status: 4/4 `unsolved`
- Original clippings: `archive/1883/*-234.jpg`
- Source hashes: `source-sha256.txt`
- Image-checked ciphertext and literal frame: `transcription.tsv`
- Deterministic audit and decoder: `solve_234.py`

The first two archived image files depict the same typesetting but retain
distinct manifest hashes. All four current files independently match their
immutable manifest entries.

## Exact system

Using the ordinary 26-letter alphabet:

```text
key letters: B C D B C D B C D ...
shifts:      1 2 3 1 2 3 1 2 3 ...
decipher:    plaintext = ciphertext - shift (mod 26)
```

The key does not restart at word boundaries. For example:

```text
gcpjnof fhtqofg vvrsmkh eqqogu bfufuvf
famille desolee supplie donner adresse
```

A `234` shift interpreted directly as `2,3,4` would fail. The label is
one-indexed alphabet notation for letters `B,C,D`, whose zero-indexed Caesar
offsets are `1,2,3`.

## Correction across the four printings

The first two dates print:

```text
eqgogu -> dodner
```

The final two dates change its third glyph from `g` to `q`:

```text
eqqogu -> donner
```

This contemporary correction is especially strong independent evidence for
both the key and its continuous phase. In the source's conventions the first
two readings should therefore be written `do(n)ner`: the parenthesized `n` is
the intended replacement for the mechanically deciphered `d`.

## Reading and translation

The normalized French message is:

> « Famille désolée supplie [de] donner [votre] adresse. »

English:

> “A distressed family begs you to provide your address.”

The preposition and possessive are omitted in the telegram-like original and
are supplied in square brackets rather than treated as enciphered text.

## Reproduction

Run:

```sh
python3 workbench/234/solve_234.py
```

The program verifies all four source statuses and hashes, reproduces both
literal readings, re-enciphers the corrected plaintext, and proves that key
phase continues through the spaces.
