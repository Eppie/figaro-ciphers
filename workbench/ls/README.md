# L. S. series, October–December 1880 — decipherment

Status: **the system and the surviving plaintext are solved**. The ordinary
five-digit groups index N.-C. Louis's 1871 *Dictionnaire français chiffré*.
Long blocks use the book's 5×5 letter method. Five ordinary groups contain
recoverable numerical errors; one damaged item (`2 3 733`) and the literal
word `rouer` remain semantically uncertain because that is what the newspaper
or codebook gives us, not because the key is still unknown.

## Readable reconstruction

Periods in *Le Figaro* normally separate codegroups; they are not reliable
sentence punctuation. Brackets below are editorial additions, and daggers are
explained under “Transmission errors.”

### 28 October 1880

> « [J']espère que tu as reçu mes plis importants, mon télégramme et mon
> chiffre. Je t'aime, mon “Garonne”† adoré. Reçois mes baisers. »

The 5×5 block `311254111333`, read by pairs from right to left, is `REÇOIS`.

### 31 October 1880

> « Au moins quatre. Tu ne désires les lire ? Si oui, demande officiellement
> [à] Louis. »

The dictionary gives `quatuor`, used contextually as `quatre`; square block
`123554` is `OUI`.

### 2 November 1880

> « Petit enfant chéri, comme je t'aime ! Dis-moi : [le] contenu va [par]
> torsion [dans le] pied, lequel est [creux] ? Je voudrais le baiser. Oh !
> comme je languis de le faire. »

This message is telegraphic in its middle clause. The exact recovered lexical
sequence is:

```text
petit enfant chéri comme je T aime / dis moi / contenu / va /
torsion pied lequel est cavité / je voudrais le baiser /
oh comme je languis de le faire
```

The slash-separated words `dis`, `contenu`, `va`, `voudrais`, `oh`, and
`languis` are all spelled through the 5×5 square. The likely sense of the
elliptical middle is an instruction or question about putting contents into a
hollow foot by twisting it.

### 4 November 1880

> « Nom de G que voyez souv[ent] nommé est celui de J. Signal[ement] de
> portrait reçu dimanche, a dû aimer. Pas [2 3 733 : endommagé], ni coquine.
> Réfléchie, pas évaporée, soigneuse, sagace, moqueuse, pas pré[…], poseuse,
> du cœur, un peu loquace, assez fine pour être sage. Humeur égale, passion
> cachée. Physion[omie] gén[érale] bonne. pas formée. vénère. déjà malade,
> a dû mourir. »

This is plainly a compressed description of a woman. Its changed 5×5 key gives
`RÉFLÉCHIE`, `POSEUSE`, and the suffix `ÈRE`; the latter follows clear `ven`
to make `vénère`. The newspaper's isolated `2 3 733` cannot be a valid
five-digit address or a complete square spelling and is left marked as damage.

### 8 November 1880

> « Il n'av[ait] pas dit “Vu”, j'av[ais] dit “voir Figaro”. c'ét[ait] avis à
> toi p[ar] ma foi. J ignore autres. Q délétère. Chéri, mon adoré “Garonne”†
> ne soufre [= souffre] pas. Tout est si pâle auprès de mon amour pour toi.
> Ce q[ui] me confond, c'est q[ue] les preuves du passé ne te convainquent
> pas. Oui, [ce] fut malheureux. Oui, je souffre. Voilà com[ment] les
> rens[eignements], et moi qui envoyais la lett[re] N, p[our] te faire rire.
> Ah ! ai b[…], rouer‡. »

Here `T` is the codebook's single-letter entry, expanded as `Tout` by context.
The square spells `OUI` and `AH`. `38358` is a one-digit error for `souffrir`;
the adjacent valid entry selected by `38958` is literally `soufre`, although
the sentence clearly requires `souffre`.

### 9 November 1880

> « Dimanche. Chaque fois que j'enverrai [un] livre avec couverture† grise,
> il y aura lettres, pointage dep[uis] la page cinquante-cinq†. [J']enverrai
> le 1er jeudi. Ne pas tenir en bibliothèque ni sur table, mais sous clé, dit
> livre. Lu hier ta lettre, Marie. Tripotage. Un hr [une heure]. Attendre mes
> avis, ma bien-aimée chérie, samedi. »

The two short square spellings are `UN` and `HR`; “une heure” is the natural
expansion. The reading of `couverture` is fixed by `avec … grise`, and the
correct Louis address confirms it. Likewise the number page has
`cinquante-cinq` at the corrected address.

### 23 December 1880

> « J'avais dit : si, peut-être, vous relier, donc rien trahi ; pourquoi mal
> lire ? Dois-je, chéri, te dire en latin de ne pas affranchir ? Adieu, ma
> tendre et douce bien-aimée, maîtresse de mon cœur†, à présent comme avant,
> comme toujours, mon “Garonne”† à moi. »

The opening remains telegram-style French, but every numerical group is read.
`92350` is a one-digit error for the already independently attested `92850`,
`cœur`.

### 25 December 1880

> « Vous ne comprîtes pas qu'“effacer à la gomme des illustrations” voulait
> dire “gardez [le] dernier livre”. Si vous jugez que mon pointage a ainsi
> disparu sans trace, je mets tous mes baisers de ta tête à tes pieds, ma
> petite femme adorée. »

## The five-digit key

Louis's book uses:

- two digits for the page;
- two for the row;
- one for the column.

L. S. applies the following fixed transform to a printed group `abcde`:

```text
Louis page   = ba
Louis row    = dc
Louis column = (e - 1) mod 10
```

In other words, the two page digits and two row digits are individually
reversed, while the column digit is raised by one on encipherment. Examples:

| Printed | Recovered cell | Louis entry |
|---|---|---|
| `01011` | p10 r10 c0 | `je` |
| `01012` | p10 r10 c1 | `tu` |
| `01111` | p10 r11 c0 | `te` |
| `01113` | p10 r11 c2 | `moi` |
| `01114` | p10 r11 c3 | `toi` |
| `01614` | p10 r16 c3 | `aime` |
| `58697` | p85 r96 c6 | `ta` |
| `82742` | p28 r47 c1 | `chéri, e` |
| `89323` | p98 r23 c2 | `Louis` |
| `89353` | p98 r53 c2 | `Marie` |

This transform places 106 of the 111 distinct ordinary groups directly on a
legible, contextually correct entry. The other five are recoverable errors.

## The 5×5 spelling layer

Louis recommends a 5×5 “table de Pythagore” when a desired word is absent from
the dictionary. Each letter is represented by two digits from 1 to 5. L. S.
prints whole spelled words as one long block and places their letter-pairs in
reverse order.

The principal key is stable across 28 and 31 October and 2, 8, and 9 November.
It is a customized table rather than Louis's printed specimen: in the book's
first illustrative tableau 11 = a and 31 = c, while here 11 = C and 31 = S.
Two cells are attested only once each and are retained as uncertainties, not
as established homophones: 51 = U rests solely on the inferred final letter
of `contenu` (where the stable table would predict 35, so it may be an
enciphering or printing error), and 52 = H outside 4 November rests solely on
the tentative abbreviation `hr`. The descriptive advertisement of 4 November
uses a changed table.

| Date | Printed block | Pairs as printed | Plaintext |
|---|---|---|---|
| 28 Oct. | `311254111333` | `31 12 54 11 13 33` | `reçois` |
| 31 Oct. | `123554` | `12 35 54` | `oui` |
| 2 Nov. | `311224` | `31 12 24` | `dis` |
| 2 Nov. | `51341343345411` | `51 34 13 43 34 54 11` | `contenu` |
| 2 Nov. | `1441` | `14 41` | `va` |
| 2 Nov. | `3112143324355441` | `31 12 14 33 24 35 54 41` | `voudrais` |
| 2 Nov. | `5354` | `53 54` | `oh` |
| 2 Nov. | `31123545341415` | `31 12 35 45 34 14 15` | `languis` |
| 4 Nov. | `131252111315221333` | `13 12 52 11 13 15 22 13 33` | `réfléchie` |
| 4 Nov. | `13513413515421` | `13 51 34 13 51 54 21` | `poseuse` |
| 4 Nov. | `133313` | `13 33 13` | `ère` |
| 8 Nov. | `123554` | `12 35 54` | `oui` |
| 8 Nov. | `5314` | `53 14` | `ah` |
| 9 Nov. | `3435` | `34 35` | `un` |
| 9 Nov. | `3352` | `33 52` | `hr` |

The strongest internal check is the long 2 November sequence. A single
right-to-left square key gives `DIS`, `CONTENU`, `VA`, `VOUDRAIS`, `OH`, and
`LANGUIS`, including repeated-letter positions; the resulting sentence is not
obtainable from isolated guessing.

## Transmission errors and literal oddities

| Printed | Problem | Recovered reading |
|---|---|---|
| `38358` | p83 is a right page, so row 53 is impossible | `38858` → p83 r58 c7, `souffrir` → `je souffre` |
| `42187` | impossible coordinates and no usable cell | context requires `couverture`; regular address `33787` → p33 r87 c6 |
| `59460` | p95 r64 c9 is blank | `59469` → c8, `cinquante-cinq` |
| `79469` | p97 r64 c8 is blank | `79460` → c9, `Garonne`; recurring sense may be the pet name `garçon` |
| `92350` | p29 is a right page, so row 53 is impossible | `92850` → p29 r58 c9, `cœur` |

Two non-numerical uncertainties are retained rather than silently repaired:

- `2 3 733` on 4 November is incomplete or corrupt.
- `97770` really addresses `rouer` (p79 r77 c9); the preceding clear
  `ai b.` is too abbreviated to determine the intended inflection or phrase.

## Primary source and scans

The codebook is:

> N.-C. Louis, *Le dictionnaire français chiffré pour correspondance secrète
> et suivi d'un nouveau système de télégraphie aérienne*, Paris, Imprimerie
> Jouaust, 1871.

Google Books volume ID: `sdKXD3rwCTUC`. Local scans are under
`louis-codebook/pages/`: `PA1`–`PA9` contain the title and instructions,
`PA10`–`PA99` contain the dictionary, and `PT4` contains the 5×5 tables.

The book itself says that a word is encoded with two page digits, two line
digits, and one column digit; it also explicitly recommends the 5×5 table for
words absent from the dictionary. Those two passages are locally preserved as
`PA4.png`–`PA6.png` and `PT4.png`.

Online:

- [Google Books scan, title page](https://books.google.com/books?id=sdKXD3rwCTUC&pg=PA1)
- [Louis's five-digit instructions](https://books.google.com/books?id=sdKXD3rwCTUC&pg=PA4)
- [Louis's 5×5 tables](https://books.google.com/books?id=sdKXD3rwCTUC&pg=PT4)
- [BnF catalogue record](https://catalogue.bnf.fr/ark:/12148/cb308378337)

## Newspaper source images

| Date | Source clipping | SHA-256 |
|---|---|---|
| 1880-10-28 | `../../archive/1880/18801028-LS.jpg` | `f3fdee48bae6ba5c6b2afed4a12e63e10159c94d58de1332b853909d13fb1226` |
| 1880-10-31 | `../../archive/1880/18801031-LS.jpg` | `32906f2ba2a76ff49b410fd735e409f870cbac02b690f04e03567ba991e9da6c` |
| 1880-11-02 | `../../archive/1880/18801102-LS.jpg` | `c80f6d7c81c068b2c9308efb19f502074b96a85ab4cb3a32ba01bc899957659c` |
| 1880-11-04 | `../../archive/1880/18801104-LS.jpg` | `b2ac40be7c27a8d937343ac6bfbfdff7476a6cdc82547e2b33545defe6927c7f` |
| 1880-11-08 | `../../archive/1880/18801108-LS.jpg` | `44e928bfa70d7b80b89790d3249b8ba848f9bd485857a67baa0a741c2a8fc62b` |
| 1880-11-09 | `../../archive/1880/18801109-LS.jpg` | `7c2fb43622ccb5b2e8da316f0c15db084a1a3119968f4d63d07eba0209ca6712` |
| 1880-12-23 | `../../archive/1880/18801223-LS.jpg` | `67312523c3797b40aaabcd9ddabee95c156fdfa8550a4a9b12ef26d51d979f0f` |
| 1880-12-25 | `../../archive/1880/18801225-LS.jpg` | `c370abf668387ed579b6710aec496575fd9e780e9915452b50d71e1bda4a063e` |

All numerical groups and clear fragments were checked directly against these
clippings. OCR was used only to accelerate codebook-cell extraction.

## Reproduction

```console
python3 workbench/ls/solve_ls.py
```

This prints the exact source groups, square segmentation and plaintext,
codebook-layer readings, and the five corrected transmission errors.

`extract_codebook.py` reproduces the page/row/column crops and OCR contact
sheets when Tesseract and its French model are available:

```console
python3 workbench/ls/extract_codebook.py \
  --tessdata /path/to/tessdata \
  --output /tmp/ls-codebook-cells
```
