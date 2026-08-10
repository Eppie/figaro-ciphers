# Rysck correspondence — July–August 1896

Status: **three source-unsolved advertisements solved**.

## Family boundary and source control

Three unlabelled source-unsolved clippings decrypt to the same `Rysck`
signature. Two additional unlabelled records, 8 and 31 August 1896, were
already solved in the source archive; their published readings use the same
table and signature and serve only as controls. They are not dossier targets
and are not counted here.

The three target images were read directly and are pinned in
`source-sha256.txt`.

## Exact system

Every encrypted letter uses ordinary 26-letter Caesar decryption minus one:

```text
Cipher: abcdefghijklmnopqrstuvwxyz
Plain:  zabcdefghijklmnopqrstuvwxy
```

Cipher `w→v` occurs repeatedly and fixes the ordinary 26-letter convention;
`w` does not exist in the alternative 25-letter no-`w` alphabet. Reversing the
shift reproduces every printed cipher letter, including misspellings and the
signature.

## Mechanical readings

### 15 July 1896

> « I est reconnaissant de tout — vous attends tou-jours — ou et comment
> envoyer bouquin desire — repondez par annales aimees — Rysck. »

### 17 August 1896

> « Imposs. quitt. groupe vais a lucerne ebris serai gare Epinaw le 21 merci
> amie rysck. »

Cautious restoration:

> « Imposs[ible] quitt[er] groupe. Vais à Lucerne. É(c)ris. Serai gare
> Épina(y) le 21. Merci amie. Rysck. »

### 23 August 1896

> « Rappele a mer, fam. mal.-pas macfiave l. indecis sur program., devoir
> impose le votre: l'amiths RYSK. »

The final `SZTL.` is visibly printed and decrypts `RYSK.`. It was previously
excluded as a signature in the standalone corpus, but because the signature
itself is encrypted it is retained here as system evidence. The opaque
`macfiave` and `amiths` are left literal.

Run:

```sh
python3 workbench/rysck/solve_rysck.py
```
