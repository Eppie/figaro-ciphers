# VTA series: decipherment

Status: **all 19 advertisements solved**.
Fifteen yield complete or nearly complete readings. Four have a localized
uncertainty caused by incorrect ciphertext, defective syntax, or an
unidentified proper name; the uncertainty is retained explicitly below.

## Cipher

The messages use a substitution alphabet with several homophones. Periods and
spaces remain visible. Strong cribs include:

- `nvd8 pl843 → BLUE DRESS`
- `qvxf8l4 → FLOWERS`
- `+x5pmh +xl5t6r → MONDAY MORNING`
- `pmlvt5r → DARLING`
- `nt85mt+ 87 → BIEN-AIMÉE`

The writer regularly selected the wrong cipher symbol, transposed symbols, or
omitted letters. The newspaper printing introduces further ambiguity between
characters such as `l/1`, `5/6`, `7/8`, and `f/t`. `solve_vta.py` therefore
produces a mechanical literal substitution only. The readings below repair
obvious errors in brackets and retain genuinely unresolved text as `[?]`.

The alphabet combines plaintext `i/j`: cipher `t` supplies either letter
according to context. This resolves `V8td427` as `Lejuste`, `tmou4` as
`Jack[s]`, and `Tm2185p4` as `J'attends`, while the same symbol gives `i` in
ordinary words. Cipher `u` normally means `k` (`tmou4` = `Jack[s]`,
`vtu8` = `like`), but the writer repeatedly selected it where `i` was intended
in `visit`, `writing`, `j'aime`, and `impatience`.

OCR was used only for draft transcription. The decisive ciphertext and every
crib were checked visually against the clipping images.

## Readings

### 1877-08-28 — high confidence (`VTAJ`)

Source: `../../archive/1877/18770828-VTAJ.jpg`

Clear preface and normalized decipherment:

> Do miss you, ch[ère] p[etite] ch[ose], so much. T. 2487-1-3. Such a long
> time since I haven't felt your lips on my lips.

This clipping is easy to miss because its identifier is `VTAJ`, not
exactly `VTA`, but it uses the same cipher and endearment. The encrypted
`4do8` and `q802` literally give `suce` and `fect`; context requires `such` and
`felt`, each with one wrong cipher symbol. The printed cross in `2t+8` is the
ordinary cipher symbol `+`, giving `time`.

### 1877-09-01 — high confidence

Source: `../../archive/1877/18770901-VTA.jpg`

> Your letters are always too short, so chatter away. I like it. Write under
> cover of Mr Bernard Colmant, Mont-Sainte-Geneviève. Quite safe.

`Bernard`, `Colmant`, and `Mont-Sainte-Geneviève` come from the encrypted
address. The last is a village in Hainaut, Belgium.

### 1877-09-14 — high confidence

Source: `../../archive/1877/18770914-VTA.jpg`

> You are such a dear *petite chose* of mine. Don't you excite yourself so
> much; you will lose your good looks, and your beauty being mine, you must be
> very careful about it. Come to Margate as soon as you can; it would make me
> so happy.

The French endearment *petite chose* means “little thing.”

### 1877-09-18 — high confidence

Source: `../../archive/1877/18770918-VTA.jpg`

> I have a great deal of trouble now about my brother's marriage just now;
> your sight will be a godsend to me. I will wait for you in Margate on
> Thursday. — Shirley, Sunday.

### 1877-09-27 — high confidence

Source: `../../archive/1877/18770927-VTA.jpg`

> I have written to Topsy so that you might talk about me there. Have not been
> able to go to Margate to post letter yet. Since your visit, [I] love you
> better than ever.

### 1877-10-03 — mostly high confidence

Source: `../../archive/1877/18771003-VTA.jpg`

> Have you forgotten me? I expected a letter today and got none. Did you get
> letter and parcel quite safe? I am free on Friday; what am I to do? I see
> you are w[r]iting to `[por?lise]` again. I won't read it, but am dying with
> jealousy. Why to him, not to me? I love you so well and so truly, my own
> darling. Wish I could write and tell you all there is in my heart. Write
> soon; I am dying for it, else I will think you don't care for me any longer.
> — Shirley, Monday.

The eight-character name or word after “writing to” remains unresolved. Its
literal partial decode is `por?lise`.

### 1877-10-04 — mostly high confidence

Source: `../../archive/1877/18771004-VTA.jpg`

> Was so happy to get two letters this afternoon. Will go to Margate Friday
> evening to send you books. Will put letter into middle one; search well. Of
> course you are *ma chère petite de moi maintenant et toujours*. Manage to go
> and see Topsy again soon. — Shirley, Monday night.

The French is non-idiomatic but means approximately “my dear little one, mine
now and forever.” The source actually prints the clear word `Mariage`; context
almost certainly requires `Manage`. The damaged cipher groups around `Will`,
`middle`, and `de moi` contain several wrong or omitted symbols, but the
sentence structure fixes the reading.

### 1877-10-09 — high confidence

Source: `../../archive/1877/18771009-VTA.jpg`

> Afraid I made a blunder. Mme Lejuste sent me bill for white flowers and I
> stupidly paid it. Is it you or I who wrote for them? — Margate, Saturday.

`V8td427` reads `Lejuste` exactly once cipher `t` is recognized as the combined
plaintext `i/j` value. “White flowers” is also exact.

### 1877-10-12 — high confidence

