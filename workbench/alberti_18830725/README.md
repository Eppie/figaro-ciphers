# Alberti — 25 July 1883

Status: **one source-unsolved advertisement solved**.

The archive record has no identifier, but the clipping begins with the clear
address `Alberti :`. Its diplomatic text was checked directly against the
image, whose digest is pinned in `source-sha256.txt`.

## Exact system

The encrypted ending uses Caesar decryption minus four on the traditional
25-letter French alphabet without `w`:

```text
abcdefghijklmnopqrstuvxyz
```

```text
Aszhvemx ehvixxi azkzi.
Voudrais adresse vugue.
```

The initial `A→V` fixes the alphabet convention: ordinary 26-letter Caesar
would begin `W` and yields `Wovdrait...`. Reversing the 25-letter shift
reproduces every cipher letter.

## Reading

Mechanical output:

> « Alberti : calme, prudence. Voudrais adresse vugue. »

The final `vugue` is exact but opaque, perhaps a private name or reference. A
cautious reading therefore leaves it as `?vugue?` rather than silently
regularizing it.

Run:

```sh
python3 workbench/alberti_18830725/solve_alberti.py
```
