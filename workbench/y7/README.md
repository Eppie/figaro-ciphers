# Y7 series (1889–1894): 3 source-unsolved advertisements solved

Status: **the three opening advertisements are solved**. The
other 90 were already marked solved in the source archive and are excluded
from this dossier and from further cryptanalysis.

The retained family dossier records two exact cipher systems, followed by
occasional notices with no encryption:

| Mode | Advertisements | Dates |
|---|---:|---|
| Caesar shift over 25 letters | 3 | 8, 11, and 15 November 1889 |
| Mirror alphabet over 25 letters | 82 | 6 December 1889–21 February 1894 |
| No cipher; abbreviated French | 8 | 22 June 1892–14 August 1894 |

The modes total 93. The eight clear notices are individual, interspersed
exceptions rather than a single final transition; encrypted notices recur
after the first clear pair.

## System 1: the first three advertisements

Use the traditional 25-letter French alphabet with `w` omitted:

```text
alphabet: abcdefghijklmnopqrstuvxyz
cipher:   abcdefghijklmnopqrstuvxyz
plain:    opqrstuvxyzabcdefghijklmn
```

To decipher, advance by 14 places in that alphabet. Equivalently, encryption
advances by 11. All observed non-noise mappings agree with this exact Caesar
shift. Useful anchors from the long 11 November advertisement are:

```text
fd fdte f elh  → tr tris t sav
Bldftd lbdpe   → Partir apres
Hapg ldo       → Voeu ard
Ytx fpzo 3lt   → Mil tend bai
```

With the correspondents' expansions, the last three pairs are “Partir
après,” “Vœux ardents,” and “Mille tendres baisers.” The initial fragment
reads “Très trist[e] …” and the ending reads:

> Partir après. Vœu[x] ard[ents]. Tris[te] anniv[ersaire]. N['ose]
> env[oyer] … Mil[le] tend[res] bai[sers].

English:

> “Leave afterward. Ardent wishes. A sad anniversary. I dare not send
> … A thousand tender kisses.”

The mechanical readings of all three opening notices are retained in
`early-transcriptions.tsv`. They contain severe private abbreviation and at
least one apparent enciphering or printing accident (`ggdt → uuri`), so
unforced expansions are deliberately not presented as certain plaintext.
That local uncertainty does not affect identification of the exact shift.

## System 2: the remaining encrypted notices

Reverse the same 25-letter alphabet:

```text
cipher: abcdefghijklmnopqrstuvxyz
plain:  zyxvutsrqponmlkjihgfedcba
```

Thus:

```text
a↔z  b↔y  c↔x  d↔v  e↔u  f↔t
g↔s  h↔r  i↔q  j↔p  k↔o  l↔n
m↔m
```

The table is reciprocal, so encryption and decryption are identical. `W`
does not belong to the alphabet. The newspaper also prints `3` as an
alternate glyph for the self-enciphering `m`; it is not a digit-bearing
cipher layer. This explains recurring OCR forms such as `3zn` for cipher
`mzn`, which deciphers to `mal`.

Anchors spanning the run include:

```text
vugkn          → desol[é]
fh qli         → tr[ès] inq[uiet]
nuf J H        → let[tre] p[oste] r[estante]
Fzxr uxh       → Tâch[e] écr[ire]
xklpeh hudul   → conjur[e] reven[ir]
fh 3znr        → tr[ès] malh[eureux]
Vugkn 3znzv    → Désol[é], malad[e]
```

### Representative messages

**31 December 1889**

> Désespéré de vous abandonner. Souhait ardent [pour le] nouvel an pour
> tous ceux que j'adore. Soyez plus heureuse que celui dont vous tuez
> le bonheur.

English:

> “Desperate at having to leave you. An ardent New Year's wish for
> everyone I love. May you be happier than the man whose happiness you
> are destroying.”

**20 February 1891**

> Ni cœur ni honneur. Ingratitude et égoïsme complets. Meilleurs
> souhaits au petit B., que j'aime malgré votre impardonnable conduite.

English:

> “Neither heart nor honor. Complete ingratitude and selfishness. Best
> wishes to little B., whom I love despite your unforgivable conduct.”

**6 November 1892**

> Vous rejure devant Dieu [que je suis] innocent. Infâme calomnie. [Je
> vous] adore pour toujours. Soyez heureuse si vous pouvez vous parjurer
> sur votre enfant.

English:

> “I swear to you again before God that I am innocent. A vile slander.
> I will love you forever. Be happy, if you can perjure yourself on
> your child's life.”

## The eight unenciphered notices

These dates contain only aggressively abbreviated ordinary French:

```text
1892-06-22  1892-06-23  1893-03-27  1894-02-05
1894-03-09  1894-03-31  1894-04-24  1894-08-14
```

For example, the last says:

> Vœu[x] sinc[ères] p[our] vot[re] bonh[eur], malgr[é] le mal q[ue]
> v[ou]s m'av[ez] f[ait].

English:

> “Sincere wishes for your happiness, despite the harm you have done
> me.”

“No cipher” is an exact system determination for these records.

## Independent recovery and retained material

The 82-message substitution was first recovered independently from the local
OCR with simulated annealing trained on the retained 1883 Larousse OCR. The
output immediately exposed the 25-letter mirror alphabet; it was then checked
against original images. The three earlier notices were separated because
that key failed on them. A second abbreviation-aware experiment
(`crack_early.py`) exposed their Caesar reading, which was recognized as an
exact shift over the same alphabet without `w`.

Run:

```sh
python3 workbench/y7/solve_y7.py
python3 workbench/y7/solve_y7.py --show-ocr
python3 workbench/y7/crack_early.py --caesar-only
```

`solve_y7.py` implements both exact keys, checks source counts and
classifications, and contains image-checked regression anchors.
`crack_early.py` preserves the discovery experiment; it is not the
authoritative decoder. Bulk first-pass OCR is retained in `ocr/` only as a
locating aid; `decoded-ocr.txt` preserves the corresponding mechanical
outputs, including their visible OCR blemishes.

All 93 original clipping images are retained under `archive/1889/` through
`archive/1894/`. `source-sha256.txt` inventories them by SHA-256. No candidate
plaintext has been written into the immutable archive snapshot.
