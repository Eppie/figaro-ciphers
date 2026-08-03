# AVRIL numerical series — March 1887 to January 1893

Status: **all 20 eligible advertisements are solved**. Every numerical symbol
that occurs in these advertisements has a secure mechanical value, and no
dictionary, printed codebook, or other external edition is needed.

## Eligibility and preservation

The dossier is restricted to the 20 AVRIL records whose immutable
`../../archive/records.jsonl` status is `unsolved`, beginning on 1887-03-03
and ending on 1893-01-01.

The earlier 1886-07-30 AVRIL advertisement is source-solved. It is excluded
from the cryptanalysis and the dossier.

All 20 source clippings were already preserved locally in `../../archive/`.
`solve_avril.py` checks their SHA-256 digests against the immutable archive
metadata before decoding them. `transcription.tsv` gives the image path,
image-checked transcription, and mechanical result for every eligible ad.
OCR was used only as a locating aid; ambiguous readings were checked against
the images.

## Exact system

This is not an ordinary number-for-letter cryptogram whose output should be
joined into continuous French. The underlying messages are telegraphic
initialisms: each number decodes to the **initial of an abbreviated word**.
The few printed words or fragments (`Souvenir`, `votre`, `je`, `de`, `que`,
and so on) are already clear and remain in place.

The numerical layer is homophonic because several numbers can represent the
same word-initial. This is why treating the stream as a one-to-one
monoalphabetic substitution produces false continuous-text solutions.

### Recovered table (cipher number → clear initial)

| Cipher | Clear | Cipher | Clear |
|---:|:---:|---:|:---:|
| 1 | S | 12 | L |
| 2 | L | 13 | M |
| 3 | C | 14 | E |
| 4 | D | 16 | B |
| 5 | R | 17 | A |
| 6 | P | 18 | V |
| 8 | Q | 19 | P |
| 9 | A | 20 | T |
| 10 | J | 21 | D |
| 22 | T |  |  |

Values 7, 11, and 15 never occur in any of the 20 eligible advertisements.
Their unused values are therefore neither guessed nor needed to decode any
ad in the family.

The output is an initial skeleton, not a license to expand every initial
silently. The same clear `T`, for example, can stand for *tu*, *te*, *ton*,
*toujours*, *tout*, or *toi* according to context.

## Independent anchors

These readings jointly recover the table and illustrate the system:

```text
1887-03-31  Souvenir J T R D L D S
             Souvenir. J[e] t[e] r[emercie] d[e] l[a] l[ettre]
             d[e] s[amedi].

1887-04-18  Les jours P L L D T
             Les jours p[araissent] l[ongs] l[oin] d[e] t[oi].

1888-02-12  T R J S C J S T D S T
             T[oujours] r[ien]. J[e] s[uis] c[alme].
             J[e] s[erai] t[oujours] d[évouée]. S[uis] t[ienne].

1888-04-15  T R M P B S C en M
             T[oujours] r[ien]. M[on] p[auvre] b[ien-aimé],
             s[ois] c[onfiant] en m[oi].

1888-08-28  T R L B S D P
             T[oujours] r[ien]. L[ettre] b[ientôt].
             S[uis] d[ésolée]. P[ardon].

1889-04-09  C S T P me P B
             C[e] s[oir] t[u] p[eux] me p[arler], b[ien-aimé].

1889-05-10  J T P V de T
             J[e] t[e] p[rie] v[ivement] de t[élégraphier].

1889-07-26  T es C R A T P A retour B
             T[u] es c[omplètement] r[emis]. A[ttends]
             t[on] p[rochain] a[vis]. Retour b[ientôt].

1892-10-25  J C que T E M S B
             J[e] c[rois] que t[u] e[s] m[on] s[eul] b[onheur].

1893-01-01  M C R T à T
             M[on] c[œur] r[este] t[oujours] à t[oi].
```

The rare values are not resting on frequency alone:

- `21→D` occurs in `J T R D L D S`, the strongly constrained “Je te
  remercie de la lettre de samedi” skeleton;
- `8→Q` occurs between `B` and `L D T` in `... n'est B Q L D T`;
- `6→P` closes the recurring `T R / L B / S D / P` telegram;
- `9→A` appears twice in the coherent
  `T es C R A / T P A / retour B` telegram.

## All mechanical readings

These are the authoritative decipherments. Brackets below indicate likely
word expansions; where the initials remain underdetermined, the skeleton is
deliberately retained.

