# 2F and related advertisements (1886–1889)

## Result

The archive has seven advertisements explicitly labeled `2F`. A screen of
the locally retained, source-unsolved neighboring records found four more
advertisements that use the same cipher: `2Fev` on 22 January 1886, `F` on
7 January 1887, `2` on 25 January 1887, and an unlabelled notice on
6 January 1889. The shared system and chronology are independently visible
in their repeated phrases.

The system is a fixed mixed digit/letter substitution. It suppresses spaces
and accents, although the correspondents insert periods as rough separators
in some ads. The round glyphs lowercase `o` and digit `0` are typographically
distinguishable in the clippings but are homophones for plaintext `r`.

Every printed cipher glyph is mapped in **nine** of the eleven eligible ads.
Those nine are therefore solved. The ads of 15 May 1886 and
7 January 1887 both contain cipher `j` only inside apparent private initial
groups (`7yj` and `y.j.7`). They prove the same unknown plaintext initial in
opposite order, but not its identity. Guessing that it is literal `J` would
violate the exact-system requirement, so those two ads remain unresolved.

No external dictionary or codebook is involved.

## Eligibility and retained sources

All eleven records had initial status `unsolved` in the immutable
`archive/records.jsonl`. `solve_2f.py` checks all statuses and all image
hashes before decoding.

- Original source clippings: `archive/1886` through `archive/1889`
- Exact image hashes: `source-sha256.txt`
- Image-checked diplomatic ciphertext: `transcription.tsv`
- Reproducible verifier and decoder: `solve_2f.py`
- Exploratory substitution recovery: `crack_2f.py`
- Retained locating OCR for every source-unsolved 1886–1889 clipping:
  `adjacent_ocr/`

The OCR is only a locating aid. The authoritative ciphertext was read from
the source images.

## Recovered table

Ciphertext to plaintext:

| Cipher | Plain | Cipher | Plain | Cipher | Plain |
|---|---|---|---|---|---|
| `0`, `o` | r | `1` | m | `2` | o |
| `3` | d | `4` | a | `5` | l |
| `6` | b | `7` | s | `8` | i |
| `9` | u | `b` | n | `g` | p |
| `h` | j | `i` | q | `k` | v |
| `m` | e | `n` | g | `q` | z |
| `s` | x | `v` | t | `x` | y |
| `y` | f | `z` | c | `j` | unresolved |

The rare cells do not rest on statistical guesses:

- `q→z`: `8b38i9mq` → `indiquez`
- `s→x`: `km9s` → `veux`
- `x→y`: `602xm` → `broyé`
- `y→f`: `y49vm` → `faute`
- `n→g`: `52bn` → `long`
- `h→j`: the repeated `v29h2907` → `toujours`

## Mechanical output and conservative readings

The code lines below are character-for-character substitutions. They retain
the correspondents' abbreviations, erroneous cipher glyphs, and private
shorthand. Square brackets supply omitted letters; parentheses flag an
apparent wrong or extra deciphered letter; question marks are unresolved.

### 22 January 1886 — `2Fev` — solved

`paris impossible veux vou voir indiquez jour serez seule orlean pitie ai ete surpri sui aussi broye que vou coeur reste le meme`

> Paris impossible. Veux v[ous] voir. Indiquez jour. Serez seule [à]
> Orléan[s]. Pitié. Ai été surpris. Sui[s] aussi broyé que v[ous]. Cœur
> reste le même.

“Paris is impossible. I want to see you. Tell me the day. You will be
alone in Orléans. Have pity. I was surprised. I am as crushed as you are.
My heart remains unchanged.”

### 7 March 1886 — `2F` — solved

`mmardon de tout mon coeur brise tendre bais`

> (mm)ardon de tout. Mon cœur brisé. Tendre[s] bais[ers].

The opening should be *pardon*, but the printed cipher has two leading
plaintext `m`s where the single plaintext `p` should be. “Forgive everything.
My broken heart. Tender kisses.”

### 8 May 1886 — `2F` — solved

`sbmeur vene p me tram dev anbon par deses`

The literal stream securely reproduces the same table but remains compressed
and locally corrupt. Only fragments such as `ven[e...]`, `me`, `par`, and
`déses[...]` are safe; no fluent plaintext is manufactured here.

### 15 May 1886 — `2F` — unresolved

`me des p ref ven efri verit p r n mad sf? bi frul`

The `?` is cipher `j`, in the apparent three-initial group `sf?`. This ad
remains unresolved until that cell is proved.

### 7 January 1887 — `F` — unresolved

`prene xef posf res burau mad lain initi f ? s`

> Prene[z] ?xef?. Pos(f)[te] res[tante]. Bur[e]au Mad[e]lain[e].
> Initi[ales] F. ?. S.

This strongly confirms the same system and shows the unknown initial in the
permuted group `F. ?. S.`, but it still does not identify it. The ad remains
unresolved.

### 25 January 1887 — `2` — solved

`si ne trouv preti vndr seul cmer seo pro ne l amene p a or larm m trami t crul ap long sep pro bls`

> Si [je] ne trouv[e] ... V[ien]dr[ai] seul. ... Ne l'amène p[as] ...
> long[temps] ... prob[ablement].

The private abbreviations prevent a continuous reading, but `si ne trouv`,
`seul`, `ne l'amène`, `long`, and `probls` independently verify the table.

### 25 January 1887 — `2F` — solved

`coeurtoujours meme irai vous voir seul ounon suivant possible recu letftre tendr souven`

> Cœur toujours même. Irai vous voir, seul ou non, suivant possible.
> Reçu lettre. Tendre[s] souven[irs].

“My heart is still the same. I will come see you, alone or not, as possible.
I received the letter. Tender remembrances.” The printed ciphertext contains
an extra `y→f` inside *lettre*, mechanically *letftre*.

### 20 April 1888 — `2F` — solved

`d mri san let p ourq ftan d mal oub der prg e`

The safe skeleton contains `san[s] let[tre]`, `pourq[uoi]`, and `mal`; the
rest is retained literally because the private compression and several
apparent cipher errors do not permit a responsible continuous reading.

### 6 January 1889 — unlabelled — solved

`dem expli timb par f ig rejoltee pas faute`

> Dem[ande] expli[cation]. Timb[re] par F.ig[aro]. ?rejoltee?. Pas
> [ma] faute.

“Request for an explanation. Stamp through *Le Figaro*. ?...?. Not my
fault.” The uncertain word mechanically reads `rejoltee`; it may contain a
wrong cipher glyph. Three days later the paired `2F` notice explains that the
stamp was misplaced accidentally.

### 9 January 1889 — `2F` — solved

`timbre mal mis par acciden tendre baisers`

> Timbre mal mis par acciden[t]. Tendre[s] baisers.

“The stamp was put in the wrong place by accident. Tender kisses.”

### 6 June 1889 — `2F` — solved

`v x sup ven a v mardi desir cons direc import`

> V. X. Sup[...]. Ven[ez] à V. mardi. Désir[e] cons[...].
> Direc[tion] import[ante].

This is telegram-like private shorthand. The clear run `mardi désir cons
direc import` and the same rare `s→x` cell establish the system even though
the expansions are not recoverable with certainty.

## Reproduction

Run:

```sh
python3 workbench/2f/solve_2f.py
```

The verifier must report 11 eligible/hash-checked records, nine with complete
observed-glyph coverage, and two excluded because of cipher `j`.
