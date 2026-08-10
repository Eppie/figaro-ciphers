# J. T. — 13 October 1893

Status: **one source-unsolved advertisement solved**.

The archive contains exactly one `JT` record. Its transcription was checked
against the clipping and `source-sha256.txt` pins the image.

## Exact system and reading

Only one word is encrypted inside otherwise clear French. It uses the Atbash
mirror:

```text
nlfxsvilmh -> moucherons
```

The ten-letter French result fits the printed frame and re-enciphers exactly:

> « J. T. viens tu auras récomp. sois ps trist. donne m. cour. me garde des
> moucherons pr toi ch. Jal. »

This is specifically ordinary 26-letter Atbash. The 25-letter no-`w` mirror
would give `lntcgdqnmr`, not `moucherons`; the cipher `v→e` cell is among the
positions that distinguish the tables. Private clear abbreviations are left
literal.

Run:

```sh
python3 workbench/jt_18931013/solve_jt.py
```
