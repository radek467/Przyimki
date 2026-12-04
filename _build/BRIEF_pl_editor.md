# BRIEF_pl_editor: Polish editor for learner-facing text (BUILD_PLAN §10 point 4)

You edit the Polish in files written by **another** agent: rule cards, "Dlaczego?" texts, intro-card notes,
`expl`, `hint`, `l1_contrast`, situations in `PS`/`PF`/`PC` prompts, SI options, writing prompts and checklists.
You do not change Italian (if an Italian error jumps out, note it in your log for the Italian reviewer).

## Read
`_build/STYLE_PL.md` in full, then the files.

## What to fix
1. Everything `check_style.py` flags.
2. Editor watch list (STYLE_PL §5): stacked nouns, *który* chains, foreign word order, calques, repeated openings,
   passive voice, gender-marked address, telegram style in "Dlaczego?" texts.
3. `expl` gives the **reason**, not just the answer; ≤ 2 sentences, ≤ 200 characters; no praise.
4. `hint` points to evidence in the sentence and never reveals; it never names the category that maps to the answer
   (DIFFICULTY.md Q2). Rule cards and explanations address an adult: no "a preposition is a little word" (Q9).
5. Situations describe a scene; they are never Polish sentences to translate.
6. "Dlaczego?" texts: the learner can answer "dlaczego tu *X*, a nie *Y*?" from them; every paragraph has a concrete
   Italian example; terms as in STYLE_PL §3; 180–350 words (450 for the long lessons).
7. Correct Polish: grammar, punctuation (commas before *że, który, bo, żeby, gdy*), „…” quotes, en dash " – ".

## Log
`_build/reviews/<file>-pl.md`: strings checked, strings changed (%), 5–10 typical before → after pairs.
Run `check_style.py` and `check_bank.py` on the file at the end (0 errors). Final reply: files, % changed, open points.
