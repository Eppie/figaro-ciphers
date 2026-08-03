# R19 family (1879)

## Result

All **11** R19 advertisements were initially source-unsolved. They use one
fixed mixed digit/letter substitution over French from 1 June through
17 September 1879. Spaces, punctuation, apostrophes, and accents were removed
before encryption; the already highly abbreviated wording was otherwise
encrypted letter by letter.

No external dictionary or codebook is involved. All glyphs printed in the
eligible clippings are accounted for, and `solve_r19.py` verifies every source
image hash and the recovered plaintext anchors. All eleven records are
therefore solved.

## Eligibility and source control

- Source: `archive/records.jsonl`
- Required initial status: `unsolved`
- Included: 11 records dated 1879-06-01 through 1879-09-17
- Images: `archive/1879/*-R19.jpg`
- Source status: 11/11 `unsolved`
- Image verification: 11/11 SHA-256 matches
- Image-checked diplomatic text: `transcription.tsv`

The initial glyph on 1 July is a capital `I`, the capital form of cipher `i`.
The isolated thin glyph on 26 August is printed as `1`, not `l`.

## Recovered table

Ciphertext to plaintext:

| Cipher | Plain | Cipher | Plain | Cipher | Plain |
|---|---|---|---|---|---|
| `0` | y | `1` | r | `2` | g |
| `3` | o | `4` | b | `5` | i |
| `6` | r | `7` | e | `8` | t |
| `9` | j | `a` | l | `b` | u |
| `c` | p | `d` | m | `e` | s |
| `f` | v | `h` | q | `i`, `I` | c |
| `m` | x | `n`, `N` | a | `p` | n |
| `r` | d | `v` | f | `y` | p |

`1→r` and `y→p` are one-off contextual homophones. They yield the abbreviated
fragments `rete avec moi` (“reste avec moi,” with omitted `s`) and
`pus prudnces` (“plus prudence(s),” with omitted `l/e`). Treating them as
unused one-to-one letters instead produces no French in either frame. The
remaining 22 mappings recur or sit in exact anchors; rare examples include:

- `n835` → `atoi`
- `83b93b6e` → `toujours`
- `i3pv5npi7` → `confiance`
- `i3b6n27` → `courage`
- `a7dn68067` → `lemartyre`
- `n4e7pi7` → `absence`
- `5p26n87` → `ingrate`
- `e5i635m` → `sicroix`

## Mechanical output and readings

The first line under each date is the exact mechanical substitution with no
word division. The second is a conservative reading. Square brackets expand
the correspondents' telegraphic abbreviations; parentheses flag apparent
omissions, transpositions, or accidents in their encrypted copy.

### 1 June 1879

`atoitoujoursconfiancecouragetadore`

> À toi toujours. Confiance, courage. T'adore.

“Always yours. Trust [me], take courage. I adore you.”

### 15 June 1879

`sicroixmanquaitdoutepassoignetoipmoitidol`

> Si croix manquait, doute pas. Soigne-toi. P[our] moi, t'ido[lâtre].

“If the cross is missing, do not doubt. Take care of yourself. As for me, I
idolize you.”

The “cross” is presumably an agreed mark in a letter or advertisement.

### 1 July 1879

`coeursaignrepusprudnecesdoutjamattoujtido`

> Cœur saigne. P[l]us prud[e]nce[s]. Doute jam[ais]. À t[oi]
> touj[ours]. T'ido[lâtre].

“My heart bleeds. More caution. Never doubt. Always yours. I idolize you.”

The extra `r` in `saignre` and compressed `pus prudnces` are genuine features
of the printed stream, not silent transcription repairs.

### 17 July 1879

`recumerpisilenceaussicruelquattoujatseule`

> Reçu mer[credi]. P[ourquo]i silence aussi cruel ? Qu'à t[oi]
> touj[ours], à t[oi] seule.

“Received [it] Wednesday. Why such cruel silence? … always yours, yours alone.”
The fragment beginning `qu'à` lacks an explicit verb in the abbreviated clear.

### 22 July 1879

`jesouflemartyreprendmaviejetaimsluqtout`

> Je souf[fre]. Le martyre prend ma vie. Je t'aim[e] p(lu)s q[ue] tout.

“I suffer. This torment is taking my life. I love you more than anything.”

The printed ending mechanically gives `s lu q tout`; the intended `plus que
tout` is secure, but its letters were omitted/transposed during encryption.

### 1 August 1879

`couragtidolatperceurexunjourtecouvdbais`

> Courag[e]. T'ido[lâtre]. À t[oi]. ?p[our] ce cœur …? Un jour te
> couv[rirai] d[e] bais[ers].

“Courage. I idolize you. Yours … One day I shall cover you with kisses.”

The middle mechanical fragment `per ceur ex` remains uncertain; the final
`un jour te couv[rira(i)] d[e] bais[ers]` is clear.

### 15 August 1879

`atmpenseepartouttoujnerourvivsinespertador`

> À t[oi], m[a] pensée partout, touj[ours]. Ne (p)ourr[ai] viv[re] si
> n'espèr[e]. T'ador[e].

“Yours; my thoughts are everywhere, always. I cannot live unless I hope. I
adore you.”

### 26 August 1879

`merciquelmignonpartoureteavecmoijvidolconf`

> Merci. Quel mignon … partout. Re[s]te avec moi. J[e] vi[s].
> ?… ido[lâtre]. Conf[iance].

“Thank you. How sweet … Stay with me. I live … I idolize you. Trust [me].”

This is the least complete word division in the family. Its exact mechanical
output is retained so the uncertain connective is not disguised as a complete
plaintext.

### 31 August 1879

`telireestmseulboneurabsencmetueingrateaouter`

> Te lire est m[on] seul bonh[eur]. Absenc[e] me tue, ingrate, à
> outr[ance].

“Reading you is my only happiness. Your absence is killing me, ungrateful one,
beyond measure.”

### 8 September 1879

`endecordetrienjvisdsouvenetdespertvoudrtador`

> En de(h)or[s] de t[oi], rien. J[e] vi[s] d[e] souven[irs] et
> d'espér[ance]. T[e] voudr[ais]. T'ador[e].

“Apart from you, nothing. I live on memories and hope. I long for you. I adore
you.”

The cipher `i→c` in `decor` is an apparent enciphering slip for plaintext `h`;
the intended formula is unambiguous.

### 17 September 1879

`tecrirdiciavandeparsitveuxdisjourjmeurdtaim`

> T'écrir[e] d'ici avan[t] dépar[t], si t[u] veux. Dis jour. J[e] meurs
> d[e] t'aim[er].

“I’ll write to you from here before leaving, if you wish. Tell me the day. I’m
dying of loving you.”

## Reproduction

Run:

```sh
python3 workbench/r19/solve_r19.py
```

The exploratory quadgram recovery is preserved in `crack_r19.py`; it is not
the authoritative transcription.
