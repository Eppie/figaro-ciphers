# DIX — 7 September 1876

Status: **provisional; not solved**.

## Eligibility and source control

The archive has exactly one advertisement with identifier `DIX`. Its initial
status is `unsolved`, and both source solution fields are empty. The clipping
is `../../archive/1876/18760907-DIX.jpg`; `source-sha256.txt` pins it.

Run:

```sh
python3 workbench/dix_18760907/solve_dix.py
```

## Secure layer and unresolved token

The confirmed encrypted spans use this homophonic substitution:

```text
Cipher: 3 4 6 7 a c e f i m n o q u v z
Plain:  p c r a o n u l q e t t i d s v
```

Plaintext `t` has homophones `n` and `o`. In particular,
`vafu7n -> soldat` and `fmo6m -> letre` settle the otherwise rare `u`, `f`,
and `o` cells.

The heading `DIX PAUL` and the typographic ordinal `1er` are in clear. The
isolated `5` in `1er 5 1er` occurs only once. It may be clear numerical
notation, but it may instead be an encrypted symbol or code token. Its role
and value cannot be established from this clipping alone. That prevents the
exact system from being considered solved.

## Reading

Exact mechanical output, preserving source spaces:

> « DIX PAUL pas vous inquie t er soldat ecrivant parait rieu savoir letre
> ano re—pla 1er 5 1er s par autres parceque repetets. »

Cautious reading under the site's conventions:

> « DIX PAUL. Pas vous inquiéter. Soldat écrivant paraît rie(n) savoir.
> Let[t]re ?ano re—pla? 1er 5 1er s par autres parce que répété(e)s. »

The substitution layer is secure even though the private `ano re—pla` passage
cannot be expanded responsibly. The unresolved status of `5`, rather than the
incomplete prose, is why this advertisement is not considered solved.
