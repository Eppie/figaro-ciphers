# “77” series (1886): coordinate structure recovered, exact dictionary pending

Status: **unsolved**. The coordinate structure
is secure, but the exact printed dictionary edition has not yet been
identified and verified. That source identification is required before any of
the eight advertisements can be considered solved. Most individual codebook
cells therefore remain as addresses rather than guessed words.

## System

Every code group is an address in an alphabetically ordered French dictionary
or vocabulary:

1. Left-pad a four-digit group with zero.
2. The most likely reading is that the first three digits are a printed page.
3. The final two digits are a line or entry coordinate on that page.

Thus `1026` is tentatively `010:26`. The exact meaning and counting convention
of the final pair cannot be asserted until the source edition is found.

Across the eight clippings there are 90 code tokens and 74 distinct groups.
Every one satisfies the `BBB` + `00–49` rule; there are no exceptions. The
highest observed first coordinate is `701`.

The decisive semantic check is that independently cribbed words rise in exact
French alphabetical order when sorted by their numerical address:

| Code | Contextual crib | Context |
|---|---|---|
| `01026` | `adorer` | `je vous adore` |
| `01310` | `affliger` | `je m'afflige` |
| `01524` | `aimer` | `si vous m'aimez`; `je vous aime` |
| `03010` | unknown | candidate `baiser`, not secure |
| `06934` | `chéri, -ie` | `ma chérie` |
| `13720` | unknown | candidate `esprit`, not secure |
| `33811` | unknown | candidate `heureux`, not secure |
| `49609` | `pensée` | `jamais ma pensée…` |
| `55613` | `quitter` | `…ne vous quitte` |

The secure cribs rise in French alphabetical order with their first
coordinates. Combined with the bounded suffix and extensive exact overlap
with the “90” family, this establishes a dictionary-coordinate structure. It
does not identify the required dictionary edition.

## Secure continuous fragments

The codebook is still needed for the bracketed portions, but several passages
can already be read continuously.

### 1886-08-15

> Si vous m'aimez, soyez heureuse. Pas une minute mon esprit ne vous
> quitte. […] Je suis heureux que vous lisiez ceci. […]

English:

> “If you love me, be happy. Not for one minute does my mind leave you.
> […] I am happy that you are reading this. […]”

### 1886-08-28

The opening is secure but the final coded verb is not:

> Je vous aime et vous [03010].

English: “I love you and [03010] you.”

### 1886-09-01

The certain ending is:

> Je vous adore, ma chérie.

English: “I adore you, my darling.”

### 1886-09-03

The certain ending is:

> Je m'afflige et je [vous] adore.

English: “I grieve, and I adore you.”

### 1886-09-17

> Jamais ma pensée ne vous quitte. Je vous adore et vous [03010].

English:

> “My thoughts never leave you. I adore you and [03010] you.”

## Reproduction

`solve_77.py` stores the image-checked transcriptions, pads and splits every
numeric group, verifies the 50-entry invariant, and substitutes only the nine
documented contextual cribs:

```sh
python3 workbench/77/solve_77.py
```

Unresolved cells are printed as `{BBB:EE}`. This deliberately distinguishes a
mechanically recovered address from a plaintext guess.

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

OCR was used only to accelerate source-book screening. The newspaper
transcriptions and all decisive glyphs were checked against the clipping
images.
