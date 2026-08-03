# Transcription corpus

Diplomatic ciphertext transcriptions of every *Le Figaro* advertisement the
archive lists as **unsolved** and that no workbench dossier has already
transcribed in full. This is a transcription layer, not a cryptanalysis
dossier: it records what is printed, never what it might mean.

It sits beside `workbench/` rather than inside it because `workbench/`
subdirectories are one-per-cipher-family dossiers, and a corpus is not a
cipher family.

## Scope

Regenerate the target list and work partition at any time:

```sh
python3 corpus/plan_batches.py     # writes corpus/batches.json
python3 corpus/inventory.py        # writes the detailed TSV and summary
```

The archive lists **1441 source-unsolved advertisements**. Records with a
complete transcription in a workbench dossier are excluded from the queue;
the rest partition into batches of at most 14. See
[`INVENTORY.md`](INVENTORY.md) for the live summary and
[`inventory.tsv`](inventory.tsv) for all 1441 record-level states.

Targets are grouped by printed label where a label has five or more ads;
unlabelled ads group by year,
and small families pool into mixed per-year batches with same-label ads kept
adjacent.

`yves` and `r_18760810` are treated as untranscribed on purpose. They store
only short verification probes and four check fragments respectively, not a
complete reading of any advertisement.

## The one rule that matters

**Transcribe, do not decipher.** Record the glyphs that are printed. Never
normalize a glyph because it would make the plaintext work, never expand an
abbreviation, never repair a suspected enciphering slip. If a glyph is
doubtful, mark it doubtful — that is what the notation is for. A silently
"corrected" ciphertext is worse than no transcription, because it looks
trustworthy while making the underlying cipher unrecoverable.

Two hazards seen in calibration:

- **Bleed-through.** Print from the reverse of the sheet shows through as
  faint mirrored text (clearly visible in `1875/18750103-J.jpg`). Ignore it.
- **Adjacent columns.** Clippings often include fragments of neighbouring
  advertisements at the edges. Transcribe only the labelled advertisement.

## Notation

| Token | Meaning |
|---|---|
| `a` | confident glyph |
| `a?` | uncertain; `a` is the best reading |
| `?` | confidently printed question-mark punctuation when it stands alone |
| `<?>` | confidently printed question mark attached to the preceding glyph |
| `{a\|o}` | genuinely ambiguous between the listed candidates |
| `#` | illegible single glyph, position certain |
| `…` | damaged or illegible run, length unknown |
| `<Je>` | printed plaintext, not part of the cipher |
| `¶` | printed line break |

`<…>` is Didier Müller's own convention and means here exactly what it means in
a dossier `transcription.tsv`: printed material excluded from substitution. The
rest are this layer's extensions, for recording how confident the reading of a
printed glyph is — something his reading notation has no way to express.

The dossier *reading* conventions `[...]`, `(x)` and `?...?` mean supplied text,
a corrected glyph, and an incomprehensible passage. All three are claims about
plaintext. None of them may appear in a transcription: at this layer there is
no plaintext to supply, correct, or fail to understand.

The printed **label** — the bold word or initial that names the addressee, and
any signature — is not part of the ciphertext. It is already in the
`identifier` column; record anything unusual about it in `notes`. TSV rows are
single-line, so `¶` carries the printed line structure instead of a newline.

Separators are preserved exactly as printed. In `1893/18930514-R.jpg` both
`.` and `,` occur and both may be significant, and `!` must not be silently
normalized to `1` or `l`. A standalone printed `?` is punctuation; when the
printed mark is attached directly to a preceding glyph, use `<?>` so it cannot
be confused with the uncertainty token `a?`. Spacing is preserved even where
it cuts through words.

## Conventions

Where two independent passes over the same clipping have disagreed, the cause
has usually not been eyesight — it has been an unwritten convention that two
transcribers settled differently. These are the settlements. `write_pass.py`
rejects or warns on the ones that can be checked mechanically.

**A `<literal>` span holds printed words and nothing else.** Never let cipher
glyphs fall inside one. Running a span on through a numeral because the
sentence continues hides real ciphertext: it stops counting as ciphertext, and
the advertisement then looks shorter and cleaner than it is. Close the span,
record the glyphs, reopen it. Digits that are genuinely part of the printed
message (`<env. 1000 b. à t.>`) do stay inside.

**Punctuation printed inside the literal material stays inside the span**, as
in the dossiers' own `<Tu m'oub.—>`. Spell the French exactly as printed:
`cœur`, not `coeur`; keep the spacing as set, even where it looks wrong.

**`¶` always sits outside a span.** A line break is structure, not printed
words, so close the span, place `¶`, and reopen it.

**Spacing between a span and adjacent ciphertext is transcribed as printed.**
If the print sets a space there, write one outside the span.

**A leading numeral or drop initial stays in the ciphertext**, with a note
saying it is display-size and where it sits. On an unlabelled advertisement it
may be the label rather than cipher, and that cannot be settled from the
clipping — but a glyph kept with a note is recoverable either way, and a glyph
silently dropped is gone.

**A rule or em dash closing the advertisement is not transcribed.** It
separates one advertisement from the next; it is not part of either.

**`1`/`l`/`!` and `0`/`O`/`o` are decided by measurement, never by sense.**
These founts set them confusably, and they are the commonest genuine misreading.
Find an unambiguous exemplar of each candidate elsewhere in the same clipping
and compare height, width and stroke. If the print still will not settle it,
write `{1|l}`. Never resolve one because it would make the plaintext work —
that is deciphering, and it is how a cipher becomes unrecoverable.

## Grades

Self-assessed by the transcriber, per advertisement:

- **A** — every glyph confident; no attached uncertainty marker, `#`, `…` or
  `{}` present (a standalone printed `?` is ordinary punctuation)
