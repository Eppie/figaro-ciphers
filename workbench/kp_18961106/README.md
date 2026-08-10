# K. P. — 6 November 1896

Status: **one source-unsolved advertisement solved**.

## Eligibility and source control

The archive has seven `KP` records; six were already solved there. The only
source-unsolved member is `18961106-KP`, the target of this dossier. Its five
printed lines were reread directly from the clipping and the image digest is
pinned in `source-sha256.txt`.

The reread corrects one standalone-corpus cell: line 2 prints `ycl`, not
`yel`. Under the recovered table it gives `que`, while the older reading gave
`qxe`.

## Exact system

Use the traditional 25-letter French alphabet without `w`:

```text
abcdefghijklmnopqrstuvxyz
```

Decryption advances each cipher letter 18 positions, equivalently moves it
seven positions backward. Encryption uses the inverse shift. The output
`svunbltx→longtemp` distinguishes this from the ordinary 26-letter alphabet,
which does not give the same word. Re-encryption reproduces every source
letter after the image correction above.

## Mechanical output

> « Voila longtemp je nai recu de mot me prouvant que tu m aime et pense
> toujour a moi pourtant je taime avec tant deforces et de tendress tu es mon
> souci ma joie je vais enfin' te prenser bien fort sur mon coeur qui tidola. »

Cautious French restoration:

> « Voilà longtemp[s]. Je n'ai reçu de mot me prouvant que tu m'aime[s] et
> pense[s] toujour[s] à moi. Pourtant je t'aime avec tant de forces et de
> tendress[e]. Tu es mon souci, ma joie. Je vais enfin te pre(s)ser bien fort
> sur mon cœur qui t'idolâ[tre]. »

`longtemp`, solid `deforces`, `tendress`, the stray apostrophe after `enfin`,
and `prenser` are printed irregularities rather than changes in the key.
`tidola` is a private truncation whose likely expansion is marked rather than
silently supplied.

Run:

```sh
python3 workbench/kp_18961106/solve_kp.py
```
