# The X family (1883–1892)

## Result

**Seven additional advertisements printed under the label `X.` are solved**,
under two systems recovered without external material:

- The five ads of **September–October 1892** use a **Gronsfeld (numeric
  Vigenère) with the key 1,2,3 on the traditional 25-letter French alphabet
  without w**, the key running continuously over the letters of the whole
  message: printed spaces and full stops are skipped, elision letters count.
  Stream position p (1-based) uses shift 1, 2 or 3 as (p−1) mod 3 = 0, 1, 2.
  Two messages each contain one skipped key step, localized exactly.
- The two ads of **July 1892** use the numerical alphabet already established
  in [`../yves/`](../yves/) (numbers 1–25 addressing the plaintext alphabet
  rotated by 14, printed letters passing in clear). The identical table
  strongly suggests the same correspondents continuing under a new label, and
  switching to the Gronsfeld that September.

The 1883 record under the same label rejects both systems and every short
numeric key tested; it remains **unresolved**. The 1893 `X`
record was already solved by the source and is excluded entirely.

## Eligibility and source control

- Source: `archive/records.jsonl`, identifier `X`: nine records, of which
  `18930728-X` is source-solved and out of scope.
- The dossier's record set is exactly the archive's eight source-unsolved `X`
  records; `solve_x.py` asserts this and re-hashes every image against
  `source-sha256.txt` and the archive manifest.
- Transcriptions in `transcription.tsv` are diplomatic and image-checked
  against zoomed crops; the printed label `X.` (and the dash after it in
  `18920908-X`) is outside the cipher; `¶` marks printed line breaks.
- Independent pass-b files recording these image checks, and adjudications
  for the three pass-a corrections below, are filed under `corpus/passes/`.

Three corpus pass-a readings did not survive re-inspection and are corrected
in this dossier (each settled at 8–10× zoom, with an adjudication filed):

| Record | Pass a | Image shows | Consequence |
|---|---|---|---|
| `18920908-X` | `v'djolh`, `ibvlhxh scl` | `v'djoh` (single h), `ibvlhxhscl` (one word) | *t'aime* and *fatiguerai* decipher exactly |
| `18920911-X` | `dsibov` | `dsihov` | *argent* deciphers exactly |
| `18920718-X` | `<tant>`, `<Pensée unique>` | `taut` (turned n), `Penséc` (worn sort) | printed-clear slips preserved |

## The Gronsfeld system (September–October 1892)

```
plain      a b c d e f g h i j k l m n o p q r s t u v x y z
shift 1    b c d e f g h i j k l m n o p q r s t u v x y z a
shift 2    c d e f g h i j k l m n o p q r s t u v x y z a b
shift 3    d e f g h i j k l m n o p q r s t u v x y z a b c
```

Diagnostic no-w cells: `x−2 = u` (*fatiguerai*, *vous*), `x−3 = t` (*t'aime*,
*toute*, *tendresses*), `y−3 = u` (*voud*, *vous*). Adjacent plaintext
letters collide under adjacent shifts, which is what defeated single-alphabet
readings: `xpxxf` = *toute* holds three x's for three different plaintext
letters (t, u, t), and word-initial doubles like `ppcf` = *onze* and
`ccltgut` = *baisers* are o/n and b/a pairs.

