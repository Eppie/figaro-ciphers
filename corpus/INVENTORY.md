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
| Corpus targets with pass A | 854 |
| Corpus targets still awaiting pass A | 0 |
| Pass-A records redundant with workbench coverage | 97 |
| High-priority independent pass B required | 675 |
| High-priority pass B still outstanding | 648 |

The queue is partitioned into **96 non-overlapping batches**;
**0 batches** still contain at least one pass-A target.
The complete record-level inventory is in [`inventory.tsv`](inventory.tsv).

## By year

| Year | Source-unsolved | Workbench-covered | Corpus pass A | Pending pass A |
|---|---|---|---|---|
| 1875 | 16 | 0 | 16 | 0 |
| 1876 | 30 | 1 | 29 | 0 |
| 1877 | 29 | 20 | 9 | 0 |
| 1878 | 28 | 0 | 28 | 0 |
| 1879 | 119 | 54 | 65 | 0 |
| 1880 | 52 | 37 | 15 | 0 |
| 1881 | 53 | 24 | 29 | 0 |
| 1882 | 64 | 27 | 37 | 0 |
| 1883 | 62 | 16 | 46 | 0 |
| 1884 | 96 | 30 | 66 | 0 |
| 1885 | 63 | 21 | 42 | 0 |
| 1886 | 90 | 42 | 48 | 0 |
| 1887 | 81 | 31 | 50 | 0 |
| 1888 | 116 | 42 | 74 | 0 |
| 1889 | 127 | 93 | 34 | 0 |
| 1890 | 48 | 17 | 31 | 0 |
| 1891 | 20 | 3 | 17 | 0 |
| 1892 | 32 | 11 | 21 | 0 |
| 1893 | 82 | 5 | 77 | 0 |
| 1894 | 20 | 10 | 10 | 0 |
| 1895 | 24 | 15 | 9 | 0 |
| 1896 | 114 | 76 | 38 | 0 |
| 1897 | 17 | 6 | 11 | 0 |
| 1898 | 23 | 3 | 20 | 0 |
| 1899 | 25 | 0 | 25 | 0 |
| 1900 | 10 | 3 | 7 | 0 |

## Largest pending labels

| Printed label | Pending pass A |
|---|---|

## State definitions

- `workbench_transcribed`: a dossier already contains a complete, image-checked ciphertext.
- `corpus_pass_a`: eligible standalone target with an initial diplomatic transcription.
- `pending_pass_a`: eligible standalone target with no initial transcription yet.
- Pass B is mandatory after any doubtful pass A and for every ciphertext of at least 20 glyphs, whatever its charset; clean short ads are sampled separately.
- Agents write only disjoint per-record pass files. Shared TSVs and this inventory are rebuilt centrally.
