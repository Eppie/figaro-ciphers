# Figaro cryptanalysis workbench

This directory keeps new research separate from the immutable source snapshot
in `../archive/`.

## Project definition of “solved”

An advertisement is treated as **solved** when it was unsolved in the
source archive before this work and its cipher system **and all external
material needed to use it** are definitively established. For a dictionary
or codebook cipher, this requires identification and verification of the exact
source edition; recognizing the coordinate format or general kind of codebook
is not sufficient. A complete plaintext is not required once the system and
exact source are secure: damaged print, private shorthand, or isolated entries
may remain unresolved.

**Previously solved advertisements are out of scope as targets.** They are
never treated as solved here, even if their solution could be reproduced
independently. Every new target is checked against `../archive/records.jsonl`;
only records whose initial status is `unsolved` may enter an active
cryptanalysis dossier.

## Results

The dossiers below establish exact, reproducible systems for **389
advertisements** that the source database listed as unsolved when this work
began. The eight `77` and fifteen `90` clippings are not among them because
their exact dictionary edition has not yet been identified, and the long 1876
`R.` advertisement is not among them because the source database has since
published its own solution.

`apdm/` contains reproducible first-pass decipherments of all four APDM
clippings that the archived database labels unsolved:

- 1893-07-05
- 1893-07-12
- 1893-07-26
- 1893-09-06

The 1893-09-06 plaintext is nearly complete and provides a strong independent
check on the recovered key. See `apdm/README.md` for literal and normalized
readings, uncertainties, and source-image paths.

`vta/` contains transcriptions and decipherments for all 19 VTA/VTAJ
clippings from 1877. Fifteen messages have complete or nearly complete
readings; four retain a localized uncertainty rather than silently guessing it.
The recovered key is reproducible in `vta/solve_vta.py`; full readings and
English translations of French passages are in `vta/README.md`.

`aim/` identifies Napoléon Landais's 1860 dictionary as the codebook behind all
eleven A.I.M. advertisements from 1881–1882. Every legible coordinate is
decoded in `aim/solve_aim.py`; `aim/README.md` separates literal headwords,
probable continuous readings, and the correspondents' unresolved shorthand.

The other independent dossiers preserve their own work without conflating it
with VTA:

- `al_18960802/` deciphers the source-unsolved Al one-off with a -2 Caesar
  shift on the traditional 25-letter French alphabet. All but one source
  cipher letter reproduce the continuous reading exactly; the isolated
  `tei`/`toi` error is retained explicitly;
- `souci_18820112/` deciphers the source-unsolved SOUCI one-off with Atbash on
  the same 25-letter alphabet. Two printed `n`-for-`u` errors are localized
  without altering the exact mirror table;
- `labunow_18770621/` identifies the LABUNOW one-off as Polish and recovers
  its reciprocal six-pair substitution (`a↔m`, `e↔g`, `i↔l`, `o↔r`, `u↔p`,
  `y↔t`), with every other letter in clear. The clear conjunction and final
  pseudonym are kept outside the table, and two errors in `busiakku` are
  localized;
- `crad_18960910/` recovers CRAD's exact repeating 37-position additive key.
  Its printed numbers are synchronization positions: the first ten
  group-length transitions verify the cycle, while the eleventh and final
  `17` is demonstrably a printed error for `16`;
- `lb48_18810731/` deciphers the source-unsolved LB48 address with ordinary
  26-letter Atbash. The opening `St-` is in clear; the literal surname
  `Rizher` contains an apparent enciphering slip for `Richer`;
- `70_71/` fills the only two source-unsolved gaps among 31 advertisements
  labelled 70-71. Both May 1897 ads use ordinary 26-letter Atbash; image audit
  corrects corpus `ivgld` to printed `ivglfi` (`retour`) and localizes two
  printed/enciphering slips without counting the 29 source-solved records;
- `go/` recovers a reciprocal substitution on a reversed 24-letter alphabet
  omitting `w` and `x` across both source-unsolved GO advertisements. It also
  identifies printed `E` and `et` as cipher rather than clear text and
  localizes the two errors in final `cgtkuat` without changing the table;
- `54/` solves the three October 1893 advertisements with the continuous
  Vigenère key 2,3 on the traditional 25-letter no-`w` alphabet. Exact
  ciphertext words link them to the later `25` correspondents; one stream
  skip, six malformed cipher cells and the private token `ajd9` are localized
  without changing the system;
- `ve/` establishes all eight 1887–1890 VE advertisements as a continuation
  of the CH correspondence under the same CEAD Vigenère key and 25-letter
  no-`w` alphabet. Direct `Autun` and `mon frère ici` ciphertext links confirm
  the relationship; six bad cells, two dropped glyphs and one private opening
  word are retained explicitly;
