# ETOILE pair — February 1889

Status: both plaintexts and the involutory key are solved. Source images were
checked manually; corrected cipher readings are kept separate from degraded
print.

Sources:

- `../../archive/1889/18890203-ETOILE.jpg`
- `../../archive/1889/18890209-ETOILE.jpg`

## Cipher

Each half of the alphabet is reversed onto itself:

```text
a↔m  b↔l  c↔k  d↔j  e↔i  f↔h  g↔g
n↔z  o↔y  p↔x  q↔w  r↔v  s↔u  t↔t
```

The table is an involution, so enciphering and deciphering are identical.
`solve_etoile.py` reproduces both normalized readings.

## 3 February 1889

Clear introduction:

> ETOILE — Pour ton dim. je t'env. ma pens., mes folles folies —

Corrected cipher:

> Evme ti ryev bszje rivu szi fisvi it jiaei. Tysti ayz mai xysv tye.

Plaintext:

> Irai te voir lundi vers une heure et demie. Toute mon âme pour toi.

The damaged clipping appears to print `jiesi` where the key requires `jiaei`
for `demie`. The corrected group is not silently presented as a diplomatic
transcription.

## 9 February 1889

Corrected cipher:

> T'ialvmuui ji tysti ayz mai. Ti rysjvmeu leiz itvi m bszje xysv itvi xviu
> ji tye.

Plaintext:

> T'embrasse de toute mon âme. Te voudrais bien être à lundi pour être près de
> toi. — Souvenirs bien affect.

The fourth symbol in the opening word is degraded (`v/r`), and the source
appears to print `leij` where the involution requires `leiz` for `bien`.
The group for `voudrais` reads `rysjvmeu` in the archived image.

No candidate plaintext has been written back into the source archive.
