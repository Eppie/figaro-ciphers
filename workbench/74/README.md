# The "74"/"47" series (1879–1884)

## Result

**All 28 source-unsolved advertisements of this series are solved.** They use,
seven years earlier, **exactly the fixed mixed
digit/letter substitution established for the 1886–1889 2F family in
[`../2f/`](../2f/)** — the same couple's correspondence reaching back to
March 1879. No external material is involved. The series adds two key cells
the 1886 ads never exercised, each verified on several independent words:

```
l -> h   (dimanche, tache, souhaits, bonheur, huit, trois heures, "his")
j -> k   ("Jack", "kisses")
```

Most of the ads are unlabelled and signed with the cipher pairs `74.` = *sa*
or `47.` = *as*; three carry printed labels (`4`, `H.`, `2 Fév.`) and the
last, of 6 November 1884, is labelled `2F.` — the label under which the
already-solved 1886 series then continues.

## Eligibility and source control

- All 28 records are `unsolved` in `archive/records.jsonl`; most have empty
  identifier fields, so the family is scoped by the explicit record list in
  `solve_74.py` (asserted against statuses and SHA-256 hashes of every
  clipping, in both `source-sha256.txt` and the archive manifest).
- Membership was enumerated mechanically: `crack_74_sweep.py` decodes every
  built corpus transcription with the key and ranks by French quadgram
  score; members separate from non-members by a clean margin. One further
  member (`18791230-4`) was found by screening the untranscribed unsolved
  records of 1879–1885; its corpus pass a is filed. The similarly
  labelled `4747` trio of late 1879 uses a different (numbered-alphabet)
  system and is **not** part of this family; it is solved separately in
  [`../4747/`](../4747/).
- Transcriptions in `transcription.tsv` are diplomatic and were checked
  strip by strip against the clipping images. Eleven corpus pass-a readings
  did not survive re-inspection (corrections filed as pass b +
  adjudication); the decisive ones are letter `l` misread as digit `1`
  (`9bml`, `l98v`, `3814bzl`, `v028lm90` — the l→h cell), `Z`/`O` capitals
  misread as digits, `1m0z0m38` (no phantom `1`: *mercredi* exact),
  `z2904nm` (*courage* exact), and `483m048` (*aiderai*).

## The system

The [`../2f/`](../2f/) key verbatim, plus the two new cells:

```
cipher  0/o 1 2 3 4 5 6 7 8 9  b g h i k m n q s v x y z  l  j
plain    r  m o d a l b s i u  n p j q v e g z x t y f c  h  k
```

Typography note: the compositors' `l` and `1` are near-identical in this
face; the key keeps them distinct (`1` = *m*, `l` = *h*) and every disputed
instance was settled against the image at zoom.

## Readings

Notation follows Didier Müller: `[...]` encloses letters or words we
supplied, `(x)` gives the correct letter in place of one the cipher got wrong,
`?...?` encloses an incomprehensible passage. Mechanical output is in
`solve_74.py`; English words are the correspondents' own.

