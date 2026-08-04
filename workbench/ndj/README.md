# NDJ — two advertisements, June 1879

## Result

Both source-unsolved NDJ advertisements use exactly the fixed mixed-symbol
substitution independently established by the 40 later
[`DIA/DIAb/DJA`](../dia_dja/) notices of 1879–1883:

```text
cipher: , 0 1 2 3 4 5 6 7 8 9 d e f i j n
plain : l r e t n c i u d o p m g e z s a
```

The NDJ clippings exercise fourteen of those cells (all except `e`, `f`, and
`i`). Every observed cell is therefore fixed by the much longer reference
corpus, rather than inferred from these two short and partly malformed texts.
The link is also visible directly in several long NDJ groups:

```text
205j21       -> triste
1405j        -> écris
dn075        -> mardi
0513         -> rien
n5d10n53j5   -> aimer ainsi
n7801        -> adore
```

No external book or codebook is involved. The exact system and all observed
glyphs are secure, so both advertisements count as solved even though private
shorthand, apparent setting errors, and the clipped right edge prevent a
complete normalized plaintext.

## Eligibility and source control

- Included: [`18790603-NDJ`](../../archive/1879/18790603-NDJ.jpg) and
  [`18790606-NDJ`](../../archive/1879/18790606-NDJ.jpg), exactly the archive's
  two records whose printed identifier is `NDJ`.
- Initial source status: 2/2 `unsolved`; the archive contains no source-solved
  NDJ record.
- Both source JPEGs reproduce their archive and dossier SHA-256 values.
- `transcription.tsv` was checked against the original clippings. In the
  3 June image, the first printed notice reaches the retained clipping's right
  edge immediately after `051`; no final `3.` is visible. The `n` needed to
  read the natural expansion *rien* is supplied only at the plaintext layer.
- The repeated `N. D. J.` at the start of the second line on 3 June marks a
  second printed notice in the same clipping, retained as `¶` in the
  transcription.

Run `python3 workbench/ndj/solve_ndj.py` to recheck eligibility, hashes,
observed-glyph coverage, the cross-family anchors, and the literal outputs.

## Literal and conservative readings

Printed spaces in this system are unreliable, and comma is itself the cipher
symbol for plaintext `l`; an ordinary printed comma can therefore be
ambiguous. The deterministic output maps every occurrence mechanically:

```text
1879-06-03
darte p. triste. ecris a camprail rie
olean mardi etl eldrdi. ole tladore.

1879-06-06
rien. p ulou el aimerainsi pl mouptiee.
```

Only the secure continuous runs are normalized below. Question marks retain
material that is not intelligible rather than silently regularizing it.

### 3 June 1879, first notice

> ?Darte P.? Triste. Écris à Cam(b)rai, rie[n].

> ?Darte P.? Sad. Write to Cambrai, nothing.

`4nd90n5` mechanically gives `camprai`; the geographical reading *Cambrai*
requires the printed `9` (`p`) to stand in error for an otherwise unobserved
`b` cell. The clipping then ends after cipher `051` (`rie`), so the final
`n` is supplied from the otherwise complete word and marked `[n]`.

### 3 June 1879, second notice

> ?Olean? mardi et ?eldrdi?. ?Ole tladore?.

> ?Olean? Tuesday and ?eldrdi?. ?Ole tladore?.

Only *mardi et* is normalized. The surrounding strings may be names, private
shorthand, or badly set text; the exact table does not make them ordinary
French.

### 6 June 1879

> Rien. ?P ulou el? Aimer ainsi ?pl mouptiee?.

> Nothing. ?P ulou el? To love this way ?pl mouptiee?.

The continuous group `n5d10n53j5` securely divides as *aimer ainsi*.
The remaining groups are left literal because they do not support a unique
restoration.

## Recovery path

The mixed digits and letters initially suggested the contemporary `74/47`
series, but its independently known key failed on NDJ. A strict French
substitution search then repeatedly exposed *triste*, *écris*, and *rien*
while leaving the longer passages strained. A whole-corpus comparison found
the same rare alphabet and repeated groups in DIA/DIAb/DJA; applying that
already verified table produced all six anchors above and covered every NDJ
glyph. The unrestricted homophonic search was rejected because it merely
overfit the short texts and produced less coherent French.

Nothing has been written back to the immutable archive.
