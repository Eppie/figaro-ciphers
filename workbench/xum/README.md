# The XUM family (1894–1896)

## Result

**All seven source-unsolved XUM/Xum advertisements are solved.** The system,
recovered without external material, is:

> **A class-preserving double Caesar on the traditional 25-letter French
> alphabet without w: vowels shift two places forward along the row
> `a e i o u y`, consonants shift two places backward along the row
> `b c d f g h j k l m n p q r s t v x z`; both rows wrap.**

Because vowels stay vowels and consonants stay consonants, the ciphertext
remains pronounceable — the family's visual signature (`Idolosokizfopuojo`,
`gyaplijbaqikobu`). Of the 140 cipher letters, 139 re-encipher exactly; the
single residual is one printed `g` where the key requires `y`. Clear French
abbreviations frame the cipher runs and pass through untouched.

## Eligibility and source control

- Source: `archive/records.jsonl`, identifiers `XUM` and `Xum` (the archive's
  casing varies): exactly seven records, all source-unsolved.
- `solve_xum.py` asserts the dossier's record set equals that eligible set,
  re-hashes every image against `source-sha256.txt` and the manifest, checks
  key coverage of every observed cipher letter, and reproduces each printed
  message character for character.
- Transcriptions in `transcription.tsv` are diplomatic and image-checked at
  7–10× zoom. `<...>` wraps the printed clear material. Independent corpus
  pass-b files record these checks; pass-a files for `18950813-Xum` and
  `18950910-Xum` are also filed.

Two corpus pass-a readings did not survive re-inspection (adjudications
filed): `18940207-XUM` fifth cipher glyph is dotted `i` (`gomipq`, not
`gomjpq` — agreeing with the source database's own note), and the
`18950729-XUM` run is fifteen letters (`Naeirujkylikyap`, no second `l`).

## The exact system

Enciphering tables (deciphering reads them backward):

```
vowels      a e i o u y      consonants  b c d f g h j k l m n p q r s t v x z
+2          i o u y a e      -2          x z b c d f g h j k l m n p q r s t v
```

Diagnostic cells pin both rows and the no-w convention: `x→t` (*doux* →
`byat`), `z→v` and `b→x` are forced by the wrap of the 19-consonant row, and
the vowel row must include `y` for `o→y` (*toi* → `ryu`, *amour* → `ikyap`)
and `y→e` (*qu'y* → `nae`).

## Readings

The one enciphering slip is flagged `(x)`; everything else is exact.

**Wednesday 7 February 1894** (`18940207-XUM`)

- CT `Rl.Cm.Rb.F gomipq isozryu kylbyatrpoqyp`
- PT « Rl. Cm. Rb. F — Je pars avec toi, mon doux trésor. »
- *[private initials] — I leave with you, my sweet treasure.*

**Saturday 24 February 1894** (`18940224-XUM`)

- CT `Rcvr. l. 46,49. Gosuqisozrgu kylzfopik,yap.`
- PT « Recevr[ez] l[ettres] 46, 49. Je vis avec t(o)i, mon cher amour. »
- *You will receive letters 46, 49. I live with you, my dear love.*
- The printed `g` of `isozrgu` yields `j` where *toi* requires `o` (cipher
  `y`): the family's one slip, a written y taken for g. The comma inside
  `ik,yap` falls mid-word (*amour*) and is print noise.

**Monday 29 July 1895** (`18950729-XUM`)

- CT `Naeirujkylikyap ? Ecr,m.à E. pr.l.8.Rép.p.F.`
- PT « Qu'y a-t-il, mon amour ? Écr[is]-m[oi] à E. p[ou]r l[e] 8. Rép[onse]
  p[ar] F. »
- *What is the matter, my love? Write to me at E. for the 8th. Reply via F.*

**Tuesday 30 July 1895** (`18950730-XUM`)

- CT `Idolosokizfopuojo.8.et apr.Av.écr. hr. R.l.l.`
- PT « À Genève, ma chérie, le 8 et apr[ès]. Av[ant], écr[is]. hr. R.l.l. »
- *In Geneva, my darling, the 8th and after. Before then, write. [private]*

**Tuesday 13 August 1895** (`18950813-Xum`)

- CT `j.ss malh.Ecr.m.enc.Orbuqryar.Idolos.A.t.m`
- PT « J[e] s[ui]s malh[eureux]. Écr[is]-m[oi] enc[ore]. Et dis tout. À
  Genèv[e]. À t[oi]. M. »
- *I am unhappy. Write to me again. And tell everything. In Geneva. Yours. M.*
- `Idolos` = *à Genèv[e]* truncated, the same word that opens the 30 July
  message — the correspondents' own cross-check on the key.

**Tuesday 10 September 1895** (`18950910-Xum`)

- CT `Tu m'oub.— Ozpupiumip gyaplijbaqikobu.`
- PT « Tu m'oub[lies]. — Écrirai par journal du samedi. »
- *You are forgetting me. — Will write via Saturday's journal.*

**Saturday 29 February 1896** (`18960229-XUM`)

- CT `Qu'y a-t-il ? Jisopuro. j. t. sup. Golosuqmiq.`
- PT « Qu'y a-t-il ? La vérité, j[e] t[e] sup[plie]. Je ne vis pas. »
- *What is the matter? The truth, I beg you. I am not living.*
- The clear opening repeats, word for word, the enciphered question of
  29 July 1895 (`Naeirujkylikyap` = *qu'y a-t-il mon amour*).

## How the key was recovered

1. Repeat-offset analysis ruled out every periodic key: `isozr` recurs at
   letter offsets 6 and 7, and `yap` at three different residues, which is
   only consistent with a monoalphabetic layer over solid runs.
2. `crack_xum.cpp` (multithreaded annealing, French quadgrams from
   `research/sources/corpora/monte-cristo-t1/`) converged to a near-key with
   *départ*, *écrirai* and *chérie* legible.
3. Polishing that key against the cross-ad repeats (`idolos` twice,
   `kyl…yap` three times, `zfop` twice) forced *mon amour*, *mon doux
   trésor*, *à Genève* — and the completed key turned out to be the two-row
   ±2 structure above, confirming itself on every remaining word.
4. Every plaintext word re-enciphers exactly (13/13 runs, 139/140 letters).

The family has no source-solved records.

## Reproduction

```sh
python3 workbench/xum/solve_xum.py        # deterministic verifier + decipherer
clang++ -O3 -std=c++17 -pthread -o crack_xum workbench/xum/crack_xum.cpp
./crack_xum research/sources/corpora/monte-cristo-t1/pg17989.txt MONO
```