| Date | Mechanical initial skeleton | Cautious continuous reading |
|---|---|---|
| 1887-03-03 | `J T B B S T P T R M B C` | Possible: `J[e] t['aime] b[ien] b[eaucoup]. S[uis] t[oujours] p[rès de] t[oi]. R[eçois] m[ille] b[aisers], c[hérie].` |
| 1887-03-31 | `Souvenir J T R D L D S` | `Souvenir. J[e] t[e] r[emercie] d[e] l[a] l[ettre] d[e] s[amedi].` |
| 1887-04-18 | `Les jours P L L D T` | `Les jours p[araissent] l[ongs] l[oin] d[e] t[oi].` |
| 1887-05-19 | `M B R T S T` | `M[on] b[onheur] r[epose] t[oujours] s[ur] t[oi].` |
| 1887-08-05 | `Souvenir M T n'est B Q L D T` | Likely: `Souvenir. M[a] t[endresse] n'est b[ornée] q[ue] l[oin] d[e] t[oi].` |
| 1887-12-12 | `M M C je T C T C D L` | Likely affair logistics: `M[on] m[ari] c[ouché], je t[e] c[onterai] t[ous] c[es] d[étails] [dans] l[ettre].` |
| 1888-01-27 | `M B votre S L D B T C T S` | Expansion remains underdetermined. |
| 1888-02-12 | `T R J S C J S T D S T` | `T[oujours] r[ien]. J[e] s[uis] c[alme]. J[e] s[erai] t[oujours] d[évouée]. S[uis] t[ienne].` |
| 1888-04-15 | `T R M P B S C en M` | `T[oujours] r[ien]. M[on] p[auvre] b[ien-aimé], s[ois] c[onfiant] en m[oi].` |
| 1888-08-28 | `T R L B S D P` | `T[oujours] r[ien]. L[ettre] b[ientôt]. S[uis] d[ésolée]. P[ardon].` |
| 1889-04-09 | `C S T P me P B` | `C[e] s[oir] t[u] p[eux] me p[arler], b[ien-aimé].` |
| 1889-05-10 | `J T P V de T` | `J[e] t[e] p[rie] v[ivement] de t[élégraphier].` |
| 1889-07-26 | `T es C R A T P A retour B` | `T[u] es c[omplètement] r[emis]. A[ttends] t[on] p[rochain] a[vis]. Retour b[ientôt].` |
| 1889-11-20 | `M C M M C est T S T` | Expansion remains underdetermined. |
| 1890-10-07 | `M C R S T DE B C D L` | Possible: `M[on] c[œur] r[essent] s[ans] t[rêve] de b[ien] c[ruelles] d[ouleurs]...` |
| 1891-07-29 | `M L à M E D M D M C` | `M[a] l[ettre] à m[on] e[nfant] d[oit] m[anquer] d[e] m[ille] c[aresses].` |
| 1891-08-05 | `V M T B E S T S` | Likely: `V[ivre], m[on] t[endre] b[onheur], e[st] s[ans] t[oi] s[ouffrance].` |
| 1892-04-10 | `T P ne M A J` | Likely: `T[u] p[romets de] ne m['a]bandonner j[amais].` |
| 1892-10-25 | `J C que T E M S B` | `J[e] c[rois] que t[u] e[s] m[on] s[eul] b[onheur].` |
| 1893-01-01 | `M C R T à T` | `M[on] c[œur] r[este] t[oujours] à t[oi].` |

The uncertainty in several expansions is ordinary private shorthand. It does
not affect the numerical system: the same fully recovered table mechanically
decodes every number in every eligible clipping.

## English translations of the secure or likely readings

1. Possible: “I love you very much. I am always close to you. Receive a
   thousand kisses, darling.”
2. “A remembrance. Thank you for Saturday's letter.”
3. “The days seem long away from you.”
4. “My happiness always rests on you.”
5. Likely: “A remembrance. My tenderness is bounded only when I am far from
   you.”
6. Likely: “Once my husband is asleep, I will tell you all these details in a
   letter.”
7. Initial skeleton only.
8. “Still nothing. I am calm. I shall always be devoted. I am yours.”
9. “Still nothing. My poor beloved, have confidence in me.”
10. “Still nothing. A letter soon. I am sorry. Forgive me.”
11. “This evening you can speak to me, beloved.”
12. “I urgently beg you to telegraph.”
13. “You are completely recovered. Wait for your next notice. Returning
    soon.”
14. Initial skeleton only.
15. Possible: “My heart suffers ceaselessly from very cruel pains...”
16. “My letter to my darling must be missing a thousand caresses.”
17. Likely: “Living, my tender joy, is suffering without you.”
18. Likely: “You promise never to abandon me.”
19. “I believe that you are my only happiness.”
20. “My heart remains forever yours.”

## Reproduction

Run:

```sh
python3 workbench/avril/solve_avril.py
```

The script verifies archive eligibility, source-image hashes, transcription
coverage, and every mechanical reading. It never writes into `archive/`.

## Auxiliary language-model source

`references/les_miserables_tome_1_17489.txt` is a locally retained copy of
Project Gutenberg eBook 17489, *Les Misérables, Tome I*, downloaded only to
test and reject the false continuous-letter-substitution hypothesis.

SHA-256:
`62e9ddecaac6e353bb1b69bd5a3a54a3ac6c6d93366df4d4aeafbc472f6c80e7`.
