# V family (1896)

## Status

**Not yet solved.**

The exact external-system candidate is identified, but its printed tables have
not yet been inspected. None of the 54 ads can be considered solved until at
least one printed table row directly reproduces the ciphertext construction.

## Immutable eligibility boundary

- Source: `archive/records.jsonl`
- Required source status: `unsolved`
- Included: 54 ads dated 1896-08-04 through 1896-10-14
- Identifiers: 52 records labelled `V`, plus two records erroneously labelled
  `b-V` (`18960808b-V` and `18960811b-V`)
- Quarantined: unrelated `18760305-V`
- All 54 source images are present under `archive/1896/`.
- Check on 2026-07-30: 54/54 images present and 0 SHA-256 mismatches against
  `archive/records.jsonl`.

The image-checked working text is in `transcription.tsv`. OCR is only ancillary;
the source images control whenever the readings differ.

## What the ads establish independently

This is a tabular word/phrase code with a dedicated calendar, not an ordinary
letter substitution.

### Weekday alphabet

The initial A-groups reproduce the publication weekday:

| Code | Weekday |
|---|---|
| `Ako` | Monday |
| `Abo` | Tuesday |
| `Aco` | Wednesday |
| `Ado` | Thursday |
| `Afo` | Friday |
| `Ago` | Saturday |
| `Ajo` | Sunday |

The only apparent exception is not an exception: the second ad printed on
Tuesday 1896-08-11 begins `Ako` and refers back to Monday.

### Calendar alphabet

The B-groups form an ordered calendar stream. Their productive pattern is:

`B + vowel + consonant + vowel`

The middle consonant advances through:

`b c d f g j k l m n p r s t v x z`

After that 17-entry run, the vowel pair changes and the consonant restarts:

```
... bafo bago bajo bako balo bamo bano bapo baro baso bato bavo baxo bazo
beba beca beda befa bega beja beka bela bema bena bepa bera [besa] beta beva bexa beza
bibu bicu bidu bifu bigu biju [biku] bilu bimu binu bipu [biru bisu] bitu bivu [bixu] bizu
bobi boci [bodi] bofi [bogi] boji ...
```

Square brackets mark mechanically implied but unattested entries. The observed
groups move one slot per referenced day even when an ad mentions several nearby
days or is printed one to four days later. The form provides 5 × 17 × 5 = 425
possible calendar entries.

This is not a frequency inference: it is a consecutive, generative sequence
visible across the run.

### Ordinary tables

The non-calendar vocabulary is arranged in similarly regular codeword families,
among them:

- `cabro cacro cagro capro`
- `dribo drico drido drijo driko drilo drimo dripo driso drito drivo drixo drizo`
- `erbo erco erdo ... erxo erzo`
- `flebo ... flego ... flero ... fleso ... flezo`
- `fraba frada fraga frama frapa frasa frata frava fraxa fraza`
- `galbo galda galko`
- `larco lardo larfo larjo larko larmo larpo larso larto larvo larxo larzo`
- `mico mido mifo migo mijo milo mipo miro miso mito mivo mixo mizo`
- `nuba nuda nufa nuka nula`

Clear French words and abbreviations are interspersed where the correspondents
did not use a table entry. A smaller set of irregular strings may be literal
spelling, names, or a secondary spelling cipher; this remains open and does not
affect identification of the principal table/calendar system.

## Exact candidate edition

The unique close bibliographic match is:

> G. Loret (scientific editor), *Code télégraphique conforme au vocabulaire
> officiel pour la rédaction des télégrammes en langage convenu, adoptée par la
> conférence télégraphique internationale de Paris. Première série : 12 tableaux
> et calendrier, 4000 mots...*, Marseille, 1895.

Identifiers and holding:

- BnF notice: `ark:/12148/cb308333614`
- FRBNF: `30833361`
- Shelfmark: `FOL-V-3357`
- Holding: BnF Tolbiac, Sciences et techniques
- Physical description: `In-fol.`

Why it is a strong match:

1. It predates the ads by one year.
2. Its title uniquely specifies a calendar in addition to twelve tables.
3. V independently exhibits a dedicated productive calendar alphabet and
   multiple regular table families.
4. It specifies 4,000 entries, the right scale for the broad phrase vocabulary
   visible in the ads.
5. The BnF reproduction interface identifies the holding as a one-page item,
   consistent with a large in-folio chart of tables rather than a dictionary
   volume.

Why the family is **not yet definitive**:

- The BnF item has no Gallica digitisation or IIIF manifest.
- No other holding was found in Sudoc, Open Library, Internet Archive, Google
  Books, HathiTrust, or general catalogue searches.
- The BnF chart itself has therefore not been compared with `dribo`, `larpo`,
  `galda`, or another diagnostic entry.

## Direct verification route

The BnF reproduction service offers:

- product: “Texte numérisé intégral (PDF)”
- quantity reported: 1 page
- technical reproduction price observed on 2026-07-30: **€45 before any
  additional applicable charges**

No order was placed and no money was spent.

One scan should settle the attribution immediately. A matching diagnostic row
would establish the exact system and exact edition for all 54 source-unsolved V
ads. A non-match would rule Loret out.

## Candidates checked and ruled out as direct systems

- Official Berne vocabulary (1894)
- F.-J. Sittler, *Dictionnaire abréviatif chiffré* (1889 scan)
- G. Boucher de Boucherville, *Dictionnaire du langage des nombres* /
  “Cesges de Damis” (1889)
- Armand Coste (1888)
- Brunswik (1869)
- Mignon, second printing (1893)
- Atlas code (1896)
- Dodwell & Ager, *The Social Code*, second edition (1874)
- Gallian (1874)
- Belliard (1868)
- Brachet (1851)
- Whittingham (1881)

These differ in their printed codegroups, numerical architecture, or vocabulary.
Their local evidence is retained under `reference/` and `candidates/`.

