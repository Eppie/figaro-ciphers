# Le Figaro cipher advertisements — decipherments

Original decipherments of encrypted personal advertisements (*petites annonces
chiffrées*) published in *Le Figaro* between 1875 and 1900, working from the
advertisements catalogued as **unsolved** in Didier Müller's database.

## Source and attribution

The clippings and record metadata come from Didier Müller's database of
Figaro cryptograms:

- Database: <https://www.apprendre-en-ligne.net/crypto/Figaro/>
- Background paper: [*The Encrypted Personal Advertisements of Le Figaro*
  (HistoCrypt 2024)](https://www.apprendre-en-ligne.net/auteur/articles/HistoCrypt_2024.pdf)

That database is the canonical public record: solutions produced by this
project are contributed to it, and it credits each decipherment. This
repository holds the full technical work product — exact systems,
transcriptions, readings, translations, and verification scripts.

## Layout

- `workbench/<family>/` — one directory per cipher family:
  - `README.md`: the exact recovered system, eligibility and source-control
    notes, per-advertisement readings with translations of the French;
  - `transcription.tsv`: image-checked diplomatic ciphertext, one row per
    advertisement (`record_id` ↹ `ciphertext`);
  - `solve_<family>.py`: deterministic verifier and decipherer — the
    canonical artifact;
  - `source-sha256.txt`: SHA-256 digest of each source clipping JPEG;
  - `ocr/`: Tesseract locating aids, never authoritative.
- `corpus/` — diplomatic ciphertext transcriptions of the source-unsolved
  advertisements no dossier covers, with a glyph-confidence notation and
  tiered two-pass verification (see `corpus/README.md`).
- `sources/` — external research sources: redistributed when rights are
  certain, otherwise catalogued by exact item, source URL, and SHA-256.
- `download_figaro_archive.py` — mirrors the clippings and record metadata
  from the source database into `archive/` (not committed here; see below).

`workbench/README.md` is the overview of results: the project definition of
a solved advertisement and a one-paragraph summary of every family.

## Reproducing the results

```sh
# 1. Fetch the source archive (clipping JPEGs, records.jsonl, checksums)
python3 download_figaro_archive.py

# 2. Run any family's verifier
python3 workbench/<family>/solve_<family>.py
```

Each `solve_<family>.py` is self-checking: it loads `archive/records.jsonl`
and asserts every included record was catalogued as unsolved at the source,
re-hashes each clipping JPEG against `source-sha256.txt`, asserts the
recovered key covers every cipher glyph observed in the family, verifies
image-checked probes or plaintext anchors, and then prints the readings. It
exits non-zero if any of that stops holding.

## Images and external reference works

Clipping images are **not** redistributed in this repository; the download
script fetches them from the source database, and every dossier pins the
exact bytes it was solved against by SHA-256.

External reference material (period codebooks, dictionaries, treatises) is
included only where redistribution rights are clear. Everything else is
identified precisely — exact edition, source URL, and SHA-256 of the
consulted files — so a reader can fetch and verify the same sources. A few
dossiers reference locally retained scans of period codebooks and
dictionaries; those scans are catalogued in `sources/README.md` rather than
redistributed.

## Notation

Readings follow the conventions Didier Müller publishes verbatim:

- `[...]` encloses letters or words the decipherer supplied — expanded
  abbreviations and elided words (`bais[ers]`, `viens [à] Paris`);
- `(x)` corrects an enciphering or printing error: the word is written in its
  correct form with the corrected letter parenthesised (`a(m)itiés` for a
  cipher that yields `anitiés`);
- `?...?` encloses an incomprehensible word or passage — unresolved private
  shorthand, damaged print, or an undecipherable run;
- `<...>` in `transcription.tsv` marks literal printed material excluded from
  substitution (initials such as `<J.H>`).

Transcriptions are diplomatic: they record what is printed, including the
correspondents' enciphering slips, which are preserved rather than silently
regularized.

## Licensing

- Code (`*.py`): [MIT](LICENSE).
- Prose, transcriptions, readings, and translations:
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- The newspaper clippings and the upstream database remain with their
  sources and are not part of this repository.
