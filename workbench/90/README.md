# “90” series (1886): shared page-coordinate system, exact source pending

Status: **unsolved; not counted**. The numeric portion uses the
same vocabulary as “77”, but the exact printed edition and cell-counting rule
remain unidentified.

## Eligible corpus

There are 14 source-unsolved advertisements:

- twelve numeric records from 13 July through 1 November 1886;
- two abbreviation-only records, 4 November and 31 December;
- the source-solved 23 December record is explicitly excluded from the
  working corpus and all counts.

The numeric records contain 132 tokens and 106 distinct groups. Normalizing a
four-digit token by left-padding zero gives a tentative `PPP:LL` address; all
observed `LL` values lie between `01` and `42`.

## Exact link to “77”

The eleven shared full groups are:

```text
01026 02133 02518 03019 13720 23029 26722 27523 43802 49126 70119
```

This exact intersection establishes a common numerical vocabulary. It also
corrects the earlier provisional overlap list, which mixed in non-shared and
uncertain readings.

The canonical 1879 transcriptions under `5225` and `444` add an earlier corpus.
Seventeen of their groups recur in 77 or 90:

```text
01026 02133 05521 07602 13720 14923 22805 38101 38206
41005 42802 49126 50506 63421 67229 69536 70119
```

The repeated `70119` in contexts such as `ma 70119` and `la 70119` makes
`vie` a strong crib; it is still not a verified source lookup.

## What the coordinates mean

The surviving model is an alphabetically arranged French dictionary or
vocabulary in which `PPP` is the printed page and `LL` is a line or entry on
that page. A fifty-wide alphabetical ordinal was tested and rejected, as
were numerous ordinary dictionary and purpose-built codebook editions. The
last pair's exact zero/one-based convention remains unknown.

## Reproduction

```sh
python3 workbench/90/solve_90.py
python3 workbench/90/analyze_shared_codebook.py
```

`solve_90.py` exposes addresses without inserting guessed plaintext.
`analyze_shared_codebook.py` recomputes statistics and intersections and
asserts both the suffix bound and the source-solved exclusion.

The full negative source screen and a bounded continuation plan are in
[`SOURCE-SCREEN.md`](SOURCE-SCREEN.md). Source hashes are retained in
[`source-sha256.txt`](source-sha256.txt).
