# F. 5. — 10 September 1880

Status: **investigated, not solved**.

## Why this is a new-class candidate

The source has exactly one case-sensitive `F5` record. It is initially
`unsolved`, and both source solution fields are empty. The short text has
ordinary-looking word boundaries but an anomalous concentration of accented
vowels and syllable-like fragments. It does not resemble the Caesar,
monoalphabetic, homophonic, numerical, polyalphabetic, transposition,
dictionary, or fixed-insertion examples in the archived Figaro systems
catalogue.

The image-checked diplomatic reading is:

```text
F. 5. — Allév’onpômi? gifvensivolümibinamé.
```

The tiny scan makes the apostrophe after `Allév` and the accents in `pô`,
`lü`, and final `mé` the least secure glyphs. They are therefore preserved as
image readings, not treated as cryptographic symbols whose identity is already
certain. The original is `../../archive/1880/18800910-F5.jpg`; its digest is
pinned in `source-sha256.txt`.

## Tests performed

No reproducible reading was obtained from:

- all 26 Caesar shifts, Atbash, or obvious identifier-derived Vigenère keys;
- optimized periodic Caesar/Vigenère-style shifts for periods 1–12;
- ordinary monoalphabetic substitution searches;
- odd/even extraction, adjacent-pair swapping, rail-fence, and exhaustive
  short rectangular column orders;
- treating vowel versus consonant as a Bacon-style binary stream, under every
  phase and polarity;
- vowel-only base-five grouping;
- the ordinary *javanais* or *langue de feu* model, because there is no fixed
  parasite syllable that can be removed throughout the text.

The date and the forms `gif`, `giv`, `vol`, and `bin` made early Volapük worth
checking: Schleyer's language appeared at almost exactly this time and uses
the letters `ä`, `ö`, and `ü`. The exact strings do not occur in the
searchable 1880 Schleyer grammar, however, and the full ad is not grammatical
literal Volapük. A retained 1889 Volapük dictionary was used only as a second
language-identification screen, not as a proposed key; see
`../../research/sources/f5-candidates/volapuk-dictionary/`.

## Current conclusion

F. 5. remains one of the strongest candidates for a construction outside the
documented Figaro families: perhaps a private syllabic/phonetic transform, a
null or letter-selection scheme, or a keyed digraphic cipher. With only 31
letters and no parallel message, stochastic searches can manufacture
French-looking fragments without determining a unique system. No such output
is accepted here.

Run `python3 workbench/f5_18800910/analyze_f5.py` to verify source eligibility,
the image digest, and the deterministic screening transforms preserved in the
dossier.
