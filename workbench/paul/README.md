# PAUL — seven advertisements, 1882

## Status

**All seven advertisements are solved.** Every PAUL record was
marked `unsolved` in the immutable source archive. They use one exact
monoalphabetic substitution and require no external dictionary or codebook.
The same alphabet also occurs as phase B of the independently solved `42`
correspondence.

The 30 April clipping is materially damaged: its middle cannot presently be
read as reliable ciphertext. That does not make its *system* uncertain. Its
secure opening (`3r86 8g err8` → `come my room`) and closing (`grp` → `you`)
reproduce the same exact key, and all six surrounding PAUL ads provide long
independent verification.

## Exact system

Ciphertext to plaintext:

```text
0→l  1→b  2→f  3→c  4→d  5→i  6→e  7→a  8→m
a→g  b→p  c→n  d→k  e→r  f→t  g→y  h→w  j→v
l→x  m→h  n→j  p→u  r→o  s→q  t→s
```

Plaintext `z` is not attested. Printed ordinary English and French is
interleaved with cipher in several ads; the solver encloses that material in
angle brackets so it is not deciphered a second time.

Run:

```sh
python3 workbench/paul/solve_paul.py
```

The program verifies all seven against `archive/records.jsonl`, checks every
source image by SHA-256, proves the key from PAUL-only anchors, and prints the
mechanical readings.

## Readings

These normalized readings preserve the correspondents' switches between
English and French. Parentheses mark an evident bad cipher glyph or local
emendation; brackets expand only what the context makes secure.

- **1882-04-28:** “Want you so much. Feel m(y) awkward. Sans toi, [ne]
  sais quoi fair(e) de m(o)i, a(d)iman[t] ma femme bie(n) aimée.”
- **1882-04-30:** “Come my room, trois … you anxiously, my love.” The long
  middle is too degraded to normalize honestly.
- **1882-06-08:** “I do think of our little girl. Tell her how much I love
  you. No news yet of M. M.; hardly seen her.”
- **1882-06-10:** “Bien pense à toi (et) ma vie. Crois m(e), in love.”
- **1882-06-17:** “Back dem[ain] eleven. Irai dim[anche] chalet. Come Monday
  one maison. Long after you, my dearest (w)ife.”
- **1882-12-12:** “Good letter this time. So sorry not be able [to] write.
  Lo(v)e you dearly day and night, my adored wife.”
- **1882-12-17:** “If rideau not open, one come three; may return (only)
  Monday morning. Veux cacher retour. Want you so (m)uch. Loving wife writes
  husband daily.”

The awkwardness in several lines is in the source: these are compressed,
Franglais private notices, not polished prose. The reproducible mechanical
outputs should be preferred whenever a normalized reading appears too smooth.

## Preserved material

- Original clippings: `archive/1882/*-PAUL.jpg`
- Exact source hashes: `source-sha256.txt`
- Locating OCR (not authoritative): `ocr/`
- Image-checked transcription and decoder: `solve_paul.py`

Nothing has been written back into the immutable archive.
