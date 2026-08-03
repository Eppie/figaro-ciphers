# Three recovered Caesar advertisements

Status: **three source-unsolved advertisements solved**.

Each clipping is pinned to its exact source record and image, located by
matching its full ciphertext against the local image corpus and then checking
the original image manually. The first ad's printed label is `78` (easily
misread as `T. 8.`).

## 13 November 1884 — `18841113-78`

Source: [`../../archive/1884/18841113-78.jpg`](../../archive/1884/18841113-78.jpg)

```text
Cipher: Hc r'ybmpc. Rc tmgp cqr kml qcsj zmlfcsp.
Plain:  Je t'adore. Te voir est mon seul bonheur.
```

Plaintext is obtained by advancing every printed cipher letter two alphabetic
places (`H→J`, `c→e`, `y→a`, `z→b`). Equivalently, encryption shifted the
plaintext back two places. The observed letters behave identically under the
26-letter alphabet and the period's 25-letter French alphabet without `w`;
the clipping contains no cell that distinguishes those unused conventions.
Every cipher letter actually printed is nevertheless determined.

## 30 July and 4 August 1892 — `H.`

Sources:

- [`../../archive/1892/18920730-H.jpg`](../../archive/1892/18920730-H.jpg)
- [`../../archive/1892/18920804.jpg`](../../archive/1892/18920804.jpg)

The two H. advertisements use Caesar decryption `-1` over the traditional
25-letter French alphabet without `w`:

```text
Cipher: abcdefghijklmnopqrstuvxyz
Plain:  zabcdefghijklmnopqrstuvxy
```

The first clipping's final `x→v` identifies the no-`w` alphabet independently;
ordinary 26-letter Caesar would incorrectly give `w`.

```text
1892-07-30
Cipher: Sjfo rvf upj pddvqf qfotf eftjs ibuf uf xpjs.
Plain:  Rien que toi occupe pense desir hate te voir.

1892-08-04
Cipher: Tpvggsf sfousf tbnfej uspj ifvsf. ubjnf gpmjf.
Plain:  Souffre rentre samedi troi heure taime folie.
```

With secure French restoration, the latter reads:

> Souffre. Rentre samedi troi[s] heure[s]. T'aime [à la] folie.

The source parser did not attach the printed `H.` identifier to the 4 August
record, so its archive filename has no `-H` suffix. The label is clear in the
retained image, and the shared table independently joins the pair.

Run `python3 workbench/early_caesar/solve_early_caesar.py` to check the initial
source status, retained image hashes, exact transcriptions, and decipherments.
