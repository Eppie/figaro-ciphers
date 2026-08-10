# MIG / BMA series — May 1887 to May 1890

Status: **not solved**. The material is preserved
as a complete research dossier, but no exact, reproducible cipher system has
yet been established.

## Corpus boundary

This is a 147-ad series rather than a 123-ad MIG-only series:

- 123 clippings addressed to `MIG` (including the source database's `a-MIG`
  and `b-MIG` disambiguators), from 29 May 1887 through 7 August 1889;
- 24 clippings addressed to `BMA`, from 13 November 1889 through 7 May 1890.

The identification of BMA as the continuation is independently stated in
Müller et al., *Encrypted Historical Newspaper Advertisements* (HistoCrypt
2024), pp. 71–73, retained at
`../../archive/HistoCrypt_2024.pdf`. The paper reports the same total of “at
least 147 ads” and likewise leaves the digit notation unsolved.

All 147 original JPEGs already reside under `../../archive/`. Their current
SHA-256 digests are in `source-sha256.txt`; all 147 were rechecked
successfully. `ocr/` contains one French Tesseract locating aid per clipping.
The OCR is not an authoritative transcription, especially where `1`, `4`,
`5`, and `9` touch or the print is damaged.

The first 19 ads have canonical image-checked transcriptions in
`../../corpus/transcriptions/1887.tsv`. `verified-sequences.tsv` adds 122
later image-checked MIG/BMA ads. Together these cover all 141 ads that carry a
candidate numerical phrase. The other six ads are clear logistical notices
with no such phrase. The TSV distinguishes joined initial 3s from the very
frequent ordinary reply marker `3.`, excludes identifiable numbered replies
and dates from the analyzed sequence, and preserves clear words in angle
brackets.

## What the clippings establish

The recurrent digit material is dominated by `1`, `5`, and `9`, with genuine
occurrences of `4` and a small number of other digits. Examples checked
directly against the images include:

```text
1887-05-29  MIG.— Nouveau merci pour lettre. 114511. — NO.
1887-12-25  MIG.— 3.111. Tu comprendras musicien.55.111. NO.
1888-03-29  MIG.— 3.1111.9999.5555.11111111. NO.
1889-03-30  MIG.— 11 Similitude 15 Illusion 111559. NO.
1890-04-23  B.M.A.— 3.111.55.999.5555. similitude.1111. G.
```

The series is not a clean block of ordinary ciphertext. It repeatedly mixes:

- clear French acknowledgements and logistical instructions;
- numbered answers or references, including explicit lists such as
  `3.5.9.1.` and replies to numbered points in letters;
- a small private vocabulary: *Illusion*, *Communion*, *Similitude*,
  *Devise*, *Vaillance*, *Souvenirs*, *Espoirs*, *Souris*, and *for ever*;
- long runs of the recurrent digits.

Several ads explicitly discuss the parallel letter correspondence and its
security. Notably, 30 November 1888 says `Brûle tout`; the long clear ads of
29 January–8 February 1889 arrange how to continue corresponding through
*Le Figaro*. This context makes a private reply/shorthand protocol at least as
plausible as a conventional text cipher.

## Image-verified numerical grammar

`analyze_verified.py` analyzes only the 141 image-checked, numerical-bearing
ads described above, not the OCR corpus. They contain 1,487 verified glyphs
after clear reply numbers and dates are excluded:

```text
1=1001  5=323  9=147  3=10  4=4  7=2
```

After adjacent repeats are collapsed, the numerical material has a highly
restricted transition graph. The conservative figures below count only
transitions within a continuously printed digit group; they do not invent a
transition across punctuation or intervening clear words:

```text
1 <-> 5          131 transitions
1 <-> 9           34 transitions
9 -> 5 -> 1        6 and 63 transitions respectively
3 -> 1             8 transitions
1 -> 4 -> 5        3 occurrences
1 -> 7              1 occurrence
```

`analyze_structure.py` measures the ad-level terminal and symmetry effects.
Its null model independently shuffles the verified digit multiset inside each
ad, preserving every ad's length and symbol counts. One hundred thirty-three
of the 141 checked ads end their numerical material on `1`; only 98.14 are
expected under that composition-controlled null. The exact Poisson-binomial
tail probability is `4.05e-14`. Thus the final is not an artifact of `1` being
the commonest symbol.

The approach to the final is nearly as constrained. Of those 133 terminal
`1`-runs, 96 are immediately preceded by `5`, 26 by `9`, ten ads contain only
`1`, and one is preceded by `3`. After adjacent repeats are collapsed at the
ad level, 96 contours end `5-1`, 26 end `9-1`, 24 end `9-5-1`, and three end
`4-5-1`.

Symmetry is also real. Twenty-six complete digit strings are exact
palindromes, against 15.49 expected after the same within-ad shuffle
(`P[X >= 26] = 3.50e-5`). Ninety of 141 run-collapsed ad contours are
palindromic. The commonest contours are:

```text
1-5-1          52 ads
1-5-9-5-1     13 ads
1               10 ads
1-9-1            7 ads
1-5-9-1          7 ads
1-9-5-1          5 ads
```

The BMA continuation preserves this grammar: all 23 BMA ads with a verified
numerical phrase end on `1`, and 17 have palindromic run-collapsed contours.
This is compatible with a tonic-centered reading in which `1` behaves as a
tonic/final and `5` as a dominant-like pole. If `9` is a literal upper second,
`9-5-1` is also a descending-fifths motion. A framing, terminator, or
rise-and-return convention can create the same structures, however. The
statistics establish intentional closure and symmetry, not a semantic key.

The placement around clear words reinforces this reading. Two particularly
clean examples are exact reversals:

```text
1888-06-04  111155 [Souvenirs, espoirs.] 551111
1888-06-23  11111555 [Devise.]            5551111
```

The explicit 25 December 1887 clue, `111. Tu comprendras musicien.55.111.`,
is therefore literal evidence rather than merely a thematic hint. The best
current classification is a private numerical musical notation or musical
shorthand. What is not yet established is whether a glyph denotes a melodic
scale degree, a harmonic function/chord, or an entry in a private vocabulary;
nor do we know whether repetition means repeated pulses, duration, or
intensity. Those distinctions are required before the exact system can be
claimed.

The expanded transcription also supplies an important negative result: the
same clear cue does not have a fixed numerical equivalent. *Similitude*, for
example, occurs beside `1`, `15`, `1155 ... 5511111`, `999.111111`, and still
other frames. *Illusion*, *communion*, *souris*, and *for ever* behave the same
way. This rules out a simple codebook in which each recurrent cue word merely
labels one neighboring digit token. The figures are more plausibly an
independent melodic/harmonic gesture, a changing relational diagram, or a
private letter-dependent shorthand.

## Hypotheses tested

### Morse or another binary code

`screen_simple_codes.py` exhausts all six assignments of the common symbols
`1`, `5`, and `9` to Morse dot, dash, and separator. Printed group boundaries
and the verified rare digits are treated as separators, a favorable policy for
the hypothesis. No assignment yields repeatable French. The superficially
best assignment (`1` as separator) accepts 198 of 208 fragments, but only
because it turns the numerous same-sign runs into the Morse letters E, I, S,
H, T, M, and O; its concatenated output is not language. Reversing dot and
dash merely exchanges those artifacts.

A fixed five-bit Bacon/Baudot-like reading also lacks its required framing.
After retaining only `1` and `5`, just 29 of 141 per-ad streams have lengths
divisible by five. Splitting at `9` and the rare digits makes only 33 of 206
segments divisible by five, with all five residues otherwise broadly
represented. These tests reject the direct standard forms, not every possible
private binary protocol.

### Musical notation and Tosti's *For Ever and For Ever!*

The direct address `Tu comprendras musicien` and repeated English phrase
*for ever* motivated a period-source check against Francesco Paolo Tosti's
1879 song *For Ever and For Ever!*. A seven-page score and its source metadata
are retained under
`../../research/sources/mig-candidates/tosti-for-ever-1879/`.

The song is in 3/4, an initially attractive coincidence with the frequent
leading `3.` in later ads. Direct visual comparison with both the vocal line
and the harmonic/bass skeleton, however, does not reproduce the printed number
runs. The surrounding ads also show that a leading `3.` can be a numbered
reply. There is therefore no basis for treating this particular score as the
key.

### Solresol

Sudre's nineteenth-century musical language was checked against Gajewski's
grammar and compact dictionary, retained under
`../../research/sources/mig-candidates/solresol-1866/`. It fails several
independent tests. Numerical Solresol uses notes 1 through 7, not the verified
MIG `9`. Its dictionary gives 1 for *non*, 7 for *oui*, 4-5 for *beaucoup*,
and 5-1-5 for *merci*; the ads print these French words alongside incompatible
figures. Solresol is therefore rejected.

### Galin-Paris-Chevé numerical notation

The contemporary French numerical music method was checked in the 1864 fifth
edition of Chevé's *Méthode élémentaire de musique vocale*, retained under
`../../research/sources/mig-candidates/cheve-method/`. Its own specification
uses digits 1 through 7 for the seven scale degrees, points above or below for
octave, zero for silence, and a point for prolongation. MIG instead contains
image-confirmed `9`, long repeated-note runs, and none of the required octave,
rest, or prolongation notation. Chevé is therefore rejected as the exact
system.

A private relative-degree shorthand remains possible: if `1`, `4`, `5`, and
`9` are read literally as first, fourth, fifth, and upper ninth degrees, the
secure phrases repeatedly make motions such as `4-5-1` and `9-5-1`. That is a
structural interpretation, however, not evidence that the correspondents used
the published Chevé convention.