| Date | Reading |
|---|---|
| 1879-03-18 | « Arriverai mercredi une h[eure] ou tr[o]i[s]. Plus tend[re]. B[aisers]. as. mi. » |
| 1879-04-10 | « Courag[e] e[t] mon coeur vous sui[v]r[a]. as. » |
| 1879-04-20 | « Pas invité dimanche. Minuit et demie probabl[e]. sa. » |
| 1879-08-10 | « All your Jack. All mis[s] … all his kisses. as. » *(English)* |
| 1879-08-25 | « Dinard dim[anche] et lund[i]. Mil[le] tendress[es], cares[ses] et bais[ers]. sa. » |
| 1879-10-11 | « Ai livré tâche. Aller Paris. Courage. Je t'adore. as. » |
| 1879-10-15 | « (E)spère t'embras[ser] samedi troi[s] heur[es]. Cares[ses] et bais[ers]. sa. » |
| 1879-10-29 | « Perdu un peu. T'adore. Brûle te prouver. Paris. as. » |
| 1879-11-19 | « À samedi, vilaine. Je t'enlace et t'adore. Mil[le] b[aisers]. sa. » |
| 1879-12-03 | « Courag[e]. Bientô[t] nos cares[ses], bais[ers], enlacem[ents]. T'ad[ore]. sa. » |
| 1879-12-30 | « Ma femme adorée, ma première pensée, mon coeur, ma vie, mes souhaits, mes rêves de bonheur. as. » |
| 1880-01-28 | « Espère vendr[edi] et samedi. Tend[resses]. Cares[ses]. Baiser[s]. sa. » |
| 1880-03-19 | « Si écri[s] rien, irai mardi. Only. Courag[e]. Tend. bai. as. » |
| 1880-04-14 | « Ferai ce que voudrez dima[nche]. Imposs[ible] le 25. Souven[ir]. sa. » |
| 1880-04-25 | « Bloi[s] imposs[ible]. Regret. Indiquez deu[xième] nuit. Am[itiés]. sa. » |
| 1880-05-30 | « Libre quand tu voudras. Profonde adoration. sa. » |
| 1880-08-27 | « Bloi[s] impossibl[e] avan[t] le huit. Écrivez. Mil b. sa. » |
| 1881-02-02 | « Plus doux souvenir et tendres baisers. » *(label 2 Fév.)* |
| 1881-04-25 | « Dimanch[e] j'espère. Courage. Jou[r?]. Aiderai. Amit[iés]. as. » |
| 1881-05-28 | « Dimanch[e] Derby avec Rolan[d]. Regrets du coeur. sa. » *(the Prix du Jockey Club ran the following day, Sunday 29 May 1881)* |
| 1881-06-05 | « Visite jour semble impossib[le]. Que faire : symp[athie]. as. » |
| 1881-06-09 | « Serai sous fenêtre jeudi minuit. Souvenir. sa. » |
| 1881-07-04 | « Sui[s] en inspection. Mardi imposs[ible]. Très prob[able]. Am. a s. » |
| 1881-07-14 | « Inspect[ion] et affair[e] mauvai[s]. Vai[s] pa[s] mal. Souven[ir]. sa. » |
| 1881-10-19 | « Gar[e] si[x] [h]eur[e] trent[e], vendred[i] ou samed[i]. Écrive[z]. Ba[isers]. sa. » |
| 1881-11-07 | « Doux souvenir, tendres baisers. My own. sa. » *(cipher `2kkb` = o‑v‑v‑n, the doubled v standing for w)* |
| 1882-01-09 | « Lundi minuit si je puis. M[e] pardonne. Mil. Bais. as. » |
| 1884-11-06 | « Vou[s me] trompez cruellemen[t]. Adieu. Désespér[é]. Bais[ers]. » *(label 2F.)* |

The arc runs from « ma femme adorée … mes rêves de bonheur » (December 1879)
through assignations (« serai sous fenêtre jeudi minuit », « gare six heure
trente »), his tours of inspection and race days, to the bitter 1884 close
« vous me trompez cruellement, adieu, désespéré » — after which the same
key resumes under the 2F label in 1886 in the ads solved in `../2f/`.

## Slip audit

Residual cells, each left as printed: `him` (mechanically *jqe t'adore*, intrusive
glyph), leading `N` for `m` (*espère*, 1879‑10‑15), `b` for `g` (*Paris*,
1879‑10‑29), `s` for `3` (*tenxd*, 1880‑01‑28), `3` for `s` (*doudx*,
1881‑02‑02 — the reverse confusion; 1881‑11‑07 prints `329s` = *doux*
exactly), `6` for `b` (*mibnuit*), `4` for `2` (*saouvenir*), `1` for
`g` (*mpardonne*), and the recurring spelled `gue`/`guand` for
*que*/*quand* — the correspondent's own orthography, printed identically
twice. In 1880‑04‑14 the reading « le 25 » takes the digits literally: the
25th was indeed the following Sunday.

## How the family was found

Structural resemblance between the corpus transcriptions of these
unlabelled ads and the solved 2F material (`729kmb80` = *souvenir*,
`6487` = *bais*) suggested testing the 2f/ key directly; the whole-corpus
sweep (`crack_74_sweep.py`) then enumerated the membership mechanically and
the residual words forced the two new cells. The 2f/ key is this project's own
recovery.

## Reproduction

```sh
python3 workbench/74/solve_74.py         # deterministic verifier + decipherer
python3 workbench/74/crack_74_sweep.py   # membership sweep (run from repo root)
```
