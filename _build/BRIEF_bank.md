# BRIEF_bank: author brief for one lesson of the prepositions course

You write the bank files for the lessons named in your task (usually 2–3). You do **not** read the whole build plan.

## Read first (in this order)
0. `_build/DIFFICULTY.md` (item-quality standard, MUST): every scored item needs a real decision; it overrides
   looser wording below. The learner is a numerate adult at solid A2.
1. `_build/FORMATS.md` (formats, quotas, rules that apply everywhere): follow it exactly.
2. `_build/STYLE_PL.md` (every Polish string).
3. Your lessons in `_build/parts.json` (title, flags, cases with `csets`, `pairs`, `drip`) and in
   `_build/inventory/cases.tsv` / `lexical_pairs.tsv` (labels, examples, Polish government, congruency, node).
4. The rows for your cases/pairs in `_build/inventory/GROUND_TRUTH.tsv` (rule, status, **accepted_variants**,
   note). Teach only what is there. A rule you need but cannot find → stop, list it in your hand-over; do not invent.
5. `_build/inventory/pl_contrast.tsv` for the Polish traps.
6. For context only: the rule cards and explain texts of the 2 lessons before yours (`banks/rules/`, `banks/explain/`),
   so you do not repeat them and you build on them.

## Write
- `banks/rules/<L>.json`, `banks/explain/<L>.json`, and `banks/grammar/<L>.jsonl` (rule cases) and/or
  `banks/lexical/<L>.jsonl` (pairs), plus `banks/drip/<pair id>.jsonl` if your lesson has a `drip` card.
- Rule lessons: blocked practice material per case first (several GF/SI per case), then items that mix the cases of
  the lesson with the **competitors** listed in their `csets` from earlier lessons (MC, CT, SF). The engine orders
  them; you only make sure both kinds exist (GRM-08, CORE-14).
- Lexical lessons: intro card first for every target (with `forms`), then PI → PC → GF → PF, FX for non-congruent
  pairs. PI options are **only** other correct phrases from intro cards (`forms`) of this or earlier lessons; never a
  wrong preposition (PHR-05). Group targets by `node` as given.
- Every item: `target`, `confusion_set` from the inventory, a `theme`, Polish `expl` ≤ 2 sentences that gives the
  reason, `hint` that does not give the answer. Answer uniqueness: list all `variants` (GROUND_TRUTH
  `accepted_variants` included) or rewrite the sentence so only one answer fits.

## Check before hand-over
```
python -X utf8 check_bank.py banks/…/<L>.*
python -X utf8 check_style.py banks/…/<L>.*
python -X utf8 check_lexicon.py banks/…/<L>.jsonl
python -X utf8 check_difficulty.py banks/…/<L>.jsonl
```
0 errors in all four (lexicon warnings: gloss the word or replace it). Do not edit the checkers or the inventory.

## Hand-over (your final reply)
- files written, item counts by type;
- items where you were unsure (id + why), and any rule you missed in GROUND_TRUTH;
- nothing else. A different agent reviews your Italian (`BRIEF_review.md`) and your Polish (`BRIEF_pl_editor.md`).