- `pierre_18961219/` identifies a deliberately ambiguous but exactly
  reproducible vowel cipher: `a/e/i/o/u` become `b/f/k/p/x`, while every
  consonant stays unchanged. Re-enciphering the recovered French reproduces
  the clipping character for character;
- `fin_18881028/` establishes Caesar -1 on the traditional 25-letter French
  alphabet without `w`. The mapping `x→v` independently distinguishes it from
  an ordinary 26-letter Caesar alphabet; private shorthand remains literal;
- `efgh_18801203/` establishes Atbash on the traditional 25-letter French
  alphabet without `w`. It recovers `jamais rien` exactly and leaves only the
  correspondents' printed abbreviations to expand;
- `57e_18960909/` identifies a one-place Caesar shift on the same 25-letter
  alphabet. Its `v→x` cell is printed and independently rules out the ordinary
  26-letter convention;
- `ffcc_18980903/` establishes Caesar -5 on that 25-letter alphabet. The exact
  place-name pair `Rarécourt, Clermont-en-Argonne` verifies both shift and
  alphabet without a crib or external source;
- `97_18880812/` establishes Caesar -11 on the ordinary 26-letter alphabet.
  Its plaintext remains heavily abbreviated, but the exact shift is locked by
  a long continuous run and four independent closing fragments;
- `ll_18961004/` establishes Caesar -2 on the ordinary 26-letter alphabet.
  The observed `x→v` cell distinguishes it from the period 25-letter French
  convention, and the printed error in `Enfreind` is retained explicitly;
- `atbash_1882/` establishes Atbash on the traditional 25-letter French
  alphabet without `w` for two unlabelled April 1882 advertisements. The
  `q→i` cell distinguishes the system from ordinary 26-letter Atbash;
- `alberti_18830725/` establishes Caesar -4 on that 25-letter alphabet for
  the clear-prefixed Alberti one-off. Ordinary 26-letter Caesar produces a
  distinct wrong reading at the omitted-`w` boundary;
- `jt_18931013/` establishes ordinary 26-letter Atbash for the JT one-off,
  recovering the exact encrypted noun `moucherons` and round-tripping it;
- `rysck/` establishes Caesar -1 on the ordinary 26-letter alphabet across
  three unlabelled source-unsolved advertisements. Two source-solved Rysck
  controls independently confirm the correspondent and system;
- `kp_18961106/` establishes Caesar +18 on the traditional 25-letter French
  alphabet without `w` for the KP one-off. Direct image review corrects one
  corpus cell (`yel` to printed `ycl`) without normalizing the source;
- `dix_18760907/` recovers a secure homophonic substitution layer for the DIX
  one-off, including exact `soldat` and near-exact `letre` runs. It remains
  provisional: the isolated `5` cannot yet be classified as
  clear numerical notation or an encrypted symbol;
- `anonyme_18810701/` preserves the image-checked ANONYME one-off and the
  negative results from common, catalogued, periodic, autokey, transposition,
  Playfair, Bifid, Trifid, Porta, Four-square, and foreign-language
  hypotheses. It remains unsolved;
- `f5_18800910/` preserves the anomalous accented, syllable-like F. 5.
  one-off. Caesar, periodic, substitution, transposition, Baconian,
  fixed-insertion, and literal-Volapük readings have not produced a unique
  reproducible system, so it remains a new-class candidate;
- `p_1896/` establishes that the supposed pseudo-language singleton reproduced
  in the HistoCrypt paper belongs to an eighteen-ad eligible P/C. family.
  Boucherville's exact 1889 *Cesges de Damis* edition was checked directly and
  fails on the diagnostic long forms, so the family remains unsolved;
- `e/` establishes the same digit-and-letter monoalphabetic substitution
  across all 22 E advertisements from 1884–1886. The key is independently
  verified in both French and English; its longer corpus also fixes two cells
  the related numbered-series corpus leaves ambiguous (`4→d`, `1→b`);
- `42/` establishes a monoalphabetic substitution across all 17 records that
  were source-unsolved. The correspondents revise only the cipher symbols for
  plaintext `o` and `u` in March 1882. Three source-solved records with the
  same identifier are excluded from the dossier. The exact system
  is secure, but the transcription layer is under re-audit against the source
  images and the readings are being rebuilt diplomatically;
- `ch/` identifies the Vigenère key `CEAD` and its traditional 25-letter
  French alphabet (omitting `w`) in 40 of 41 source-unsolved CH ads. The
  anomalous 11 November 1882 clipping remains unresolved;