Because the key has period 3, identical words repeat identically exactly when
their stream offsets agree mod 3: `x'bkpf` (= *t'aime*) recurs at offsets 38
(after one key skip) and 20, both ≡ 2; the `xfpgsg` opening of *tendresses* /
*tendre(t)s* recurs at effective phase 2 in both messages.

**Key-stream skips.** `18920911-X` skips one key step between *toute* and
*tendresses*; `18921002-X` skips one inside *moi* (after its first letter).
Both are modelled explicitly in `solve_x.py`, which reproduces every printed
letter of the five messages character for character.

## Readings

Notation follows Didier Müller: `[...]` encloses letters or words we
supplied, `(x)` gives the correct letter in place of one the cipher got wrong,
`?...?` encloses an incomprehensible passage. Mechanical output is the exact
`solve_x.py` decipherment.

**Thursday 8 September 1892** (`18920908-X`)

- CT `Xqye gxsg dx...vrj v'djoh ug ibvlhxhscl quyt.`
- Mechanical `voud etre av...toi t'aime te fatiguerai psus.`
- Reading « Voud[rais] être av[ec] toi. T'aime. Te fatiguerai p(l)us. » —
  intended *plus*.
- *Would like to be with you. Love you. [But] would tire you more.* (Or, with
  the colloquial dropped *ne*: *…won't tire you any more.*)
- The `u` of `quyt` prints where `n` (= l+2) is required; an inverted n sort
  would produce exactly this, and the same u/n turn appears in clear in
  `taut` (July) — so *plus* is read with one flagged glyph.

**Sunday 11 September 1892** (`18920911-X`)

- CT `Txlt gxsgxbv kpv.. emctvgx fpzpkl vp sfx ¶ dsihov x'bkpf c'xpk xpxxf
  xfpgsgvtgv ccltgut.`
- Mechanical `suis etretat hot.. blaquet envoii un peu ¶ argent t'aime a'toi
  toute tendresses baisers.`
- Reading « Suis Etretat, hôt[el] Bla[n]quet. Envoie un peu [d']argent.
  T'aime. À toi toute. Tendresses, baisers. »
- *Am [at] Étretat, Hôt[el] Bla[n]quet. Send a little money. Love you. All
  yours. Tendernesses, kisses.*
- The Hôtel Blanquet was the famous Étretat house (the encipherer omits its
  n, as he omits letters elsewhere). *Etretat* deciphers exactly, 7/7. The
  final `l` of `fpzpkl` is i+3: the encipherer's eye slipped back and
  re-enciphered the i of *envoie*. The feminine « à toi toute » marks the
  Étretat writer as the woman of the pair.

**Friday 16 September 1892** (`18920916-X`)

- CT `tgubk uvg S....... ekpbpfig vpku ppcf jhvtht.`
- Mechanical `serai rue p....... dimanche soir onze heures.`
- Reading « Serai rue P……. dimanche soir onze heures. »
- *Will be rue P… Sunday evening, eleven o'clock.*
- Even the street initial is enciphered (printed S deciphers to P at its
  stream position); the seven full stops elide the rest of the name.

**Tuesday 27 September 1892** (`18920927-X`)

- CT `Ngudk epp... ofvxsgv xqyt clug ejgq bolukht.`
- Mechanical `merci bon... lettres vous aite bien amities.`
- Reading « Merci bon[nes] lettres. Vous aite[s] bien. Amitiés. » — *aite[s]*
  is the correspondent's phonetic spelling of *êtes*.
- *Thank you [for the] good letters. You are well. Best regards.*
- The formal *vous* and « amitiés » contrast with the *tu* of the other
  messages; this one likely addresses a different reader.

**Sunday 2 October 1892** (`18921002-X`)

- CT `Cgef vufu vbih nblt opk x'bkpf dhfp xfpgsgx.`
- Mechanical `bebe tres sage mzis moi t'aime been tendret.`
- Reading « Bébé très sage, m(a)is moi t'aime b[i]en. Tendre(s)[ses]. »
- *Baby [is] very good, but me loves you lots. Tendernesses.* (Child-voice
  report about the baby; *been* omits the i of *bien* in the encipherer's own
  draft.)

## The July 1892 pair (YVES numerical alphabet)

Numbers 1–25 address `opqrstuvxyzabcdefghijklmn` (the 25-letter alphabet
rotated by 14, exactly the `yves/` table); printed letters are plaintext.
Inside a digit run the correspondents read two digits when they form 1–25,
one otherwise; `14` (= c) versus `1·4` (= o r) is genuinely ambiguous and
both July ads resolve it by context to *adore*.

**Monday 18 July 1892** (`18920718-X`)

- CT `<Triste impossible> 16 144 207 16 <taut> 15 16 ¶ 14 19 15e 6c25d 4e
  <à> 15 204e. <Penséc unique> ¶ 6 1215 14e. 21e 1a4s 24e4c4e1520.`
- Mechanical `Triste impossible e cr iu e taut d e ¶ c h de tcnd re à d ire.
  Penséc unique ¶ t ad ce. je oars mercredi.`
- Reading « Triste. Impossible écriue [écrive]. Tant de ch[oses] de
  t(e)ndre[s] à dire. Pensée unique. T'adore. Je (p)ars mercredi. » —
  *pars* prints digit 1 where it requires 2; `t ad ce` and the sibling
  ad's closing group parse as *t'adore* / *ador[e]* under the 1·4 = o,r
  reading.
- *Sad. Impossible [that I] write. So many tender things to say. [You are my]
  only thought. Adore you. I leave Wednesday.*
- The clear words `taut` (turned n for *tant*) and `Penséc` (worn e) are
  printed slips kept as such; the `c` of `6c25d` (mechanically *tcndre*) is the same
  worn-sort class.

**Wednesday 20 July 1892** (`18920720-X`)

- CT `<Merci.> 23e6t4e. 8a2056e. m1n64e7. 12d14.`
- Mechanical `Merci. lettre. vaiste. montreu. adc.`
- Reading « Merci. Lettre. Vaiste(?). Montreu[x](?). Ador[e]. »
- *Thank you. Letter. …(?). Montreu[x](?). Adore [you].*
- `vaiste` deciphers mechanically but stays an unresolved private form
  (possibly *visite* with two elements inverted); `montreu` is most likely
  *Montreu[x]* with the final letter omitted; `12d14` parses as *ador[e]*
  exactly as `6 1215 14e` = *t'adore* in the sibling ad. Note the itinerary:
  « je pars mercredi » appeared Monday, and this message ran Wednesday.

## Anomaly audit

All residual cells across the seven solved ads, each left as printed:

| Record | Word | Printed | Expected | Class |
|---|---|---|---|---|
| 18920908 | *plus* | `u` | `n` (l+2) | turned type (u/n) or slip |
| 18920911 | key stream | skip before *tendresses* | — | one skipped key step |
| 18920911 | *envoie* | `l` (= i+3) | `h` (= e+3) | eye slip: previous plaintext letter re-enciphered |
| 18920911 | *Bla[n]quet* | n omitted | — | plaintext-level omission |
| 18921002 | key stream | skip inside *moi* | — | one skipped key step |
| 18921002 | *mais* | `b` | `c` (a+2) | adjacent letter |
| 18921002 | *bien* | `been` | — | plaintext-level omission (i) |
| 18921002 | *tendres[ses]* | `x` | `v` (s+3) | adjacent letter |
| 18920718 | *tant*, *Pensée* (clear) | `taut`, `Penséc` | — | turned/worn sorts |
| 18920718 | *tendre* | `c` | `e` | worn sort (same class) |
| 18920718 | *pars* | digit `1` | `2` | off-by-one digit |
| 18920720 | *vaiste*, *montreu* | — | — | unresolved private forms |

## How the keys were recovered

1. The corpus transcriptions flagged the family: five Latin-letter ads with
   preserved word breaks, apostrophes, cross-ad repeats, and word-initial
   double letters — the same structural profile as the solved `25/` family.
2. `crack_x.cpp` (multithreaded annealing over one- and two-alphabet
   hypotheses, French quadgrams + lexicon) rejected monoalphabetic and
   two-alphabet readings.
3. `crack_x_gronsfeld.py` brute-forced short numeric keys with per-word
   restart; the winner (3,1,2) decoded a third of the words to French,
   exposing the 1,2,3 cycle. Tabulating each good word's phase against its
   letter offset showed the key never restarts: one continuous stream per
   message, with two localized skips.
4. The July pair was tested directly against the established `yves/` table
   after its mixed digit-letter notation matched; `lettre`, `mercredi`,
   `dire`, `t'adore` decipher exactly with the same rotation.
5. The 1883 record rejects Caesar (both alphabet conventions), Atbash, the
   family keys 1,2,3 and 2,3, and all Gronsfeld keys of length ≤ 3 at every
   phase (quadgram-scored brute force); at 24 cipher letters it is too short
   to anneal reliably and remains open.

## Reproduction

```sh
python3 workbench/x/solve_x.py            # deterministic verifier + decipherer
clang++ -O3 -std=c++17 -pthread -o crack_x workbench/x/crack_x.cpp
./crack_x research/sources/corpora/monte-cristo-t1/pg17989.txt ALT2SPLIT
python3 workbench/x/crack_x_gronsfeld.py  # run from the repository root
```
