# YVES series — October 1888 to November 1889

Status: **all 14 advertisements solved**. All
14 YVES records were initially `unsolved` in the source archive, and there are
no source-solved YVES ads in the archive.

## Eligibility and preservation

`solve_yves.py` fails unless its dates and sources exactly match every YVES
record marked `unsolved` in `../../archive/records.jsonl`. It also verifies the
SHA-256 digest of every clipping before checking the key.

All 14 source images remain local in `../../archive/1888/` and
`../../archive/1889/`. Their paths and hashes are listed in
`source-sha256.txt`. `ocr/` preserves one raw Tesseract locating aid per
clipping. OCR is not authoritative: the proof snippets were read against the
source images, and ambiguous or damaged stretches were not silently repaired.

Run:

```sh
python3 workbench/yves/solve_yves.py
```

## Exact system

This is a numerical monoalphabetic substitution based on the traditional
25-letter French alphabet (the ordinary alphabet without `w`):

```text
plain alphabet:  a b c d e f g h i j k l m n o p q r s t u v x y z
cipher number:  12 13 14 15 16 17 18 19 20 21 22 23 24 25 1 2 3 4 5 6 7 8 9 10 11
```

Equivalently, deciphering numbers `1` through `25` reads down this rotated
alphabet:

```text
1→o   2→p   3→q   4→r   5→s   6→t   7→u   8→v   9→x
10→y  11→z  12→a  13→b  14→c  15→d  16→e  17→f
18→g  19→h  20→i  21→j  22→k  23→l  24→m  25→n
```

Ordinary alphabetic characters interspersed with the numbers are already
plaintext and are left unchanged. The printed dots merely separate glyphs.
Numbers outside the cipher range—notably the travel dates `26` and `29` in
the 25 November 1888 ad—remain literal.

No dictionary, codebook, key text, or external edition is required. The
complete system is therefore identified.

## Independent checks

The key is overdetermined by repeated readings in the eligible ads:

```text
24.12                    → ma
8.20.16                  → vie
t'a.15.1.4.16            → t'adore
20.d.16.12.l             → idéal
16.5.p.16.4.A.25.c.16    → espérance
a.8.e.25.20.R            → avenir
15.e.2.a.5.5.e           → dépasse
5.a.25.5                 → sans
4.e.5.e.4.8.e            → réserve
25.1.7.8.e.23.l.16.5     → nouvelles
14.4.16.7.11.1.6         → Creuzot
2.a.4.6.20.4.a.20        → partirai
24.20.16.7.9             → mieux
2.12.5.5.20.1.25         → passion
20.15.1.23.12.6.4.16     → idolâtre
```

`solve_yves.py` includes image-checked probes from every one of the 14
clippings, not merely from the easiest messages.

## Reading notes

The correspondence is romantic and highly telegraphic. Secure stretches
include:

```text
1888-10-08  ... toute ma vie. T'adore.
1888-10-13  Souvenir idéal ... espérance ... avenir ... suis à toi,
            sans réserve; t'aime.
1888-10-23  ... aimer encore davantage.
1888-10-30  ... nouvelles ... trouveras lettre ... Creuzot ...
            unique pensée: te revoir.
1888-11-20  As-tu reçu nouvelles? Écrirai lundi ... Comment vas-tu,
            idole chérie adorée.
1888-11-25  Recevras ... lundi 26. Serai Rome 29. Vais bien. Ivresse
            te revoir m'affole. T'envoie baisers passionnés. T'adore.
1888-12-05  Suis désespéré être loin de toi. Partirai dès que pourrai.
            Vais mieux. Envoie toute mon âme. T'adore.
1888-12-09  Trouveras lettre poste dimanche ... tendresse me rend fou
            de bonheur; enfin mieux; serai Rome ... tard mardi.
1889-10-27  Désespérée. Reçu lettre trop tard; désirs seront exécutés;
            tout pour ... adore; à toi toujours; bien-aimé.
1889-11-05  Femme adorée ... Adler et Dupont ... écrite mardi. Joie
            délirante te revoir. T'idolâtre. Bien-aimée.
```

Some remaining prose is damaged, abbreviated, or typographically faulty. For
example, the 23 October 1888 clipping mechanically begins `revc`, very likely
intended as `reçu`. These local reading defects do not create any uncertainty
about the numerical system and are preserved as source issues rather than
being used to inflate the solution.
