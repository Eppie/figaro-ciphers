# P / C. constructed-word series — June–July 1896

Status: **identified as a family and screened, but not solved or counted**.

## Safe source boundary

Nineteen `P` clippings from 24 June through 29 July 1896 share the closing
signature `C.` and the same mixture of abbreviated French with systematic,
pronounceable forms such as `acaro`, `abago`, `dora`, `guro`, and `cosio`.
Eighteen have initial status `unsolved` and both source solution fields empty;
their image hashes are pinned in `source-sha256.txt`. `18960725-P` is
quarantined because its source note is nonempty, even though the note contains
no decipherment.

Eight clippings already have independent image-checked diplomatic
transcriptions in `transcription.tsv`, copied from the project's corpus layer.
The remaining source images are retained in `../../archive/1896/`; OCR is not
promoted to authoritative text.

The 27 June clipping is the pseudo-language example reproduced in Figure 3.3
of Müller et al., *Encrypted Historical Newspaper Advertisements*
(`../../archive/HistoCrypt_2024.pdf`). The surrounding local run shows that it
is not a singleton.

## Exact codebook lead tested

The morphology suggested Georges Boucher de Boucherville's
*Dictionnaire du langage des nombres (Cesges de Damis)*, first edition,
Québec, 1889. The complete 993-page scan and text extraction were already
retained under `../v/reference/cesges-de-damis-1889/`.

Direct visual inspection of its printed tables finds several exact short
collisions:

| Form in P | Printed Boucherville entry |
|---|---|
| `Bago` (inside `Abago`) | *abbreviature; abréviation* |
| `Balo` | *to correspond; correspondre* |
| `Bado` (also inside `Abado`) | *counterfeiting; contrefaçon* |
| `Bamo` | *cotton; coton* |
| `Camo` (inside `Acamo`) | *to heave; soulever* |
| `Capo` (inside `Acapo`) | *hirer; loueur* |
| `Doba` | *patience* |
| `Doca` | *pause* |

These matches are not enough to identify the system. Boucherville deliberately
generates thousands of short pronounceable codegroups, so collisions are
expected. Most diagnostic P forms—including `acaro`, `guto`, `adito`, `cosio`,
`guro`, `corno`, `oideto`, `adivo`, `cobro`, and `colmo`—do not occur as table
entries in that exact edition. The printed table therefore does not currently
reproduce the ciphertext construction, and it is not accepted as the key.

## Current assessment

The family is almost certainly systematic rather than a fabricated natural
language. It may be a different commercial codebook, a private extension of a
numeric-language scheme, or a syllabic coordinate system. The repeated forms
beside clear French make it much more tractable than the singleton F. 5., but
the exact table or generative rule is still missing.

Run `python3 workbench/p_1896/verify_p.py` to recheck the eligibility boundary,
source hashes, and exact-edition screen.
