# LRG family (1879–1880)

## Result

All **seven** LRG advertisements were initially source-unsolved. They use a
hybrid monoalphabetic substitution: nine common letters are represented by
digits, most of the remaining consonants are printed unchanged, and cipher
`s` represents plaintext `q`. Spaces, accents, apostrophes, and punctuation
were suppressed.

The one revision is exact and locally visible. In the first ad, cipher `0`
represents plaintext `m`; from 2 September onward it represents `l`, while
plaintext `m` is printed as literal `m`. The 29 August message contains no
`0`, so the revision can only be dated to the interval 17 August–2 September.

No external dictionary or codebook is involved. Every glyph printed in the
eligible clippings is mapped, and the literal outputs contain repeated,
independent French anchors. `solve_lrg.py` checks eligibility, all seven
source-image hashes, complete observed-glyph coverage, and the anchors.
All seven advertisements are therefore solved.

## Eligibility and source control

- Source manifest: `archive/records.jsonl`
- Required initial status: `unsolved`
- Included: all seven LRG records, dated 16 August 1879–5 July 1880
- Source status: 7/7 `unsolved`
- Images: `archive/1879/*-LRG.jpg` and `archive/1880/18800705-LRG.jpg`
- Image verification: 7/7 SHA-256 matches
- Image-checked diplomatic text: `transcription.tsv`

The archive already contains the original source clippings locally.

## Recovered table

Ciphertext to plaintext:

| Cipher | Plain | Cipher | Plain | Cipher | Plain |
|---|---|---|---|---|---|
| `1` | t | `2` | i | `3` | s |
| `4` | a | `5` | n | `6` | e |
| `7` | r | `8` | o | `9` | u |
| `s` | q | `b` | b | `c` | c |
| `d` | d | `f` | f | `g` | g |
| `h` | h | `j` | j | `m` | m |
| `p` | p | `v` | v |  |  |

Cipher `0` is date-dependent:

| Date | `0` deciphers as |
|---|---|
| 16 August 1879 | m |
| 2 September 1879 onward | l |

The mapping is especially transparent in the repeated endings:

- `b74336` → `brasse`
- `4ch85` → `achon`
- `6c723` → `ecris`
- `061176` → `lettre`
- `p8316` → `poste`
- `m616mb74336` → `m'embrasse`

Cipher `s→q` occurs independently in `chaud q[u']ord[re]` on 29 August and
`inquiète` on 25 September. This is not an OCR guess.

## Mechanical output and readings

For each date, the code line is the exact character-for-character
substitution, without word division or silent repairs. The quotation beneath
it is a conservative reading. Square brackets expand omitted telegraphic
letters; parentheses mark an apparent enciphering error.

### 16 August 1879

`matcomprisgeorgesestavecmoijemennuiebeaucoupvaispastresbientembrasseavecamour`

> M. a-t[-il] compris ? Georges est avec moi. Je m'ennuie beaucoup,
> vais pas très bien. T'embrasse avec amour.

“Did M. understand? Georges is with me. I am terribly bored/lonely and am not
doing very well. I embrace you with love.”

The opening mechanically says `mat compris`; its subject is not recoverable
with certainty from the compressed wording.

### 29 August 1879

`parstrentearctchonprendrebainsmerchaudqordremedecintaimetembrassetendrement`

> Pars [le] trente [à] Arc(a)chon prendre bains [de] mer
> chaud[e], q[u']ord[onne le] médecin. T'aime, t'embrasse tendrement.

“Leave on the thirtieth for Arcachon to take warm sea baths, as the doctor
orders. I love you and embrace you tenderly.”

The ciphertext really produces `Arctchon`, with `t` where `a` is expected,
and the medical instruction is written in compressed telegram style.

### 2 September 1879

`rhumeparsuuelettroisecrisarcachonposte`

> Rhume. Par(s) ?uue? let[tre] trois. Écris Arcachon poste [restante].

“A cold. … a letter [on] the third. Write to Arcachon, poste restante.”

The exact cipher system is clear, but `par suue lettrois` does not yield a
secure word division. It may contain copying omissions or private shorthand;
the dossier retains it instead of manufacturing fluent French.

### 15 September 1879

`mercibonnelettresbainsfontmalresteacausegeorgesmennuietaimetembrassemillefois`

> Merci, bonne lettre. [Les] bains font mal. Reste à cause [de]
> Georges. M'ennuie. T'aime, t'embrasse mille fois.

“Thank you for the good letter. The baths are doing me harm. I am staying
because of Georges. I am lonely. I love you and embrace you a thousand times.”

### 25 September 1879

`tresinquuietepasreculettredepuislehuittrembletusoismaladevaisbienecrisarcachon`

> Très inquiète, pas reçu lettre depuis le huit. [Je] tremble [que]
> tu sois malade. Vais bien. Écris Arcachon.

“Very worried: I have received no letter since the eighth. I am afraid you
are ill. I am well. Write to Arcachon.”

The printed stream has an extra plaintext `u` in `inquuiete`; both the cipher
`s` for `q` and the two following `9` digits are visible in the clipping.

### 5 October 1879

`reculettresvaibienecriparismillbaiser`

> Reçu lettres. Vais bien. Écri[s] Paris. Mill[e] baiser[s].

“Received the letters. I am well. Write to Paris. A thousand kisses.”

### 5 July 1880

`vachercherlettreposterestante`

> Va chercher lettre poste restante.

“Go and collect the letter at the poste restante.”

## Reproduction

Run:

```sh
python3 workbench/lrg/solve_lrg.py
```

The exploratory quadgram recovery is retained in `crack_lrg.py`; the
image-checked `transcription.tsv` and deterministic verifier are authoritative.
