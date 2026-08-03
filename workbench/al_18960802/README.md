# Al — 2 August 1896

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive contains exactly one advertisement with identifier `Al`. Its
initial status in `../../archive/records.jsonl` is `unsolved`:

```text
../../archive/1896/18960802-Al.jpg
```

`source-sha256.txt` pins the source image. The encrypted spans in
`transcription.tsv` were read from that image; OCR was used only as a locating
aid.

Run:

```sh
python3 workbench/al_18960802/solve_al.py
```

## Exact system

The encrypted words use a Caesar shift on the traditional 25-letter French
alphabet without `w`:

```text
abcdefghijklmnopqrstuvxyz
```

To decipher, move every encrypted letter two positions backward in that
alphabet. Equivalently, encryption moves two positions forward. Clear French
is interleaved with the encrypted words and remains unchanged.

Exact anchors include:

```text
Cnkeg        -> Alice
ngvvtg nxpfk -> lettre lundi
fkhhkexnvgu  -> difficultes
eqttgurqpftg -> correspondre
ctfgoogpv    -> ardemment
vcfqtg       -> tadore
```

Every encrypted letter is reproduced by this one shift; no external material
is required.

## Reading

Diplomatic mixture of clear and deciphered text:

> Al. Fer. 3 Aï écrit par rép. fran. du 20 juillet. A. Alice emportera
> lettre lundi. Suis désespéré de ces difficultés de correspondre. Je
> t'aime ardemment et ne pense qu'à t(o)i. Je t'adore.

The opening abbreviations `Fer. 3 Aï` and the deciphered `rép. fran.` are
retained literally because their private expansion is uncertain. Near the
end, printed cipher `vgk` mechanically gives `tei`; the required `toi` would
be `vqk`, so the source contains one wrong cipher letter and is rendered
`t(o)i`.

English translation of the continuous secure passage:

> Alice will take the letter Monday. I am desperate over these difficulties
> in corresponding. I love you passionately and think only of you. I adore
> you.