- `y7/` contains 93 advertisements; the three source-unsolved openers are
  solved. The other 90 were already solved at the source and are excluded
  from further cryptanalysis;
- `r_18760810/` records the long R. solution and its vowel-digit/Atbash key.
  The source database has since published its own solution of this
  advertisement, so it is retained as completed work and excluded from the
  count;
- `etoile_1889/` records both ETOILE messages and their half-Atbash key;
- `numbered_1886_1887/` records the partial homophonic solution of messages
  1–9.
- `jane/` recovers the frequency-weighted numerical alphabet used in both
  September 1886 Jane clippings. The second message is nearly complete; the
  first has a secure mechanical decode and a still-abbreviated opening.
- `ls/` identifies N.-C. Louis's 1871 codebook behind all eight L. S.
  advertisements from 1880. It reverses the correspondents' coordinate
  transform, decodes the five-digit dictionary layer, and recovers the
  separate 5×5 squares used to spell exceptional words.
- `77/` establishes the `BBB` + `00–49` alphabetical-dictionary coordinate
  structure used in all eight 1886 advertisements. Nine contextual cribs form
  an exact alphabetical chain from `adorer` through `quitter`, but the family
  remains **unsolved** until the exact dictionary edition is identified and
  verified.
- `90/` contains the related fifteen-ad family, its image-checked numerical
  transcriptions, and retained scans of the dictionary editions screened so
  far. It remains unsolved under the same exact-edition requirement.
- `v/` preserves the 56-ad V/Loret-system run of August–October 1896,
  including two A-labelled continuations found by a whole-corpus codeword
  sweep. Its weekday and calendar alphabets are established, and its 85-entry
  stem geometry closely matches G. Loret's advertised twelve-table,
  4,000-entry chart (Marseille, 1895). The chart itself is not publicly
  digitized, so the exact edition and plaintext rows remain unverified and the
  family remains unsolved.
- `mig/` preserves the complete 147-ad MIG/BMA continuation, including all
  source checksums, 141 image-verified numerical strings, and OCR locating
  aids. Its final-`1` and palindromic grammar is now composition-controlled and
  statistically secure. Direct Morse, fixed five-bit, standard seven-degree
  notation, and a period musical-score hypothesis fail; 1877 chromatic
  numbering survives as a strong but unverified comparator. The semantics
  remain unkeyed, so none is solved.
- `yves/` establishes the rotated 25-letter numerical alphabet used in all 14
  YVES advertisements. All 14 were source-unsolved and require no external
  material; source-image hashes, OCR locating
  aids, and image-checked proof snippets are retained locally.
- `chery/` establishes a single rotated 25-letter numerical alphabet across
  both CHERY advertisements. Both were source-unsolved; their few mechanical
  spelling accidents are localized without changing the exact system.
- `louis/` establishes one case-insensitive homophonic substitution across all
  three LOUIS/Louis advertisements. Every occurring cipher symbol is mapped;
  private abbreviations remain without affecting the exact system.
- `ml/` establishes the unkeyed five-column vertical transposition used in all
  three ML advertisements. Re-encryption localizes the genuine copying slips,
  while long exact source runs independently verify the same width, direction,
  and column order across the family.
- `paul/` establishes one exact monoalphabetic substitution across all seven
  PAUL advertisements. All seven were source-unsolved and require no external
  material. Six yield full or near-full readings; the degraded 30 April
  clipping retains an unreadable middle but independently verifies the system.
- `dia_dja/` audits 42 source-unsolved DIA/DIAb/DJA advertisements, including
  the easily missed second clipping of 20 August 1879. The exact mixed-symbol
  substitution is recovered across the 40 ads from 14 August 1879 onward. The
  two July digit-only openers use a different system and remain unresolved.
- `ndj/` establishes that both source-unsolved June 1879 NDJ advertisements
  use the exact mixed-symbol table independently recovered in `dia_dja/`,
  making them the earliest known use of that table. Every observed glyph is
  covered; malformed setting and private passages remain literal.
- `avril/` establishes the homophonic numerical layer used over telegraphic
  word-initials in all 20 source-unsolved AVRIL ads from 1887–1893. Every
  numerical glyph that occurs in the eligible clippings is mapped; uncertain
  private expansions are retained as initial skeletons rather than guessed.
- `m9/` preserves the image-checked transcription of all 17 M9 advertisements
  and five exact phrase-code entries recovered with help from the related,
  source-unsolved B4 run. The surviving evidence exposes a private arbitrary
  nomenclator but not its complete key, so M9 is not solved.
