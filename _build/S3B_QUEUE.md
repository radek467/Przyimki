# S3b work queue (L06–L29), started 2026-11-21

Order per lesson: pass (L06–L08 full rewrite / L10–L29 `BRIEF_s3b.md`) → Italian review → Polish edit.
Originals: `reviews/difficulty/orig/`. Max 3 agents at once; each agent one lesson (two stalled when given two).

| Lesson | pass | IT review | PL edit |
|---|---|---|---|
| L06 | ✓ | ✓ (+ second look) | ✓ |
| L07 | ✓ | ✓ | ✓ |
| L08 | ✓ | ✓ | ✓ |
| L10 | ✓ (73 % changed) | ✓ | ✓ |
| L11 | ✓ (61 %) | ✓ + second look ✓ | – |
| L12 | ✓ (79 %) | ✓ + second look ✓ | – |
| L13 | ✓ (69 %) | ✓ + second look ✓ | – |
| L14 + drip sopra | ✓ (87 %) | ✓ + second look ✓ | – |
| L15 + drip davanti.a | ✓ | ✓ (2 answer-key errors fixed) | – |
| L16 + drip vicino.a | ✓ (81 %) | ✓ (DIFF 70 %) + second look ✓ | – |
| L17 + drip dentro | ✓ (94 %) | ✓ + second look ✓ (037 changed again → look with L21 review) | – |
| L18 + drip in.cima.a | ✓ (100 %) | ✓ (DIFF 80 %, mostly hints, fixed by reviewer; 010 option change → final spot audit) | – |
| L20 + drip prima.di | ✓ (100 %) | ✓ (DIFF 12.7 %, fixed by reviewer; 028, 050–052 → second look with L21 review) | – |
| L21 | ✓ (100 %) | not done (log empty, restart 2026-11-30) | – |
| L23 | half done (21/51), finishing 2026-11-30 | – | – |
| L22 + drip dopo | ✓ (100 %) | – | – |
| L24 + drip durante | restarted 2026-11-30 (0 changed before) | – | – |
| L25 + drip a.causa.di (lexical) | running 2026-11-30 | – | – |
| L26–L29 | – | – | – |

After all: raise `TR_REQUIRED` in `check_difficulty.py`, rebuild `--upto=L29`, `simulate.js --all`, `verify.js`, BUILD_PLAN S3b row + log.
For the pass-lessons (L10+) the Italian reviewer checks changed items + all `tr` meaning; the Polish editor checks every `tr` and changed Polish strings.

Rebuilt 2026-11-23 with L01–L08 complete (kurs-przyimki.html, checks pass).
2026-11-24: new check D-COPY (item = card/explanation example); fixed in L01, L03, L05, L13 by changing the card/explanation example. BRIEF_s3b now names copies and TF prompts that print the answer.
2026-11-24: DIFFICULTY Q2 corrected: either/or hints whose halves map onto the options are forbidden (was cited as a good example); check D-HINT2 warns; PL editors fix them.
Next IT reviews: L15 + second look of L13 reviewer ids; then L16, L17, L18 …
Rule from 2026-11-24: second looks only for items whose Italian changed; hint-only changes go to the PL editor + final spot audit (hints show only after a wrong first try). New warning D-HINT3 ("kusi", yes/no article hints).

2026-11-30: **S3b complete for L01–L29 + all drip cards.** Author passes L23–L29, Italian reviews L21–L29, Polish edits L11–L29 done; L11-020, L17-007/008, L18-030, L21-044, L23-013/040, drip a.causa.di-009 made neutral by hand; L26 induction redesigned. `TR_REQUIRED` = L01–L29 + loc.*; rebuilt `--upto=L29` (1,747 items), bank/style/difficulty/inventory 0 errors, simulate --all ok (70 % max 39.6 min), verify.js ALL PASS.
Open: learner-family terms (mia sorella, mio padre, I miei figli) in ~30 items; L26-039 *i miei figli*; D-MC2 warnings L27 016/054/055 accepted; L29 018/020/030 *di* with two infinitives; GT row da.a.month is `variant`.