- **B** — some uncertain glyphs, but every position is known
- **C** — one or more illegible runs; the transcription is incomplete
- **D** — unusable: too degraded, not a cipher, or wrongly scoped

## Agreement

`agreement` is independent of `grade`. Grade is what one transcriber believed;
agreement is what independent passes actually produced.

- `exact` — two independent passes agreed character for character
- `resolved` — passes disagreed; an adjudicator settled it against the image
- `contested` — disagreement survived adjudication; ambiguity is in the text
- `single` — one pass only (clean alphabetic ads not selected for audit)

Verification is tiered, and the tier is computed from the pass-A file by
`needs_second_pass()` in `notation.py` — not from anything a transcriber
reports about its own work. Anything below grade A gets an independent pass B,
as does any ciphertext of at least twenty glyphs whatever its charset. Clean
short advertisements take a single pass plus a sampled audit.

The threshold is length because length is what the evidence supports. Over the
records keyed twice so far, passes disagreed about 40% of the time at twenty
glyphs or more — for digits, latin and mixed alike — and about 7% of the time
below it. Self-assessed grade predicted nothing: almost every divergent pair
was graded A by both transcribers. Grade therefore only ever adds a second
pass, never withholds one.

List what a batch is owed with `python3 corpus/batch.py <id> --needs-b`.

## Layout

Agents never write a shared file — one JSON per record per pass, so parallel
batches cannot conflict. The TSVs are built artifacts.

```
corpus/
  batches.json                  work partition (generated)
  passes/1893/18930514-R.a.json     pass A
          1893/18930514-R.b.json    pass B, independent
          1893/18930514-R.adj.json  adjudication, only when A and B differ
  transcriptions/1893.tsv       built: one row per advertisement
```

Pass file:

```json
{
  "record_id": "18930514-R",
  "pass": "a",
  "image_sha256": "<sha256 of the jpeg actually read>",
  "ciphertext": "1 7976 . 8?405 . 4202 ! …",
  "grade": "B",
  "charset": "digits",
  "notes": "ink speck over the second glyph of group 2"
}
```

`charset` is one of `digits`, `latin`, `mixed`, `other`, and drives the
verification tiering.

## Commands

Transcribing — use these rather than hand-rolling scripts or writing the JSON
by hand. Doing it by hand is where every routine failure came from.

```sh
python3 corpus/batch.py b039 --tsv --todo        # work list, no comment lines
python3 corpus/batch.py b039 --needs-b           # records owed a second pass
python3 corpus/crop.py archive/1893/18930514-R.jpg --fit          # start here
python3 corpus/crop.py archive/1893/18930514-R.jpg --x0 0.4 --x1 0.6 --scale 6
python3 corpus/write_pass.py --record 18870612-MIG --pass a --grade A \
    --notes '...' --ciphertext '<Reçu let. Merci,> 111. <Bientôt> 5.'
```

`crop.py --fit` is the right first look at any clipping. These advertisements
are wide, short strips, so read at native size most of the image is margin and
the glyphs stay small. `--fit` splits the strip on its printed lines, cuts each
line into pieces, stacks them in reading order, normalizes contrast and
sharpens, and enlarges the result to fill the image budget — typically three to
five times the apparent size of the raw strip, in a single image rather than
one per tile. Consecutive panels overlap slightly, so a glyph on a cut is whole
in one of them; transcribe it once. Use the `--x0/--x1` form afterwards to zoom
a glyph that is still doubtful.

`write_pass.py` derives `image_sha256` from the archive, computes `charset`,
picks the destination path from the record's date, validates the notation, and
refuses to write anything that would fail verification — including a record
that is source-solved, a grade more confident than the notation supports, or
an overwrite without `--force`. It prints back `charset` and `cipher_glyphs`;
report those values rather than estimating them. Omit `--ciphertext` to pipe
the reading on stdin when shell quoting would be awkward.

Maintenance:

```sh
python3 corpus/plan_batches.py     # regenerate targets and batches
python3 corpus/inventory.py        # regenerate inventory.tsv and INVENTORY.md
python3 corpus/build_corpus.py     # merge passes -> transcriptions/*.tsv
python3 corpus/verify_corpus.py    # whole corpus
python3 corpus/verify_corpus.py --mine 1887      # one year
python3 corpus/verify_corpus.py --record 18870612-MIG
```

`verify_corpus.py` enforces that every transcribed record is `unsolved` in
`archive/records.jsonl`, that each pass hashed the image it claims to have
read, that the notation parses, and that `grade` and `charset` are consistent
with the text. It **collects every problem and reports them together** rather
than aborting on the first: many transcribers run concurrently, and a hard
abort lets one agent's mistake mask everyone else's. A complaint about a
record that is not yours is not yours to fix — never edit another agent's
pass file.
