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

`[...]` and `(x)` are **not** used here. The dossiers already use them for
readings — secure expansion and wrong-deciphered-glyph — and reusing them at
the transcription layer would collide.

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

Verification is tiered. Pass A transcribes and reports `charset`; anything
below grade A, plus digit/mixed ciphertext of at least twenty glyphs, gets an
independent pass B because a wrong digit in a codebook ad has no internal
redundancy to expose it. Clean short ads take a single pass plus a 10% random
audit.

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
python3 corpus/crop.py archive/1893/18930514-R.jpg --x0 0.4 --x1 0.6 --scale 6
python3 corpus/crop.py archive/1893/18930514-R.jpg --tiles 5
python3 corpus/write_pass.py --record 18870612-MIG --pass a --grade A \
    --notes '...' --ciphertext '<Reçu let. Merci,> 111. <Bientôt> 5.'
```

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
