# LOUIS family (27 July–10 August 1884)

## Result

All three LOUIS advertisements use one fixed, case-insensitive homophonic
substitution.  The cipher deliberately gives several common plaintext letters
two symbols.  Every alphanumeric cipher symbol printed in the three eligible
clippings is mapped:

```text
cipher: 0 1 2 4 5 6 7 8 9 b c d e f g h i j k l m o q
plain:  o j i a s e d c z r v u t s r q p o n l m a z
```

The homophones are:

```text
a <- 4 / o      o <- 0 / j      r <- b / g
s <- 5 / f      z <- 9 / q
```

Uppercase `F` and `M` are merely sentence-initial forms of lowercase `f` and
`m`.  No external book, dictionary, key text, or edition is required, so the
system is definitive.

## Eligibility and retained sources

The immutable archive has three case-insensitive LOUIS records.  All three
have initial status `unsolved`; there are no source-solved members:

| Record | Archived clipping | SHA-256 |
|---|---|---|
| `18840727-LOUIS` | `../../archive/1884/18840727-LOUIS.jpg` | `75dbec7d059affa926a088fa573844ec12aea2491564d9fb47632f011da2057c` |
| `18840801-Louis` | `../../archive/1884/18840801-Louis.jpg` | `933a330b4e3627ea416ce7d033ea94141642e5e97c5f59bf7d43ed86d79a1283` |
| `18840810-Louis` | `../../archive/1884/18840810-Louis.jpg` | `b66fc76018bb4357386e7c7bba7258049bc1b074e028c977bc17e54deb56d9d6` |

The July identifier is stored as uppercase `LOUIS`, while the two August
records are stored as `Louis`.  `solve_louis.py` case-folds identifiers so this
manifest quirk cannot silently omit the first ad.  The original images remain
local, their image-checked transcriptions are in `transcription.tsv`, and the
verifier checks all three hashes and statuses.

## Exact anchors

The solution is mechanical rather than an inference from one smooth sentence:

```text
g6ijk76q          -> REPONDEZ
68g2c6q           -> ECRIVEZ
ijfe6g6feoke6     -> POSTE RESTANTE
502e fjd5         -> SOIT SOUS
hd6 fd2f          -> QUE SUIS
odb69             -> AUREZ
jd16i6 ed6        -> OU JE PE  TU E
```

The last line is the correspondents' compressed `où je pe[ux]. Tu e[s]`.
Together the anchors cover the table; short private groups account for the
remaining difficulty in the readings, not uncertainty about the cipher.

## Mechanical readings

Spaces below first preserve the printed grouping.  A second line joins groups
whose word boundaries visibly drift in the source.

### 27 July 1884

```text
SEPAR. TANT SOIT SOUS. QUE SUIS LAMA. VS OI. PM. Q. J. ECRZ SOUV.
MO. MET. OZOND. PROJ. S. OUJEPE TUE.
```

Cautious normalized reading:

> Sépar[ation]. ?Tant soit sous?. Que suis là, ma... V[ou]s ?oi?.
> ?P.M. Q. J.?. Écr[ive]z souv[ent]. ?Mo. Met. Ozond?. Proj[et]. ?S.?.
> Où je pe[ux]. Tu e[s].

English sense where secure:

> “Separation. … I am here, my … You … Write often. … Project. … Where
> I can. You are.”

### 1 August 1884

```text
METTREODOU. OI REPONDEZMONAMET.
```

Secure segmentation and cautious reading:

> Mettre ?odou?. ?Oi?. Répondez, mon âme. ?t?.

English:

> “Put/place ?odou?. ?Oi?. Reply, my love. ?t?.”

### 10 August 1884

Printed grouping:

```text
SUIS AUREZ. METTREADME E ET PO ECRIVEZPOS TERESTA NTE.
```

The final three printed groups join exactly as `ÉCRIVEZ POSTE RESTANTE`.
The preceding material contains terse private initials and shifted spacing:

> Suis. Aurez. Mettre ad[resse] ?M.E.E.? et ?P.O.?. Écrivez poste
> restante.

English sense:

> “I am. You will have. Put the address ?M.E.E.? and ?P.O.?. Write poste
> restante [general delivery].”

The bracketed expansions are not needed to establish the table and should not
be presented as deciphered letters.

## Reproduction

Run:

```sh
python3 workbench/louis/solve_louis.py
```

The verifier fails if an eligible record, source status, image hash, cipher
symbol, or expected mechanical output changes.
