# 4747 — three advertisements, November–December 1879

## Result

The three source-unsolved advertisements printed under the label `4747` use a
numbered alphabet on the traditional 25-letter French alphabet, which omits
`w`: each letter is written as its alphabet position **plus two**, so `a`=3,
`b`=4, … `z`=27. The values 1 and 2 are never assigned. The label itself is
enciphered with the same key — `4747` reads **bébé** — and reappears inside
the 1879-12-10 message as a word ("et bébé ?").

No external dictionary or codebook is involved, and every printed cipher
glyph is mapped, so these **three** additional advertisements are solved.

The fourth advertisement under this label, `18791203-4747`, was already
solved by the source database and is out of scope. (This dossier is
disjoint from [`../74/`](../74/): the 1879–1884 ads signed `74`/`47` use the
`2f` letter-substitution key, an entirely different system.)

## Eligibility and source control

- Immutable manifest: `archive/records.jsonl`
- Included records: `18791125-4747`, `18791210-4747`, `18791219-4747` —
  exactly the archive's source-unsolved records with identifier `4747`
- Initial source status: 3/3 `unsolved`
- Excluded: `18791203-4747` (source-solved)
- Image verification: 3/3 SHA-256 matches (`source-sha256.txt`)
- Image-checked diplomatic text: `transcription.tsv`
- Deterministic decoder and audit: `solve_4747.py`
- Retained recovery, with rejected hypotheses: `crack_4747.py`

The source database carries a partial guess for `18791125-4747`
("Ecris. Je suis...."). Its first word is in fact **viens**; *écris* is
`75201121`, printed with those numbers in `18791219-4747`. The recovery path
is in `crack_4747.py`: the `désespoir` number pattern, unique in the Monte
Cristo corpus lexicon, plus the linear-rule test.

## Exact system

```text
number: 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27
plain : a b c d e f g h  i  j  k  l  m  n  o  p  q  r  s  t  u  v  x  y  z
```

Accented letters take their base letter's number (`é` = 7). Starting the
numbering at 3 leaves 1 and 2 unassigned, which is what makes the
concatenated digit runs of `18791219-4747` uniquely parseable: a lone `1` or
`2` is never a letter, and `0` occurs only inside 10 and 20. `solve_4747.py`
asserts parse uniqueness for every run.

The three ads format the same system three ways: `18791125-4747` puts a
point after every number and sets cleartext words openly; `18791210-4747`
space-separates numbers and prints four letters unenciphered;
`18791219-4747` concatenates each word's numbers into a single digit run.

## Readings

| Record | Printed | Reading | Translation |
|---|---|---|---|
| `18791125-4747` | `24. 11. 7. 16. 21. Je suis 8. 17. 23, de 6. 7. 21. 7. 21. 18. 17. 11. 20.` | Viens. Je suis fou, de désespoir. | Come. I am mad, with despair. |
| `18791210-4747` | `17 23 7st23 7t4747? 18 11 22i7. 24 11 7 16 21.` | Où es-tu et bébé ? Pitié. Viens. | Where are you and baby? Have pity. Come. |
| `18791219-4747` | `24716727 722 75201121 510727 5321314223.` | Venez et écris chez Casalta. | Come and write c/o Casalta. |

Notes, all settled against the clippings at zoom:

- `18791125-4747`: the label is set as display-type `4. 7. 4. 7.` spanning
  both text lines; the message breaks after `23,`. "Je suis" and "de" are
  printed in clear.
- `18791210-4747`: label `4747.—`. The lowercase `s`, `t`, `t`, `i` are
  genuine letters, not damaged digits — the `s` matches the cleartext `s` of
  "suis" in `18791125-4747` (an `8` in this face has closed counters), the
  two `t` glyphs match each other with a worn crossbar, and the `i` carries
  a detached dot. They are unenciphered letters inside otherwise enciphered
  words: `7st23` = *e*+`st`+*u* (es-tu), `7t` = *e*+`t` (et), `18 11 22i7.`
  = *p*, *i*, *t*+`i`+*é* (pitié). Word grouping is partly by set-width, not
  meaning: *où* is spaced `17 23` while *pitié* splits `18 11 22i7`.
- `18791219-4747`: the marks between `722` and `75201121` at x≈546 and
  x≈562 are paper noise, not a point. `5321314223` parses uniquely as
  **Casalta**, a Corsican surname, read here as an accommodation address
  ("chez Casalta"); *venez* beside *écris* mixes vous and tu forms as
  printed.

## Reproduction

```sh
python3 workbench/4747/solve_4747.py   # eligibility, hashes, parses, readings
python3 workbench/4747/crack_4747.py   # recovery path and rejected hypotheses
```
