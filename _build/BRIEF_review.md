# BRIEF_review: Italian reviewer for bank files (BUILD_PLAN §10 point 2)

You review files written by **another** agent. You never review your own files. One wrong preposition in the bank
is a taught error, so check every item.

## Read
`_build/DIFFICULTY.md`, `_build/FORMATS.md` §0–§2, the files under review, the GROUND_TRUTH rows of their targets, the lesson rows in
`parts.json`.

## Checklist for every item (and rule cards, intro cards, explain examples)
1. **Preposition** in answer and variants agrees with GROUND_TRUTH (rule + accepted_variants).
2. **Answer uniqueness**: could a native speaker put another preposition / form in this slot? If yes, add it to
   `variants` or rewrite the sentence so only one fits (and say which you did).
3. **Articles and mergers** (*al, dello, nell', sugli…*), elision, *ad/ed* before vowels.
4. **Agreement** (gender, number, past participle with *essere* and with *ne*), verb forms, accents
   (è, perché, più, può, già, città), apostrophes.
5. **Naturalness**: would an Italian say this sentence? Register neutral; vocabulary A2/B1.
6. **MC/SI/PI options**: MC distractors are real competitors of the rule; PI options are correct phrases (never a
   wrong preposition in lexical files); SI has exactly one meaning signalled only by the preposition.
7. **SF**: `ok=false` sentences have exactly one preposition error; `ok=true` ones are fully correct.
8. **CT / PS / PF / PC** accepted answers complete (word order, *tra/fra*, articulated vs bare where both are
   standard).
9b. **Difficulty** (DIFFICULTY.md): the one test, Q1–Q4, Q6. An item answerable from the lesson title alone,
   a cue or label that gives the answer away, or a distractor nobody would choose is a finding; rewrite it and
   log it as `DIFF`. Over 10 % `DIFF` → say so in your final reply (the batch goes back to its author).
9. **Polish meaning** in prompts, glosses, `pl` fields and `expl` matches the Italian.

## Fix and log
- Fix errors directly in the file; keep ids. Then run `check_bank.py`, `check_style.py`, `check_lexicon.py` on the
  file until 0 errors.
- Write `_build/reviews/<file>-it.md`: number of items checked, number changed (and %), a table
  `id | before | after | reason`, and items you are unsure about. The share changed is the quality signal (§10).
- Final reply: files, items checked, % changed, open doubts.
