# The "25" family (1891–1894)

## Result

**Five additional advertisements printed under the label `25.` are solved**.
The five messages of September–October 1894 share one exact system, recovered
without any external material:

> **Vigenère with the numeric key 2,3 on the traditional 25-letter French
> alphabet (without w), the key running continuously over the letters of the
> whole message** — spaces and punctuation are skipped, elision letters
> (`t'`, `j'`) count. Odd letter positions (1-based) are enciphered with +2,
> even positions with +3.

Of the 201 cipher letters, 193 decipher exactly; the eight residual cells and
one key-stream slip are localized below and left unrepaired. The sixth
eligible record, `18911216-25`, is printed under the same label but uses a
visibly different system (capital-letter and multi-digit groups); it remains
unresolved.

## Eligibility and source control

- Source: `archive/records.jsonl`, identifier `25`.
- Nine records carry the identifier. Three were already solved by the source
  (`18750624-25`, `18770101-25`, `19000817-25`) and are **excluded**. The
  derivation below used the six source-unsolved clippings and general French
  reference text.
- The dossier's record set is exactly the archive's six source-unsolved `25`
  records; `solve_25.py` asserts this, re-hashes every image against both
  `source-sha256.txt` and `archive/records.jsonl`, and fails loudly on any
  drift.

Transcriptions in `transcription.tsv` are diplomatic and were checked against
the clipping images directly (zoomed crops, not OCR). The printed label `25.`
(and the em-dash after it in `18940911-25`) is outside the cipher; `¶` marks a
printed line break. Two corpus pass-A files diverge from what the zoomed image
shows: `18940920-25` final word is `sglplig` (dotted i, sixth glyph; the pass
has `sglpllg` — a correcting pass b and adjudication are filed), and the
third group of `18911216-25` is `213`: at 14× the middle digit has the angled
flag and serif foot of the `1`s in `12i296`/`13P198`, not the open top of the
`4` in `34Y595`. The corpus pass b agrees (`213`), but its earlier
adjudication settled on `243`; that adjudication is another transcriber's
file and is left in place — this dossier records the disagreement rather
than editing it. Nothing cryptographic depends on the digit while the 1891
record remains unresolved.

## The exact system

Enciphering tables implied by the key (cipher = plain + shift):

```
plain      a b c d e f g h i j k l m n o p q r s t u v x y z
odd  (+2)  c d e f g h i j k l m n o p q r s t u v x y z a b
even (+3)  d e f g h i j k l m n o p q r s t u v x y z a b c
```

The alphabet omits w; the +2 and +3 columns wrap within these 25 letters.
Diagnostic cells that pin the alphabet: `x→u` under −2 and `z→v`, `u→y`
under +3 are only consistent with the no-w convention (`t'envoie` → `zqlg`,
`voudras` → `zqyfucv`, `que` → `syg`).

Because the key has period 2, a repeated plaintext word repeats in the
ciphertext exactly when its two occurrences start at stream offsets of equal
parity. That is why `vrxv dlgq` (= *tous bien*, offsets 1 and 17), `x'cloh`
(= *t'aime*, offsets 20 and 42) and `ecluhtv` (= *baisers*, offsets 30 and
56) recur identically across different advertisements — the structural clue
that broke the family.

