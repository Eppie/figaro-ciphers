# Numbered series 1–9 — December 1886 to January 1887

Status: the nine source identities are confirmed. The exact substitution is
independently established by the 22-ad E series, which uses the same key.
Several messages remain partial because the available transcriptions contain
ambiguous glyphs and the writers abbreviate heavily.

Sources:

1. `../../archive/1886/18861230-1.jpg`
2. `../../archive/1887/18870101-2.jpg`
3. `../../archive/1887/18870104-3.jpg`
4. `../../archive/1887/18870108-4.jpg`
5. `../../archive/1887/18870111-5.jpg`
6. `../../archive/1887/18870113-6.jpg`
7. `../../archive/1887/18870118-7.jpg`
8. `../../archive/1887/18870120-8.jpg`
9. `../../archive/1887/18870121-9.jpg`

## Recovered key

Cipher to plaintext (symbols occurring in these messages and the E series):

```text
0→l  1→b  2→f  3→c  4→d  5→i  6→e  7→a  8→m
a→g  b→p  c→n  d→k  e→r  f→t  g→y  h→w
j→v  m→h  n→j  p→u  r→o  s→q  t→s
```

Contextual filling on imperfect transcriptions can suggest `4` as an `i`
homophone and `1` as an `s` homophone; both readings are wrong. The E
corpus proves `4→d` (`46t→des`, `4p→du`, `45e7→dira`) and `1→b`
(`170→bal`, `173d→back`, `1rcn→bonj[our]`). It also proves `j→v`
(`j6c5e→venir`, `j56→vie`). Printed `0` can look like lowercase `o` in OCR.
See `../e/README.md` for the independent checks in both French and English.

Anchors which establish the bulk of the key:

- `brpe → pour`
- `fr5 → toi`
- `f7586 → t'aime`
- `be68 b6ct → prem[ière] pens[ée]`
- `3m6e5 → chéri`
- `785 → ami`
- `sp6 → que`
- `58brtt → imposs[ible]`
- `tr5e → soir`
- `3rcf5cp6 → continue`
- `frc 87e → ton mar[i]`
- `6brp → épou[x]`
- `nr05 → joli`
- `1rcn → bonj[our]`

`solve_numbered.py` preserves source-like transcriptions and prints only the
literal mechanical substitution. It intentionally leaves unknown symbols in
braces.

## Candidate readings

### 1 — 30 December 1886

Cipher:

> 87 be68 b6ct brpe fr5 87 268 74 n6 f7586 87 f50.

Reading:

> Ma prem[ière] pens[ée] pour toi ma fem[me] ad[orée] je t'aime ma Til.

`Til` is probably a pet name, perhaps for Mathilde, but that identification is
not established.

### 2 — 1 January 1887

Cipher:

> frc 87e f681 360 46 frpt frpt sp5 f758 06 bopt.

Partial reading:

> Ton mar[i] t'embr[...] cel[le] de tous, tous, qui t'aim[e] le plus.

The middle three groups remain unresolved.

### 3 — 4 January 1887

Cipher:

> f63e 3m nrpe 8r5 87 268 74 ape 06f 86e3 f7586.

Candidate:

> T'écr[...] ch[...] jour, moi, ma fem[me] ad[orée], `[gur?]` let[tre]. Merc[i].
> T'aime.

Some grouping and punctuation are editorial.

### 4 — 8 January 1887

Cipher:

> 8rc 74 f6cj 87 be68 b6ct 7p 87f 87 f50 06167p.

Candidate:

> Mon ad[orée], t'env[...], ma prem[ière] pens[ée] au mat[in], ma Til,
> le beau...

The final group is mechanically `lebeau`; its continuation or intended
attachment is not present in the clipping.

### 5 — 11 January 1887

Cipher:

> 1rcn 874 6f 3m6e 6brp n6 jl 7536 7 074 87 j56.

Partial candidate:

> Bonj[our] `[mai?]` et cher épou[x], je `[?]` aime à `[l'ai...?]` ma vie.

The final `j56 → vie` is mechanically secure. The apparent conflict in
message 4 comes from reading an abbreviated `t'env[...]` as *tendre*.

### 6 — 13 January 1887

Cipher:

> 87 b6f 268 n6 f68 75c sp6 8rc 785 3m6e5 15 nr05.

Reading:

> Ma pet[ite] fem[me], je t'em[brasse] ain[si] que mon ami chéri, si joli.

The source-like transcription has `15 → bi` at the penultimate group; *si* is
the contextual reading and implies that the first glyph was misread or
misprinted for cipher `t`.

### 7 — 18 January 1887

Cipher:

> Crc n63e 1 7c3 a4e f61b brpes, n6 f74 87 f50 3m6.

Mechanical reading:

> Non jecr b anc gdr tebp pourq, je tad ma til che.

This clipping needs a fresh image transcription before its abbreviations can
be expanded safely.

### 8 — 20 January 1887

Cipher:

> 8rfm 500 f5 j b7t e54 b6f ep6 rp 3rcf5cp6 b1ef.

Mechanical reading:

> Moth ill ti v pas rid pet rue ou continue pbrt.

The English `moth[...]` and French `pas`, `rue`, and `continue` fit the
code-switching seen throughout the related E series, but the compressed
message needs a cleaner reconstruction rather than contextual filling.

### 9 — 21 January 1887

Cipher:

> 58brtt e6j f6e 1rpo opc4 tr5e e5 ae7j 63e o 74.

Mechanical reading:

> Imposs rev ter boul lund soir ri grav ecr l ad.

Secure expansions include `imposs[ible]`, `rev[oir]`, `lund[i]`, `soir`,
`grav[e]`, `écr[is]`, and `ad[orée]`.

No candidate plaintext has been written back into the source archive.