- `r19/` establishes the fixed mixed digit/letter substitution used in all 11
  R19 advertisements from June–September 1879. Every printed glyph is mapped,
  all source hashes are checked, and the remaining uncertainties are confined
  to the correspondents' compressed wording and genuine enciphering slips.
- `lrg/` establishes the hybrid digit/letter substitution used in all seven
  LRG advertisements from August 1879–July 1880. It documents the one-cell
  revision `0→m` to `0→l`, maps every observed glyph, and preserves the few
  genuine copying slips and compressed phrases in literal form.
- `2f/` recovers the fixed mixed digit/letter substitution shared by the
  seven `2F` ads and four related source-unsolved notices under other labels.
  Nine ads have complete observed-glyph coverage. The 15 May 1886 and
  7 January 1887 ads share one unresolved private-initial cell that is
  deliberately left open.
- `eu/` establishes Atbash on the traditional 25-letter French alphabet,
  augmented by `3→m` and a single `9→i` homophone, across all four EU ads.
  Every observed glyph is mapped across all four source-unsolved records.
- `lc15/` identifies two successive homophonic-substitution tables across 22
  source-unsolved ads. Ten ads under the first table have complete secure
  observed-glyph coverage; six first-table ads contain one unresolved rare
  cell, and the six revised-table ads remain unresolved.
- `fl/` establishes one stable partial numerical substitution across all 28
  source-unsolved FL clippings from August 1895 through September 1900. The
  archive's `b-FL` metadata alias for the second 13 September 1895 clipping is
  included because the printed label and cipher are FL. All observed numeric
  values and clear rare letters are covered across all 28.
- `234/` identifies the label itself as a one-indexed `BCD` Vigenère key and
  recovers the repeated “Famille désolée…” message in all four November 1883
  ads. The last two printings correct the one bad glyph in the first two, so
  the system and continuous phase are independently verified.
- `early_caesar/` preserves the three early Caesar solutions (one `78` and
  two `H.` ads), each pinned to its exact source
  record and image.
- `25/` establishes the continuous-stream Vigenère key 2,3 on the 25-letter
  no-w alphabet shared by all five 1894 advertisements under the label `25`,
  including one localized key-stream skip and eight preserved slip cells.
  The different-system 1891 record under the same label
  remains unresolved.
- `x/` solves seven of the eight source-unsolved X ads: the five Sep–Oct 1892
  messages use a continuous-stream Gronsfeld key 1,2,3 on the same 25-letter
  no-w alphabet, and the two Jul 1892 messages use the `yves/` numerical
  table, evidently the same correspondents changing systems. The 1883 one-off
  under the label resists all tested keys and remains unresolved.
- `xum/` establishes the class-preserving double Caesar (vowels two forward
  along `aeiouy`, consonants two backward along the 19-consonant no-w row)
  shared by all seven XUM/Xum ads of 1894–1896. Every message reproduces
  exactly; the single residual cell is one printed `g` for `y`.
- `74/` identifies the 28 mostly unlabelled 1879–1884 ads signed with the
  cipher pairs `74`/`47` as the same correspondents and exact system as the
  solved 1886–1889 `2f/` family, seven years earlier, adding the previously
  unexercised cells `l→h` and `j→k`. Membership was enumerated by a
  whole-corpus key sweep.
- `4747/` solves the three source-unsolved ads labelled `4747` of late 1879
  with a numbered alphabet on the 25-letter no-w French alphabet, each
  letter written as its position plus two (`a`=3 … `z`=27). The label
  itself deciphers to *Bébé* and all three messages read completely. The
  fourth `4747` ad (1879-12-03) is source-solved and excluded.

## Suggested next series

1. **DIA/DJA early numerical phase (1879-07-24 and 1879-07-30):** these two
   source-unsolved openers precede the solved mixed-symbol alphabet. Their
   digit statistics reject direct substitution and the checkerboard variants
   tested so far; recovering the exact numerical construction would complete
   the family.
2. **77 + 90 (the related 1886 numerical series):** `90` shares many groups
   and the same 50-entry coordinate invariant as `77`. Extending the crib set
   across its longer messages is the best route to identifying the exact
   dictionary edition, which is required before either family is solved.
3. **ANONYME (1881-07-01):** this heavily screened one-off remains
   unresolved. Its 62-letter sample rejects every catalogued one- and
   two-table system; the best next route is locating a related notice under a
   different identifier or identifying a period digraphic method.

No candidate plaintext has been written back into `archive/`; the immutable
source snapshot remains untouched.