**Key-stream slip.** In `18940909-25` the encipherer skipped one key step
inside the word *bien* (after the message's 10th letter): `bien` is printed
`elgq` (shifts 3,3,2,3) where the uninterrupted stream would give `ekhp`
(shifts 3,2,3,2). `solve_25.py` models the skip explicitly and reproduces the
printed text character for character. Every other letter of the five messages
lies on one uninterrupted 2,3 stream per advertisement.

## Readings

Notation follows Didier Müller: `[...]` encloses letters or words we
supplied, `(x)` gives the correct letter in place of one the cipher got wrong,
`?...?` encloses an incomprehensible passage; `·` marks a mechanically
unresolved cell. Mechanical output is the exact `solve_25.py` decipherment.

**Sunday 9 September 1894** (`18940909-25`)

- CT `Ci hocfjdv elgq hlplg x'cloh olmog ecluhtv.`
- Mechanical `af flachat bien finie t'aime mikle baisers.`
- Reading « Af. Flachat bien finie. T'aime. Mi(l)le baisers. »
- *The Flachat affair [is] well over. Love you. A thousand kisses.*
- `Af.` = *af[faire]* — the feminine *finie* agrees with *affaire*.
  *Flachat* is a proper name and deciphers exactly (7/7 letters).

**Tuesday 11 September 1894** (`18940911-25`)

- CT `Vrxv dlgq yrxg frpqgv ddkvtv syg m'gqxrk.`
- Mechanical `tous bien voud donnes baisrs que j'enuoi.`
- Reading « Tous bien. Voud[rais] donnes bais[e]rs que j'enuoi. »
- *All well. Would [like to] give [you the] kisses I send.*
- `voud` is the correspondent's truncation; `donnes` deciphers exactly and
  may equally be *donner* with one u→v cell (see anomalies); `baisrs` omits
  the e in the encipherer's own draft; `enuoi` writes u for v, a period
  habit.

**Sunday 16 September 1894** (`18940916-25`)

- CT `Gv vy yvclofpy udif ? vrxv dlgq, gqhdpxu ¶ vxegudhu, mg x'cloh gx
  v'hpzqlg ecluhtv.`
- Mechanical `es tu vsaimcnu sagc ? tous bien, enfants ¶ suberbes, je t'aime
  et t'envoie baisers.`
- Reading « Es-tu v(r)aim(e)n(t) sag(e) ? Tous bien, enfants suberbes, je
  t'aime et t'envoie baisers. » — intended *Es-tu vraiment sage ? Tous bien,
  enfants superbes, je t'aime et t'envoie baisers.*
- *Are you really being good? All well, children superb, I love you and send
  you kisses.*
- `suberbes` (b for p) is the correspondent's own spelling and deciphers
  exactly.

**Thursday 20 September 1894** (`18940920-25`)

- CT `Gvrfth flpht dyhe xql, qy uhtdk xthu sglplig.`
- Mechanical `espcre diner avec toi, ou serai tres peinigd.`
- Reading « Esp(è)re dîner avec toi, ou serai très peini·· » — intended
  *Espère dîner avec toi, ou serai très peinée.*
- *Hope to dine with you, or will be very pained.*
- The first five cells of the last word (`peini`) are exact; the final two
  printed glyphs `ig` do not decipher *ée* under the schedule and stay
  unresolved mechanically. The intended word is transparent from context.

**Wednesday 3 October 1894** (`18941003-25`)

- CT `Eropg xx zqyfucv, ork ugvvh rdtfu zgqfugqk.`
- Mechanical `comme tu voudras, moi reste parcs vendreni.`
- Reading « Comme tu voudras, moi reste. Parcs, vendre(d)i. » — intended
  *…vendredi.*
- *As you wish — I am staying. Parcs(?), Friday.*
- `parcs` deciphers exactly (five clean cells) and is read literally; it is
  presumably a rendezvous place known to the correspondents. In `vendredi`
  the encipherer enciphered n where his draft had d (`q` = n+3 printed for
  `f` = d+3).

Note `xx` = *tu* (t+3 = x, u+2 = x) and the opening `dd` of `ddkvtv` = *ba*
(b+2 = d, a+3 = d): adjacent plaintext letters collide under the adjacent
shifts, which is what defeated every single-alphabet reading of this family.

## Anomaly audit

All eight residual cells, each left as printed:

| Record | Word | Cell | Printed | Expected | Class |
|---|---|---|---|---|---|
| 18940909 | *bien* | key stream | shifts 3,3,2,3 | 2,3 alternation | one skipped key step |
| 18940909 | *mille* | 3rd | `m` | `n` (l+2) | adjacent letter (m/n) |
| 18940916 | *vraiment* | 2nd | `v` | `u` (r+3) | adjacent letter (u/v) |
| 18940916 | *vraiment* | 6th | `f` | `h` (e+3) | recurrent e→f cell |
| 18940916 | *vraiment* | 8th | `y` | `x` (t+3) | adjacent letter (x/y) |
| 18940916 | *sage* | 4th | `f` | `h` (e+3) | recurrent e→f cell |
| 18940920 | *espère* | 4th | `f` | `h` (è+3) | recurrent e→f cell |
| 18940920 | *peinée* | 6th–7th | `i g` | — | unresolved |
| 18941003 | *vendredi* | 7th | `q` (n+3) | `f` (d+3) | plaintext-level (n for d) |

The e/è→f substitution appears three times, always at a +3 cell, while the
correct `e+3 = h` is also printed seven times across the same messages — a
recurrent reading slip of this encipherer (one cell off on his tableau), not
a different table. The adjacent-letter slips (u/v, m/n, x/y) are the classic
hand/typesetting confusions this archive shows elsewhere.

## How the key was recovered

1. **Statistics.** 201 letters, 22 distinct; flattest symbol at 10.9% — too
   flat for a monoalphabetic French substitution.
2. **Repeat structure.** Three multi-word/whole-word ciphertext repeats recur
   across different advertisements, which rules out any per-message or
   position-in-message polyalphabetic without a very short period.
3. **Annealing** (`crack_25.cpp`, multithreaded simulated annealing scored by
   French quadgrams plus a corpus lexicon; French reference text:
   `research/sources/corpora/monte-cristo-t1/`). A single fixed alphabet
   converges to noise; two alphabets alternating by position converge to
   French at once, and their constrained cells are exactly the +2 and +3
   Caesar rows of the 25-letter no-w alphabet.
4. **Phase bookkeeping.** Words start on +2 or +3; tabulating each word's
   start against its letter offset in the message showed the alternation
   never resets: one continuous 2,3 stream per advertisement, with a single
   skipped step in the 9 September message.
5. **Residual audit** (`crack_25_lexicon.py`, run from the repository root):
   a slip-model search over a 743k-form OCR lexicon confirms *bien*, *mille*
   and *donner/donnes* as the only near matches for their cipher words and
   finds `parcs` exact.

## Reproduction

```sh
python3 workbench/25/solve_25.py          # deterministic verifier + decipherer
clang++ -O3 -std=c++17 -pthread -o crack_25 workbench/25/crack_25.cpp
./crack_25 research/sources/corpora/monte-cristo-t1/pg17989.txt ALT2SPLIT
python3 workbench/25/crack_25_lexicon.py  # residual-word slip audit
```

## The unresolved 1891 record

`18911216-25` (Wednesday 16 December 1891): `A X B 213 6 A X 590 34Y595
38Y519 9ABX 90 ¶ 12i296 13P198 I V X 852 35 F 110 2MB461.` — capital
letters and multi-digit groups, printed under the general heading
« Correspondances personnelles ». Nothing in the 1894 system applies (the
1894 series never prints digits or capitals mid-message).