Source: `../../archive/1877/18771012-VTA.jpg`

> When is it you want me to go London again? Hope to see you in Margate
> before. If possible avoid 22nd. *Petite chose bien-aimée*, I love you so.
> Have you got safe letter? — Shirley, Tuesday.

The French phrase means “beloved little thing.”

### 1877-10-17 — partial, French

Source: `../../archive/1877/18771017-VTA.jpg`

> Tu n'as pas eu déjeuner plusieurs jours, mais lettre, pet[ite] chose, je
> t'aime bien. J'attends nouvelles. — Shirley, Monday.

Translation:

> You have not had lunch for several days, but `[the syntax involving
> “letter” is defective]`, little darling; I love you dearly. I am waiting for
> news.

The deciphered words `mais lettre` are mechanically secure, but the French
syntax is incomplete or corrupt, so no missing relationship is supplied in the
translation. The run printed as `t82mu + 7 nt 85` normalizes to `je t'aime
bien`: cipher spaces are unreliable, `t` supplies `j`, and `u` was mistakenly
used for the intended `i`.

### 1877-10-20 — high confidence

Source: `../../archive/1877/18771020-VTA.jpg`

> Have posted myself Sunday evening, your mother's letter at Jeumont; did not
> dare changing direction. Must be in Margate. Received 33, not 32 yet.
> — Shirley, Thursday.

### 1877-10-23 — high confidence

Source: `../../archive/1877/18771023-VTA.jpg`

> Wednesday morning at about twelve.

One symbol in *twelve* is an apparent enciphering error.

### 1877-10-31 — high confidence

Source: `../../archive/1877/18771031-VTA.jpg`

> Sent blue dress by unknown commission for Mme la C., giving no name. Cheer
> up and take care of yourself for my sake. If you can, leave on the sixth
> — to-morrow Tuesday week. — Monday.

The ciphertext after `sixth` literally approaches `to morrpy Tuesday week`;
`to-morrow` requires two of the writer's common wrong-symbol repairs. The
internal calendar confirms it independently: the message is dated Monday
29 October, and “to-morrow Tuesday week” is Tuesday 6 November.

### 1877-11-06 — mostly high confidence

Source: `../../archive/1877/18771106-VTA.jpg`

> Got Jack's answer and 40. Have written to him under false pretence to quieten
> your mind. Have you got letter sent in parcel yesterday, and did you like
> `[what was]` for `[you]`, *petite chose chérie*? — Shirley, Saturday.

`tmou4 m5f8l` gives `Jack[s] anwer`, fixing “Jack's answer”; the cipher omits
the `s` in `answer`. The newspaper prints `Yot` for `Got` and twice prints
`Slave` where syntax requires `Have`. The object after “did you like” is absent,
while the clear word `for` remains, so the two bracketed additions are
editorial. The French endearment means “dear little thing.”

### 1877-11-09 — mostly high confidence

Source: `../../archive/1877/18771109-VTA.jpg`

> Greatly disappointed at your coming so late. Will write and send you the
> `[wool]` Friday morning. — Shirley, Wednesday.

“Friday morning” is secure. The preceding group literally deciphers as `wopl`;
`wool` requires only one wrong cipher symbol, is the only ordinary English
repair, and fits the series' recurring clothing and parcel context. It is
therefore retained as a high-confidence editorial repair rather than literal
output.

### 1877-11-11 — high confidence

Source: `../../archive/1877/18771111-VTA.jpg`

> You will have this Monday morning for your lunch, my darling *petite chose*.
> I love you very much. Don't fail. — Friday.

### 1877-12-07 — mostly high confidence

Source: `../../archive/1877/18771207-VTA.jpg`

> You are [my] little darling, and [I] love you with all [my] heart. Will tell
> all about our `[shop time?]` when [I] will have time to write.
> — Woking, Thursday.

The ciphertext literally gives `shoptine`. `shop time` requires one wrong
symbol plus a missing space and is the closest reading; `shopping` requires two
wrong symbols. Neither can be treated as certain.

### 1877-12-20 — mostly high confidence, French/English

Source: `../../archive/1877/18771220-VTA.jpg`

> Got 61. *Chère petite chose, que notre amour ne te rende pas malheureuse. Ne
> me fais pas wish que tu m'aimes moins.* Will be [at] Woking Friday. Write
> there. — Margate, Tuesday.

Translation:

> Got 61. Dear little darling, may our love not make you unhappy. Do not make
> me wish that you loved me less. I will be at Woking Friday. Write there.

The clipping prints `Yot 61`, clearly intended as `Got 61`, and later prints
`Will be Woking friday`; Woking is confirmed as the place by the 7 December
dateline, so `[at]` is supplied. The writer switches to the English word *wish*
inside the French sentence.

### 1877-12-22 — high confidence

Source: `../../archive/1877/18771222-VTA.jpg`

> Growing with impatience and want of seeing you. — Rail, Thursday.

## Confidence

- The recovered alphabet and repeated endearments: high confidence.
- Fifteen continuous readings: high or mostly high confidence.
- Bracketed repairs: editorial, based on context and one-symbol errors.
- The 3 October male name, the syntax around `lettre` on 17 October, the
  missing object on 6 November, and `shop time` on 7 December remain open.
- No candidate plaintext has been written into the source archive.

Run the literal substitution:

```sh
python3 workbench/vta/solve_vta.py
```
