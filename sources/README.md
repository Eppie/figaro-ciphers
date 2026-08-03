# External research sources

External material consulted during the decipherment work falls into two
tiers:

1. **Redistributed here** — originals whose public-domain status is certain
   (Project Gutenberg releases, Wikimedia-Commons-hosted scans, faithful
   reproductions of nineteenth-century works). These are committed in this
   directory together with their provenance notes and SHA-256 digests.
2. **Catalogued only** — works consulted from library and archive scans whose
   redistribution terms we have not established with certainty (BnF/Gallica,
   MDZ/BSB, Internet Archive and Google-digitized items, IMSLP, modern
   copyrighted surveys). For these, the tables below record the exact item,
   its source URL, and the SHA-256 of the principal file consulted, so the
   same bytes can be fetched and verified independently.

## Redistributed here

### `corpora/` — statistical language corpora

Public-domain Project Gutenberg texts used only for language-model scoring
and language identification; they contain no cipher-key material. Each
subdirectory's README records the exact ebook number, download URL, and
SHA-256.

- `monte-cristo-t1/` — Dumas, *Le Comte de Monte-Cristo*, tome I: the
  standard French scoring corpus for this project.
- `english-gutenberg/`, `german-gutenberg/`, `italian-gutenberg/`,
  `spanish-gutenberg/` — comparative language checks (all negative for the
  families they screened).
- `polish-gutenberg/` — Mickiewicz, *Pan Tadeusz*: identified the language of
  the LABUNOW advertisement.

### `cryptography-treatises/kerckhoffs-1883/`

Auguste Kerckhoffs, « La cryptographie militaire », *Journal des sciences
militaires*, 1883 (second part), with a local text extraction. The work is
public domain by age; the retained PDF is a faithful reproduction of it.

- Source: <https://www.petitcolas.net/kerckhoffs/crypto_militaire_2.pdf>
- `cryptographie-militaire-part2.pdf`
  `eb333e9f55d74237ed6213b0273e2fb3ab4c4feeb5d9342ba9ffd74ee5a849a2`
- `cryptographie-militaire-part2.txt`
  `b5372f6510f4b50eeaaee115084c9c8c33caf8d08c84254bf8c8ade3ee5b0694`

### `f5-candidates/volapuk-dictionary/`

M. W. Wood, *Dictionary of Volapük* (1889), from Wikimedia Commons. Used
only to screen the anomalous F. 5. advertisement for literal Volapük
(negative). See `SOURCE.md` for the exact URL and digest.

### `mig-candidates/solresol-1866/`

Boleslas Gajewski, *Grammaire du Solrésol* (1902), from Wikimedia Commons.
Comparative evidence that rules Solresol out as the MIG/BMA system. See its
README for the argument and digest.

## Catalogued only

### Period codebooks

| Work | Source | Principal file SHA-256 |
|---|---|---|
| Brachet, *Dictionnaire télégraphique* (1851) | <https://mdz-nbn-resolving.de/details:bsb10431059> | `fe145a364a65b78f283332b46da0d7212bb76a9fcc17699367fde09162d17997` (complete PDF) |
| Brunswik, telegraphic code, 2nd ed. (1869) | <https://gallica.bnf.fr/ark:/12148/bpt6k164245m> | page images consulted via IIIF |
| Gallian, telegraphic code (1874) | <https://gallica.bnf.fr/ark:/12148/bpt6k9610980p> | IIIF manifest consulted |

N.-C. Louis's 1871 codebook — the identified source of the L. S. family —
will be documented with that family's dossier.

### Gallica newspaper evidence

*Le Figaro*, 3 October 1889, page 4 (used to inspect the double-impressed
`18891003-B4` advertisement):
<https://gallica.bnf.fr/ark:/12148/bpt6k280902v/f4.item>

### Dictionary candidates (77/90 and A.I.M. investigations)

Scans screened as candidate coordinate dictionaries. Most are Internet
Archive items: the stable source page for an identifier `ID` is
`https://archive.org/details/ID`.

Directories named by their Internet Archive identifier:
`abrgdudictio01acad`, `abrgdudictio02acad`, `bub_gb_4gs7AAAAcAAJ`,
`dictionnairecla00landgoog`, `dictionnairecla04unkngoog`,
`dictionnaireuni00bois`, `dictionnaireuniv00bois`, `fre_b1886150`,
`fre_b1886832`, `fre_b1887503`, `fre_b1887504`, `fre_b1888325`,
`fre_b2063433b`, `nouveaudictionn00largoog`, `nouveaudictionn00nicogoog`,
`nouveaudictionna00bescuoft`, `petitdictionnai00frangoog`,
`petitdictionnai00littgoog`, `petitdictionnair00mass`,
`vocabulairedela00ackegoog`, `vocabulairedela00nodi`, `vocabulairedelal00nodi`.

Named items:

| Item | Source | Principal file SHA-256 |
|---|---|---|
| Beaujean, abridged Littré | <https://archive.org/details/dictionnairedela00beau> | `05cab0979b7a13b90fbfc1987e6f2d54baf9001ef5a943b2c3d86a18eded24b8` (EPUB) |
| Castilho, *Dictionnaire mnémotechnique* (1834) | <https://archive.org/details/bub_gb_H2wwAQAAMAAJ> | `20fe893b38843ebc1195167dc5452689bc8a2b3448efab19f64ffad7a09c1250` (PDF) |
| Landais, dictionary, 1860 printing — identified as the A.I.M. codebook | <https://archive.org/details/bub_gb_nST0CrtfIkEC> | `febed5ae4b78e549d75564ab7907bacc07827e110e85ed5439bda530d993abc6` (PDF) |
| Larousse, *Nouveau dictionnaire de la langue française* | <https://archive.org/details/nouveaudictionna00unse_0> | metadata and search OCR consulted |
| Larousse, *Dictionnaire complet*, 6th ed. (1874) | <https://archive.org/details/dictionnaire-complet-de-la-langue-...-larousse-pierre-bpt-6k-64333214> | metadata and search OCR consulted |
| *Dictionnaire de l'Académie*, abridged (1852) | no stable source URL retained | local notes only |
| Philipon-Boiste (1823) | <http://catalogue.bnf.fr/ark:/12148/cb30122863j> | IIIF metadata consulted |

The `petitdictionnai00frangoog` PDF was also retained locally:
`5d6117126d14c32074be55ae7a16f7038150e7d0adf8216d64dc05bc8dbbcc22`.

### MIG musical candidates

| Work | Source | Principal file SHA-256 |
|---|---|---|
| Chevé, *Méthode élémentaire de musique vocale*, 5th ed. (1864) | <https://imslp.org/wiki/Méthode_élémentaire_de_musique_vocale_(Chevé,_Émile-Joseph-Maurice)> | `228be100b36958ca54fa4f846a7ae715bb671371803755923ce201cdfd1a03f8` |
| Tosti, *For Ever and For Ever!* period score (1879) | <https://digital.blb-karlsruhe.de/download/pdf/7987811> | `6dffcafc4156f13b8a7ccfc7a91846a57a74a0032ced443f6c07deaec58b9943` |
| Modern survey of numerical notation systems (copyrighted) | <https://musicnotation.org/tutorials/numerical-notation-systems/> | `03383ef0575101af1ea646ed447901825962faaf94294cd2e46ee8558f5f4469` (PDF) |
