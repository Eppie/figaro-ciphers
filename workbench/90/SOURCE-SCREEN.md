# 77/90 source screen

## Surviving result

The observed groups are best explained as `PPP:LL`, with an alphabetically
ordered French dictionary/vocabulary page in `PPP` and a line or entry in
`LL`. The evidence does **not** identify the edition or establish whether the
last pair is zero- or one-based. Consequently, contextual French readings are
cribs only, and neither family counts as solved.

The 1879 `5225`/`444` material is part of the same system: 17 exact groups
recur in 77/90. Across the unambiguous 77, 90, 5225, and 444 tokens, the final
pair remains below 50.

## Ruled out

The following were checked either at diagnostic printed pages or against an
extracted headword/code table:

| Candidate | Result |
|---|---|
| Petit Dictionnaire de l'Académie, 1852/1855 | Printed-page headings disagree (`p.10 AFF…`, `p.15 AL…`, `p.701 VIC…`). |
| Masson, Petit dictionnaire de l'Académie françoise, 1821 | `p.10 ACR`, `p.13 ADV`, `p.15 AFF`, `p.69 BAC`, `p.137 CEN`, `p.338 ENV`; later pagination also cannot supply the required progression. |
| Lambert-Gentot, Nouveau vocabulaire de la langue française, 1829 | Diagnostic headings are `p.10 ACG`, `p.15 ACT`, `p.69 ATT`, `p.137 CAN`, `p.338 EPI`, `p.556 MUR`, `p.701 REC`. |
| Gattel, Dictionnaire universel de la langue française, 1819 scan | The scanned volume begins in `IN…`; its printed-page sequence is incompatible. |
| Dochez, Nouveau dictionnaire de la langue française, 1860 | Diagnostic pages contain unrelated alphabetical ranges. |
| Pierre Larousse, Nouveau dictionnaire de la langue française, 3rd ed., 1856 | `p.10` contains ADORER and `p.15` AIMER, but later targets diverge and `p.701` is an appendix rather than `VIE`. |
| Pierre Larousse, Nouveau dictionnaire, 1874/1883 layouts | Extracted headword ordinals and printed pages disagree with the cribs. |
| Bescherelle, Nouveau dictionnaire classique de la langue française, 1875 | Diagnostic headings are `p.10 ACC`, `p.15 ACT`, `p.69 ASP`, `p.137 BRO`, `p.338 DESS`, `p.496 FRAN`, `p.556 HON`, `p.701 MOD`. |
| Landais, Dictionnaire classique / Petit dictionnaire, 1852/1860 | The compact edition has only about 600 printed pages and its checked pages disagree. |
| Boiste editions (1823, 1835, 1851) | Diagnostic printed-page ranges disagree; one reaches `p.701` only in an appendix. |
| Rivarol, Dictionnaire classique, 1827/1828 | Diagnostic pages run `ACC, ACT/AD, ADM, ARR, BRI, ECH, HIP, K, PAN, PAR`, not the crib progression. |
| Brachet, Dictionnaire chiffré, 1850/1851 | Its extracted five-digit word assignments differ (for example ADORER `12628`, AIMER `12991`, VIE `51255`). |
| Sittler, Dictionnaire abréviatif chiffré, 1868 | Structural analogue only: 100 entries per physical page and about 100 pages. The corpus has 179+ distinct first-three coordinates and never uses suffixes 50–99. |
| N.-C. Louis, Dictionnaire pour la correspondance secrète, 1871 | Its recovered shuffled-square coordinates and code cells differ from this corpus. |
| Brunswick, Gallian, and Castilho systems | Their documented four-digit, three-letter, or phonetic-number constructions do not match the invariant. |

Search-inside OCR was used only to locate pages. Rejections were made from
printed headings/page images or extracted code tables, not from a definition
word appearing somewhere on a page.

## Also rejected as interpretations

- simple Caesar/Vigenère treatment of the digits;
- a five-digit number split as blocks of fifty alphabetical headwords;
- direct use of Sittler's 00–99 entry layout;
- treating contextual guesses as secure dictionary cells.

## Best next attempts

1. Screen pre-1887 editions of the Beaujean/Petit Littré line and compact
   bilingual French dictionaries by **printed headings**, especially sources
   with at least 702 consecutively numbered lexical pages.
2. Search nineteenth-century library catalogues for purpose-built vocabularies
   explicitly described as roughly 700 pages with 40–50 numbered lines or
   entries per page.
3. Expand grammatical cribs from all five `5225` ads before screening another
   large batch. A dozen independent page-word targets would fingerprint an
   edition much more reliably than ADORER/AIMER alone.
4. For any close candidate, verify the physical cell convention on three
   distant pages (`010:26`, `496:09`, `701:19`) before attempting a full decode.

## Research references

- Kerckhoffs's 1883 survey describes Brachet, Sittler, Brunswick, Gallian, and
  Louis: <https://www.petitcolas.net/kerckhoffs/la_cryptographie_militaire_ii.htm>
- Sittler layout study: <https://www.arcsi.fr/doc/Tant/DictAbrevChiffre.pdf>
- Larousse 1856 scan checked: <https://gallica.bnf.fr/ark:/12148/bpt6k6112540k>
