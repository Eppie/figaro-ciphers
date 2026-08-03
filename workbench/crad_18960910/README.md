# CRAD — 10 September 1896

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with identifier `CRAD`, and
its initial status is `unsolved`:

```text
../../archive/1896/18960910-CRAD.jpg
```

The diplomatic transcription was checked directly against the clipping and
`source-sha256.txt` pins that image. A hyphen after `iqoshk` is the newspaper's
line-end continuation mark, not a cipher character.

Run:

```sh
python3 workbench/crad_18960910/solve_crad.py
```

## Exact system

CRAD is a periodic additive (Vigenère-like) cipher with a 37-position numeric
key. To decrypt, advance each ciphertext letter by the following shift, then
repeat the sequence:

```text
position  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19
shift     5  2  3  7  2  4  8 12  2  4  2  8  5  2  6  5  2  4  2

position 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37
shift     4  5  1  2  2  1  5  3  8  7  2  4  5  6  3  4  5  9
```

Equivalently, with `a=0`, the repeating **decryption** key is:

```text
fcdhceimcecifcgfcecefbccbfdihcefgdefj
```

The numbers printed between ciphertext groups are one-based positions in that
37-cell key, not Caesar shifts. They provide unusually strong internal proof:
each next marker equals `current marker + group length (mod 37)`. The first ten
successive transitions agree. The eleventh and final marker is printed `17`,
but the group length requires `16`; starting `kper` at 16 gives `prit`,
completing `esprit`. Starting it at the printed 17 gives `mtgv`.

Examples:

```text
 1 Agdtpkeonlpw        -> Figaromappre
13 ibfzenyrz           -> ndlegrave
25 dogakyeyypqdkzalfnnw -> etjiraidesuitecompre
20 bjqacrybehlwhy      -> forcesdemoname
34 aahfialxsnwhbakgicm -> demoncoeuretdemones
16 kper                -> prit
```

## Reading

The exact mechanical output contains two localized enciphering errors and the
abbreviation `vs`:

```text
figaromapprendlegraveevgnementsietesaparisvoussuppliemeledire
etjiraidesuitecomprendrezcombienjefesirevsparlerjevousaime
detouteslesforcesdemonamedemoncoeuretdemonesprit
```

Using the source's conventions:

> « Figaro m'apprend le grave év(e)nement. Si [vous] êtes à Paris, [je]
> vous supplie [de] me le dire et j'irai de suite. [Vous] comprendrez
> combien je (d)ésire v[ou]s parler. Je vous aime de toutes les forces de
> mon âme, de mon cœur et de mon esprit. »

English:

> “Le Figaro tells me of the grave event. If you are in Paris, I beg you to
> tell me, and I will go immediately. You will understand how much I want to
> speak to you. I love you with all the strength of my soul, my heart, and my
> spirit.”
