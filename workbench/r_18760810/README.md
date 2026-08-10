# R. — 10 August 1876

Status: user-supplied solution, with the key, source identity, and two disputed
passages checked manually against the clipping. This advertisement was unsolved
in the archived snapshot but the source database has since published its own
solution of it, so it is retained as completed work and is not counted among
this workbench's results.

Source: `../../archive/1876/18760810-R.jpg`

## Cipher

The system is Atbash on the alphabet, except that plaintext vowels are replaced
by digits in reverse order:

- `a → 5`
- `e → 4`
- `i → 3`
- `o → 2`
- `u → 1`

The consonant pairs are `b↔y`, `c↔x`, `d↔w`, `f↔u`, `g↔t`, `h↔s`,
`j↔q`, `k↔p`, `l↔o`, `m↔n`, and `r↔i`, with `a↔z` and `e↔v` completing
ordinary Atbash. Because vowels use digits, the letter members which would
decipher to vowels are normally unused.

What can look like cipher `9` and `0` in the clipping is old type for lowercase
`q` and `o`. Thus `q → j` and `o → l`; the solution does not require special
numeric mappings for 9 or 0. The clear year `1871` is left unchanged.
Standalone cipher `e` gives `v`, editorially expanded as `v[ous]`.

Confirming anchors:

- `xs5ti3m → chagrin`
- `e2b4a → voyez`
- `5n34 5w2i44 → amie adoree`

`solve_r.py` implements the decipherment and exercises these anchors.

## Plaintext

> Que voulez-v[ous] que je fasse ? V[ous] oublier est impossible, ne plus
> v[ous] voir aussi ; je crois que v[ous] pensez comme moi sur ce sujet.
> Octobre 1871 n[ous] a liés l'un à l'autre d'une façon indissol[uble].
> Puis[que] n[os] projets ne peuv[ent] se réalis[er], puisq[ue] je ne puis
> v[ous] vouer ma vie, à v[os] pieds de qui j'aurais voulu la passer, il faut
> que l'un de n[ous] ait le courage de rompre le lien qui n[ous] lie. C'est à
> moi de le faire : la vie ici sans v[ous] m'est odieuse. Pauvre dans un
> milieu riche, je souffre tous les jours de ma posit[ion], n'espérant plus
> réussir : je suis d'une famille qui [nous] méprisent et nous déchirent
> chaq[ue] jour, je v[ous] l'ai dit : sans ma mère, je ser[ais] déjà parti
> (laissez-v[ous] dire que v[ous] lui plaisez beauc[oup], Lucie, et la ruine
> de m[es] espér[ances] lui a fait bien du chagrin) ; elle y est presq[ue]
> décidée, le jour où elle consent[ira]. Je partirai. Il le faut pour [vous]
> comme pour moi ; car si m[on] amour p[our] v[ous] est touj[ours] aussi
> sincère, il y a des jours où je perds la tête et où je serais capable de
> tout pour v[ous] avoir à m[oi] [tout] seul ; v[ous] voyez donc qu'il faut
> que je parte. Quelq[ue] dur que ce soit. [A]mie adorée.

The bracketed expansions follow the source site's conventions and remain as
supplied; only the points below were re-adjudicated from the pixels.

## Source checks

The lowest-quality passage enlarges to:

> elle y est presq[ue] décidée, le jour où elle consent[ira]. Je partirai.

The prior tentative reading “elle n'y est pas contraire” is therefore rejected.

The clipping also clearly prints `2w341h4`, which deciphers normally as
`odieuse`. There is no extra cipher `j` in this word, so the proposed
`od(j)ieuse` accident de chiffrement is not present in the archived source.

No candidate plaintext has been written back into the source archive.
