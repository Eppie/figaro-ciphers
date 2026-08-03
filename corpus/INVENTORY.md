# Source-unsolved transcription inventory

Generated from `archive/records.jsonl`, workbench transcription evidence,
`corpus/batches.json`, and the per-record pass files. Regenerate with:

```console
python3 corpus/plan_batches.py
python3 corpus/inventory.py
```

`source-unsolved` is the archive's initial status. It therefore includes
advertisements that workbench dossiers have since solved but that the
source database still lists as unsolved.

## Current totals

| Measure | Advertisements |
|---|---|
| All archive records | 4056 |
| Source-unsolved records | 1441 |
| Already transcribed completely in workbench dossiers | 587 |
| Assigned to the standalone transcription corpus | 854 |
| Corpus targets with pass A | 638 |
| Corpus targets still awaiting pass A | 216 |
| Pass-A records redundant with workbench coverage | 97 |
| High-priority independent pass B required | 372 |
| High-priority pass B still outstanding | 347 |

The queue is partitioned into **96 non-overlapping batches**;
**30 batches** still contain at least one pass-A target.
The complete record-level inventory is in [`inventory.tsv`](inventory.tsv).

## By year

| Year | Source-unsolved | Workbench-covered | Corpus pass A | Pending pass A |
|---|---|---|---|---|
| 1875 | 16 | 0 | 16 | 0 |
| 1876 | 30 | 1 | 15 | 14 |
| 1877 | 29 | 20 | 1 | 8 |
| 1878 | 28 | 0 | 25 | 3 |
| 1879 | 119 | 54 | 52 | 13 |
| 1880 | 52 | 37 | 11 | 4 |
| 1881 | 53 | 24 | 24 | 5 |
| 1882 | 64 | 27 | 34 | 3 |
| 1883 | 62 | 16 | 36 | 10 |
| 1884 | 96 | 30 | 59 | 7 |
| 1885 | 63 | 21 | 35 | 7 |
| 1886 | 90 | 42 | 42 | 6 |
| 1887 | 81 | 31 | 44 | 6 |
| 1888 | 116 | 42 | 68 | 6 |
| 1889 | 127 | 93 | 24 | 10 |
| 1890 | 48 | 17 | 15 | 16 |
| 1891 | 20 | 3 | 4 | 13 |
| 1892 | 32 | 11 | 16 | 5 |
| 1893 | 82 | 5 | 55 | 22 |
| 1894 | 20 | 10 | 4 | 6 |
| 1895 | 24 | 15 | 2 | 7 |
| 1896 | 114 | 76 | 12 | 26 |
| 1897 | 17 | 6 | 6 | 5 |
| 1898 | 23 | 3 | 15 | 5 |
| 1899 | 25 | 0 | 18 | 7 |
| 1900 | 10 | 3 | 5 | 2 |

## Largest pending labels

| Printed label | Pending pass A |
|---|---|
| [unlabelled] | 20 |
| 1 | 4 |
| 444 | 4 |
| Jaj | 4 |
| 24J | 4 |
| Jean | 4 |
| GA | 4 |
| AVZ | 3 |
| 54 | 3 |
| Lou | 3 |
| b | 3 |
| pella | 3 |
| MA | 3 |
| Chav | 3 |
| P37 | 3 |
| OPQ | 3 |
| ABM | 3 |
| G | 3 |
| 4 | 3 |
| U55 | 2 |
| F | 2 |
| bonjour | 2 |
| JS | 2 |
| ArH | 2 |
| GO | 2 |
| 70-71 | 2 |
| DM | 2 |
| LILI | 2 |
| Mm | 2 |
| Valentin | 2 |

## State definitions

- `workbench_transcribed`: a dossier already contains a complete, image-checked ciphertext.
- `corpus_pass_a`: eligible standalone target with an initial diplomatic transcription.
- `pending_pass_a`: eligible standalone target with no initial transcription yet.
- Pass B is mandatory after any doubtful pass A and for digit/mixed ciphertexts of at least 20 glyphs; clean short ads are sampled separately.
- Agents write only disjoint per-record pass files. Shared TSVs and this inventory are rebuilt centrally.
