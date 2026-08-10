# “77” series (1886): page-coordinate system, exact source pending

Status: **unsolved; not counted**. All eight advertisements are
source-unsolved, but no codebook cell has yet been verified against the
printed source required to decode it.

## What is established

After left-padding four-digit groups with zero, every one of the 90 numeric
tokens has the form `PPP:LL`:

- 74 distinct groups and 68 distinct `PPP` values;
- `LL` is always between `02` and `42`;
- the largest observed `PPP` is `701`;
- eleven full groups recur exactly in the contemporaneous “90” series.

The best surviving interpretation is **printed page plus line/entry** in an
alphabetically arranged French dictionary or vocabulary. For example,
`1026` is displayed as `010:26`. This is a structural inference, not yet a
decoded word. Neither the exact book nor the zero/one-based counting rule for
`LL` is known.

## Contextual cribs (not recovered cells)

These readings make good source-screening targets, but none may be called an
exact lookup until it appears at the required printed coordinate:

| Group | Likely reading | Context |
|---|---|---|
| `01026` | `adorer` | repeated `je vous …` |
| `01310` | `affliger` | `je m'…` |
| `01524` | `aimer` | `si vous m'…`; `je vous …` |
| `06934` | `chéri, -ie` | `ma …` |
| `49609` | `pensée` | `jamais ma …` |
| `55613` | `quitter` | `… ne vous …` |
| `70119` | `vie` | `ma …`, also repeated in 90 and 5225 |

Thus the tempting readings “Je vous adore, ma chérie” and “Jamais ma pensée
ne vous quitte” remain cribs, not completed decryptions.

## Links to the larger corpus

The exact 77/90 intersection is:

```text
01026 02133 02518 03019 13720 23029 26722 27523 43802 49126 70119
```

The 1879 identifiers `5225` and `444` contain another 17 groups also found in
77 or 90. This establishes an antecedent use of the same numerical vocabulary
seven years earlier and materially enlarges the source-search corpus.

## Reproduction

```sh
python3 workbench/77/solve_77.py
python3 workbench/90/analyze_shared_codebook.py
```

The first command prints contextual guesses with a question mark and all
other cells as literal `{PPP:LL}` addresses. The second recomputes the exact
overlaps from the 77/90 scripts and canonical 1879 corpus transcription.

Candidate editions and prioritized next steps are recorded in
[`../90/SOURCE-SCREEN.md`](../90/SOURCE-SCREEN.md).

## Source clippings

| Date | Source | SHA-256 |
|---|---|---|
| 1886-08-14 | `../../archive/1886/18860814-77.jpg` | `d7f433547dbf8b15ad0669ac480329808965d05253362883d65c58731f0e3797` |
| 1886-08-15 | `../../archive/1886/18860815-77.jpg` | `1703f79fcd2db6ab7fbf15597f07f0c957945330fc62791286f2f4565f389828` |
| 1886-08-28 | `../../archive/1886/18860828-77.jpg` | `a224a3c6ef2aed52d5480a824b224f672048b66141a7edda7814cc98e26d3324` |
| 1886-09-01 | `../../archive/1886/18860901-77.jpg` | `7ec8f32750caadbd1d14080b2ea10cd5f35ea55cd35f4066e0b634160c1bbc25` |
| 1886-09-03 | `../../archive/1886/18860903-77.jpg` | `62b57a6c441db27e69344a96ce55edc7bd110c6c2fdaf56d21367a662f634315` |
| 1886-09-07 | `../../archive/1886/18860907-77.jpg` | `390d972341254f1f8ab47c6cc409e5f27aec12191f5613e7180d8994eede9cbe` |
| 1886-09-10 | `../../archive/1886/18860910-77.jpg` | `463feb3a57dcf4337bfd46c130b4355da2b2b3106c23a00ac473f27e3f8707a7` |
| 1886-09-17 | `../../archive/1886/18860917-77.jpg` | `beac2f405650e7e8f1f5889fef2c4190f9aba38d3d805c6470ff40b7dd780d33` |

OCR was used only to screen candidate books. Newspaper readings and decisive
digits were checked against the clipping images.
