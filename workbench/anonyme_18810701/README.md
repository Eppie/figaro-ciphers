# ANONYME — 1 July 1881

Status: **investigated, not solved**.

## Eligibility and source control

The archive contains exactly one advertisement with the case-sensitive
identifier `ANONYME`; its initial status is `unsolved`. The transcription was
checked directly against the clipping and `source-sha256.txt` pins the source
image:

```text
../../archive/1881/18810701-ANONYME.jpg
```

The clear sentence after `A. 30. 42.` is marked as literal material in the TSV:

> « Plusieurs lettres t'attendent à la poste. »

> “Several letters are waiting for you at the post office.”

Run `python3 workbench/anonyme_18810701/verify_anonyme.py` to recheck the
initial source-unsolved status, image hash, and 62-letter transcription. It is
a source verifier, not a decipherer.

## Image-checked ciphertext

```text
El bjd sjglh rkln kij, br hlbieala itpreti elnhd bsj,
pteatevi grjxijh rtdlj. — A. 30. 42.
```

There are 62 ciphertext letters. The index of coincidence is about 0.061, but
the repeated-letter patterns in the long words are mutually incompatible with
a single monoalphabetic substitution under French, Polish, German, Italian,
Spanish, or English readings.

## Systems rejected

The following were tested without a reproducible reading:

- Caesar and affine shifts on 25- and 26-letter alphabets, full and half
  Atbash, and keyword mixed alphabets;
- all one-alphabet tables already catalogued in the local Figaro archive, plus
  every pair of those tables alternated by letter or by word;
- Vigenère, Variant Beaufort, and Beaufort periods 1–20, identifier and clear-
  sentence keys, and plaintext/ciphertext autokey primers;
- alternating Caesar shifts by letter, word, and within-word position;
- whole-message, per-word, pair, odd/even, rail, route, and columnar
  transpositions, both alone and before monoalphabetic substitution;
- ordinary 5×5 Playfair under every possible omitted ciphertext letter;
- conventional Bifid on the 25-letter French alphabet, both continuously and
  reset at word boundaries, for periods 2–24, 31, and 62;
- conventional 3×3×3 Trifid for periods 5, 7, 10, 15, 20, 31, and 62;
- Porta with optimized periodic keys of lengths 1–20;
- conventional Four-square with two independently keyed cipher squares and
  fixed unkeyed plaintext squares.

Long-period additive searches and foreign-language substitution searches can
produce attractive fragments by overfitting this short sample (for example a
Spanish-looking `no se ... por que ...` frame), but the preserved word patterns
contradict those candidate tables. They are not solutions.

The new fractionation searches are reproducible in `crack_bifid.py`,
`crack_trifid.py`, `crack_porta.py`, and `crack_four_square.py`. None converges
on a stable plaintext or key across independent restarts. Four-square is a
particularly useful warning: its 50 freely permutable key letters can make a
62-letter sample look superficially French, but independent runs produce
different high-scoring sentences. Those outputs are search overfit, not
decipherments.

The strongest remaining possibilities are a genuinely private running key, a
digraphic/fractionating construction, or a two-alphabet system with too many
degrees of freedom for this single 62-letter sample. No exact key is currently
known.
