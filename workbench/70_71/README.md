# 70-71 — May 1897

Status: **the two source-unsolved advertisements under this identifier solved**.

## Eligibility and source control

The immutable archive contains 31 records whose case-sensitive identifier is
`70-71`. Twenty-nine were already solved at the source and are out of scope.
Exactly two have initial status `unsolved`, and this dossier counts only those
two:

```text
../../archive/1897/18970507-70-71.jpg
../../archive/1897/18970527-70-71.jpg
```

`source-sha256.txt` pins both images. The transcription in
`transcription.tsv` was checked directly against them.

That image check corrects one material error in the grade-A corpus
transcription of 27 May. The group printed at the end of the first line is
`ivglfi` (six letters), not corpus `ivgld`; it deciphers exactly to `retour`.
Two other anomalous groups really are printed `vhc` and `svflv` and are
retained literally below.

Run:

```sh
python3 workbench/70_71/solve_70_71.py
```

## Exact system

Every encrypted letter uses ordinary 26-letter Atbash:

```text
a <-> z  b <-> y  c <-> x  d <-> w  e <-> v  f <-> u  g <-> t
h <-> s  i <-> r  j <-> q  k <-> p  l <-> o  m <-> n
```

The table is reciprocal. Applying it twice restores every printed encrypted
letter exactly; punctuation, line breaks, and the clear fraction `1/4` do not
change. No external key material is required.

The printed cipher letter `w` independently identifies the ordinary 26-letter
alphabet: `w` does not exist in the 25-letter no-`w` mirror table documented
for two earlier 70-71 notices. The eligible May ads therefore form a distinct
system phase even though the identifier itself is much older.

## Literal output

7 May:

> — Vas. Prendre. Lettre. Rue. Marsollier.

27 May:

> — Samedi prends gare esx aller retour
> pour chelles une heuoe 1/4.

The long exact runs `Samedi prends gare`, `aller retour`, `pour chelles une`,
and the entire first advertisement independently verify the same table. The
literal `esx` and `heuoe` are therefore localized copying or enciphering slips,
not evidence for a different alphabet.

## Reading

Using the source site's convention to put only the intended replacement
letters in parentheses:

> « Vas prendre lettre rue Marsollier. »

> « Samedi, prends gare Es(t), aller-retour pour Chelles, une heu(r)e 1/4. »

The second message can be read as an instruction to obtain or use a
round-trip for Chelles from the Gare de l'Est at a quarter past one. The
missing function words are ordinary private-ad compression and are not added
to the reconstructed French text.

Two source-solved notices support the places and continuity without being
counted here: 21 April 1897 reads `Trouveras lettre rue Marsollier`, and
7 April 1898 gives `Samedi dix heures gare de l'Est`.
