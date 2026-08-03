# L.L. — 4 October 1896

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive has exactly one advertisement with identifier `LL`. Its initial
status is `unsolved`, and both source solution fields are empty. The clipping
is `../../archive/1896/18961004-LL.jpg`; `source-sha256.txt` pins it.

Run:

```sh
python3 workbench/ll_18961004/solve_ll.py
```

## Exact system

The encrypted fragments use Caesar -2 on the ordinary 26-letter alphabet.
The `x -> v` cell in `oxhn -> mvfl` is decisive: on the period 25-letter
French alphabet without `w`, it would instead be `x -> u`. Re-encryption
reproduces every encrypted source letter.

## Reading

Exact mechanical output with the clear portions retained:

> « L.L. — T. va b. — Enfreind. pas 6.9. com-Exc. mvfl-Ador. »

`Enfreind` is not a standard French inflection of *enfreindre*. Its intended
correction could be `enfreins` or `enfreint`, so the reading retains the
mechanical output instead of choosing one. The private abbreviations are also
left unexpanded.