### Broader period notation and musical cryptography

David and Lussy's 1882 *Histoire de la notation musicale* was checked as a
contemporary survey of the field. Its review of Souhaitty, Rousseau,
Galin-Paris-Chevé, Jue, Delcamp, and Striby supplies no closer match. The
numerical pitch systems use `1` through `7` plus necessary octave, accidental,
duration, rest, or staff signs; Delcamp's Arabic numbers `32, 16, 8, 4, 2, 1`
encode duration under graphic notes. None produces MIG's bare `1/5/9` grammar.

Bibliophile Jacob's 1858 *La Cryptographie ou l'art d'écrire en chiffres* was
also checked because it describes an actual period “emploi des notes de
musique” cipher. That method maps 24 letters to distinct staff notes with a
rotating dial keyed by clefs and meter figures. MIG has none of the required
staff, note, clef, or meter structure. Both primary sources and exact passages
are retained under
`../../research/sources/mig-candidates/period-surveys/`.

### 1877 chromatic numerical systems

A retained historical survey reports that H. Hohmann and Leo Kuncze each
introduced a chromatic number notation in 1877, using digits 1 through 9 for C
through A-flat and special signs for the remaining pitches. These systems are
chronologically possible and accommodate a literal `9`, but they do not yet
explain MIG. The usual `1`, `5`, and `9` would spell the augmented triad
C-E-A-flat. In light of the verified symmetry, this is a concrete positive
match: the 13 `1-5-9-5-1` contours would be literal symmetric arpeggios of that
triad. The numerous `1-5-1` arches would likewise be musical figures. More
broadly, 183 of the 205 verified run-collapsed transitions inside continuously
printed groups stay within `{1,5,9}`; on the chromatic mapping, every transition
among those three pitch classes is a major third in one direction or the other.

It is not yet an exact identification. The ads give no octave bars or explicit
duration signs and do not explain how an arpeggio carries a private meaning;
avoiding the systems' three special high-pitch signs is possible and therefore
not a disproof. The exact Kuncze title is *Tonciffernotation für die
Neueklaviatur* (Ráb, 1877), but a current specialist catalog has neither a
physical nor electronic copy, and no original Hohmann or Kuncze pamphlet has
been located. This is now the leading published-notation comparator, not an
accepted key. The survey, Kuncze example, checksums, and catalog lead are
retained under
`../../research/sources/mig-candidates/chromatic-numeric-notation/`.

### Simple substitution / fixed-radix encodings

The extreme dominance of `1`, changing run lengths, clear numbered replies,
and stock private words are incompatible with a straightforward
digit-for-letter monoalphabetic substitution. Pairing or regrouping the common
symbols as fixed-radix units does not preserve stable boundaries or produce
repeatable French; the reproducible five-bit boundary failure is reported
above.

### Run-length coordinates

The repeated symbols suggest a less conventional possibility: the symbol
identity and the length of its run could jointly form a coordinate, so that
`1111.9999.5555.11111111` would provisionally be represented as
`(1,4) (9,4) (5,4) (1,8)`. This would make the typography itself carry two
dimensions and would be materially different from direct numerical
substitution.

`analyze_runs.py` inventories this structure across all 147 OCR locating aids.
It confirms that runs such as `1³`, `1⁴`, `5³`, and `1⁵` recur often enough
to make the hypothesis testable. It does **not** establish a key: many tokens
are mixed strings such as `114511` and `111559`, punctuation boundaries vary,
and OCR frequently confuses touching `1` and `4` glyphs. The clear French also
shows that some isolated numbers are reply numbers rather than encrypted
coordinates. Every decisive token would therefore need image checking and a
context-independent value in multiple ads.

The verified grammar weighs strongly against treating these runs as an
ordinary pitch-by-duration substitution alphabet. Exhaustive row
and column reorderings of a simple 5-by-5 grid do not produce French, exact
runs exceed five units, and the overwhelming return to `1` instead resembles
cadential closure. It remains a useful negative control, not the
leading hypothesis.

## Conclusion

The evidence supports a private, correspondence-dependent **tonal gesture or
symmetric relational shorthand** more strongly than any conventional text
cipher or published musical language identified so far. Intentional closure on
`1`, frequent `1-5-1` and `1-5-9-5-1` arches, and the direct address to a
musician are now secure. What remains unknown is whether the numbers are notes,
chords, intensity levels, or references to items in the missing letters, and
whether repetition means pulse, duration, or emphasis.

The highest-value next evidence is therefore external: one of the parallel
letters, a named tune or shared musical motto, or another source explicitly
printing the convention. Internally, a successful proposal must assign the
same reproducible meaning across independent ads and account for the rare
`3/4/7` symbols as well as the dominant `1/5/9`. Until then this is a strong
structural classification, not a decipherment, and none of the 147 ads counts
as solved.
