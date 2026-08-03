# EU — four advertisements, September–November 1889

## Result

All four EU advertisements were initially source-unsolved. They use Atbash
on the traditional 25-letter French alphabet, which omits `w`, with two
numerical cells: cipher `3` represents plaintext `m`, and the one cipher `9`
represents plaintext `i`. The latter is a homophone of regular cipher `q`.

No external dictionary or codebook is involved. Every printed cipher glyph
is mapped, and the literal initials `T.`, `J.H.`, and `P.` are explicitly
excluded from substitution. All **four** advertisements are therefore solved.

## Eligibility and source control

- Immutable manifest: `archive/records.jsonl`
- Included records: `18890919-EU`, `18891015-EU`, `18891031-EU`, and
  `18891101-EU`
- Initial source status: 4/4 `unsolved`
- Source images: `archive/1889/*-EU.jpg`
- Image verification: 4/4 SHA-256 matches
- Image-checked diplomatic text: `transcription.tsv`
- Exact hashes: `source-sha256.txt`
- Deterministic decoder and audit: `solve_eu.py`

The four locating-OCR files remain in `workbench/2f/adjacent_ocr/` as part of
the retained source-unsolved 1886–1889 screen.

## Exact system

The alphabetic table is an involution:

```text
cipher: a b c d e f g h i j k l m n o p q r s t u v x y z
plain : z y x v u t s r q p o n m l k j i h g f e d c b a
```

Equivalently, the reciprocal pairs are:

```text
a<->z  b<->y  c<->x  d<->v  e<->u  f<->t
g<->s  h<->r  i<->q  j<->p  k<->o  l<->n
m fixed
```

In these ads plaintext `m` is consistently written as cipher `3`, not `m`.
The single cipher `9` is an alternate for plaintext `i`:

```text
3 -> m     9 -> i
```

These assignments are mechanical rather than statistical guesses:

- `3z` → `ma`
- `u3jn` → `empl[...]`
- `zyq3` → `abîm[...]`
- `qltz3` → `infâm[...]`
- `vu3` → `dem[...]`
- `huxnz3` → `réclam[...]`
- `93j` → `imp[...]`

## Mechanical output and conservative readings

Dots are the correspondents' abbreviated separators, not reliable sentence
boundaries. The code lines below preserve them. Square brackets expand only
secure omissions; parentheses flag a wrong deciphered letter; question marks
retain private shorthand.

### 19 September 1889

`As. l. T. tend. bais. pr. t. et. b. ma. pense. est. av. vs.`

> ?A.S.L.T.?. Tend[res] bais[ers] pr [pour] t[oi] et b[ébé]. Ma
> pensée est av[ec] v[ou]s.

“?A.S.L.T.? Tender kisses for you and the baby. My thoughts are with
you.” The opening initials and the expansion of standalone `b` remain
contextual rather than mechanical.

### 15 October 1889

`imp. empl. encr. abim. av. l. J.H. encr. ordin. Prud.`

> Imp[ossible d']empl[oyer l']encr[e] abîm[ée] av[ec] l[e] J.H.
> Encr[e] ordin[aire]. Prud[ence].

“It is impossible to use the damaged ink with J.H. Use ordinary ink. Be
careful.” The exact syntax around `J.H.` is compressed, but *encre abîmée*,
*encre ordinaire*, and *prudence* are secure.

### 31 October 1889

`desep infam imp perd p cour auc preu niez tour v obei aveug aur pl let J.H pars dem bai s`

> Désesp[oir] infâm[e]. Imp[ossible]. Perd[s] p[as] cour[age].
> Auc[une] preu[ve]. Niez tou(t). V[ous] obéi[ssez]
> aveug[lément]. Aur[ai/ez] pl[us de] let[tre(s)]. J.H. Pars dem[ain].
> Bais[ers].

“Terrible despair. Impossible. Do not lose courage. There is no proof.
Deny everything. Obey blindly. [I/you] will have more—or no more—letters.
J.H., leave tomorrow. Kisses.” French *plus* is ambiguous without the omitted
syntax. The ciphertext produces `tour` where `tout` is required; the reading
gives `tou(t)` and the wrong cipher glyph is recorded in the reading notes.

### 1 November 1889

`reclam troi l J.H auc enquet P courag`

> Réclam[e] troi[s] l[ettres], J.H. Auc[une] enquêt[e]. P. Courag[e].

“Request three letters, J.H. No investigation. P. Courage.” The exact
attachment of `J.H.` is private shorthand, but the mechanical reading and
system are unambiguous.

## Reproduction

Run:

```sh
python3 workbench/eu/solve_eu.py
```

The program verifies source eligibility, all four image hashes, complete
glyph coverage, the 25-letter involution, both numerical cells, and the
independent plaintext anchors. `crack_eu.py` retains the exploratory
quadgram recovery; `crack_eu_spaced.py` records the rejected assumption that
the printed dots were ordinary word boundaries.
