# “90” series (1886): exact codebook edition pending

Status: **unsolved**. The numeric groups are
coordinates in the same alphabetically ordered French dictionary/codebook
used by the contemporaneous “77” ads, but the exact printed edition has not
yet been identified and checked. No ad in the numeric portion can be
considered solved until that identification succeeds.

## Corpus

Fifteen advertisements headed `90` survive between 13 July and 31 December
1886. The first eleven contain numeric coordinates; the 1 November ad still
contains two (`43301 5522`) despite its catalogue annotation; the final three
use abbreviations only.

The image-checked transcriptions are stored in `solve_90.py`. It normalizes
four-digit groups by left-padding with zero and displays a five-digit group
tentatively as:

```text
PPP:LL = printed page : line or entry on that page
```

This parsing is deliberately descriptive, not a claim that the plaintext has
been recovered. The exact meaning and counting convention of `LL` must be
read from the source edition's instructions or established against its
printed pages.

## Link to “77”

The two identifiers use the same codebook. Exact groups shared by the two
families include:

```text
02133 02518 05522 1224? 13720 23029 27523 43802 50622 64835
```

`01224` is also shared after padding. This is much stronger evidence than
similar prose alone and lets the two corpora be screened together.

The “77” contextual word guesses must not be treated as dictionary
lookups. In particular, `03010 = baiser`, `13720 = esprit`, and
`33811 = heureux` are not established. They remain cribs to test against an
identified edition.

## Reproduction

```sh
python3 workbench/90/solve_90.py
```

The script reports token counts, repeated groups, and coordinate-only
renderings. It performs no OCR.

## Source images

All fifteen clippings are retained under `archive/1886/`:

```text
18860713-90.jpg  18860717-90.jpg  18860718-90.jpg
18860719-90.jpg  18860721-90.jpg  18860727-90.jpg
18860731-90.jpg  18860804-90.jpg  18860808-90.jpg
18861019-90.jpg  18861024-90.jpg  18861101-90.jpg
18861104-90.jpg  18861223-90.jpg  18861231-90.jpg
```

The newspaper readings were checked manually against those images; OCR is
used only as a search aid when screening source books.
