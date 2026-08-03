# APDM series: first-pass decipherment

Status: four messages listed as unsolved in the source database have
substantially complete candidate plaintexts.

## Method

The solved APDM clipping dated 1893-08-16 supplies most of a monoalphabetic
substitution key. Comparing its published plaintext to its clipping shows that
the HTML key table intentionally has blank cells for symbols not established
from that message. Companion messages reveal three more mappings:

- `7 → g`, from `7ar56 → grace`;
- `i → o`, a homophone of `3`, from `b.i4f → m ont`;
- `n → l`, a homophone of `x`, from `z3ka4rn → journal`.

The system uses periods as word separators. It has at least three homophonic
pairs: `3/i → o`, `x/n → l`, and `9/q → d`.

`solve_apdm.py` contains the manually checked transcriptions and performs only
literal symbol substitution. It does not silently repair newspaper typos,
encryption errors, missing letters, or telegraphic grammar.

## Candidate plaintexts

### 1893-07-05

Source: `../../archive/1893/18930705-APDM.jpg`

Literal output:

> pardon ge souffre trop sans nouvelles par grace donnez seul fois adrsse
> conue ami

Conservative normalized reading:

> Pardon. (G)e [= Je] souffre trop sans nouvelles. Par grâce, donnez seul[e]
> fois ad[r]esse con[n]ue. Ami.

The first cipher glyph is hard to distinguish from lowercase `z`, which would
directly give *je*; if it is `7`, *ge* is an enciphering/spelling error. The
middle phrase remains awkward and should be treated as provisional.

### 1893-07-12

Source: `../../archive/1893/18930712-APDM.jpg`

Literal output:

> tres emu par vos deux envois j obeirai merci j ecris mon journal ne
> enverrai poste restante prive que si demandez a revoir ami

Conservative normalized reading:

> Très ému par vos deux envois. J'obéirai. Merci. J'écris mon journal. Ne
> [l']enverrai poste restante, privé, que si [vous] demandez à [le] revoir.
> Ami.

The exact attachment of *privé* is uncertain, but the substitution is clear.

### 1893-07-26

Source: `../../archive/1893/18930726-APDM.jpg`

Literal output:

> vos chers petits mots ont un peu calme ma tristesse merci du fond de l ave
> j enverrai mon journal apres {e} aout toujours tant tart si ceci vous arrive
> priere farire savoir ami

Conservative normalized reading:

> Vos chers petits mots ont un peu calmé ma tristesse. Merci du fond de
> l'â(m)e. J'enverrai mon journal après [?] août. Toujours tant, ta(n)t. Si
> ceci vous arrive, prière [de] fa[ir]e savoir. Ami.

The standalone cipher symbol `e`, between *après* and *août*, is unresolved. It
may represent a date numeral rather than a letter. `ave`, `tart`, and `farire`
are literal substitution results and appear to be source encryption errors.

### 1893-09-06

Source: `../../archive/1893/18930906-APDM.jpg`

Literal output:

> vos duex lettres m ont fait terriblement de mal vous etes encore souffrante
> et votre pauvre amitie pour moi diminue je veux tout tout souffrir mais par
> grace promettez moi de soigner la chere idole envoyez moi par lettre charge
> adresse habituelle le ticket d abonnement j ai le moyen d obtenir ma
> correspondance bien malheureux et aimant ami

Conservative normalized reading:

> Vos d(e)ux lettres m'ont fait terriblement de mal. Vous êtes encore
> souffrante et votre pauvre amitié pour moi diminue. Je veux tout, tout
> souffrir, mais par grâce promettez-moi de soigner la chère idole.
> Envoyez-moi, par lettre chargé[e], adresse habituelle, le ticket
> d'abonnement. J'ai le moyen d'obtenir ma correspondance. Bien malheureux et
> aimant ami.

`duex` is the literal result and is almost certainly an enciphering
transposition for *deux*. The rest is high-confidence; accents, apostrophes,
and modern punctuation are editorial normalization.

## Confidence and next checks

- Cipher identification and the bulk of all four plaintexts: high confidence.
- Manual transcription: checked against the source images after using
  Tesseract only as a rough draft.
- Bracketed repairs and the awkward 1893-07-05/1893-07-12 grammar: provisional.

Run the literal decipherment:

```sh
python3 workbench/apdm/solve_apdm.py
```
