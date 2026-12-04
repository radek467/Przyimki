# BRIEF_s4: addendum to BRIEF_bank.md for S4 authors (L30–L57), written 2026-11-30 from the S3b findings

Read `BRIEF_bank.md` first, then this. Where they differ, this file wins. Examples of finished lessons in the new
standard: `banks/lexical/L25.jsonl` (lexical), `banks/grammar/L26.jsonl`, `L28.jsonl` (rule), `banks/drip/loc.durante.jsonl`.

## Always (the faults S3b had to repair in L10–L29)
1. **`tr` on every scored item** (DIFFICULTY Q12): natural Polish of the whole correct Italian sentence (≤ 160 chars);
   CT: both lines joined by ` / `; PS/PF: model answer; IC items get none. `check_difficulty` makes it an error.
2. **The learner is addressed neutrally.** No spouse/partner, no own children, no first-person sentence whose Polish
   or Italian forces gender (`sono stanca`, `kupiłem`). Use named third persons (Luca, Marta, Paolo, Giulia …) or
   impersonal/2nd person. Siblings/parents of a named person are fine.
3. **Hints (`hint`) point at a word in the sentence and draw no conclusion.** Never: either/or ("miasto czy kraj?"),
   yes/no whose answer is the solution, the category that maps one-to-one onto the answer, the answer in Polish.
   **Vary the formula**: no opening ("Spójrz na…", "Porównaj…") may occur in more than ~5 hints of a lesson.
4. **`l1_contrast` is item-specific or empty.** Never copy one sentence onto several items; never restate the rule card
   or say "Polish has no articles". Use it only for a real Polish trap of that item.
5. **No item's correct sentence equals a rule-card/explanation example or an induction example** (D-COPY). Write the
   card and explanation with sentences/noun phrases that no item uses.
6. **No preposition > 50 % of GF/MC answers** (D-SAME). No label/translation after a gap (D-LABEL), no preposition
   in a PS cue (D-CUE).
7. **MC options are real competitors** (calques Poles produce, merged-article errors, the neighbouring case), 3–4 options;
   no filler options nobody would choose, no unmerged `di la`. SF `ok=true` sentences contain a tempting-but-right
   choice. SF errors are errors a Polish speaker really makes.
8. **Uniqueness**: for every free-typed gap think of all natural Italian answers (`dopo di/dopo`, `fino a/fino alle`,
   `in/a` before months, `di/da`) and either list them in `variants` or rewrite until one fits. Add continuation
   clauses that exclude the rival. Variants come from GROUND_TRUTH `accepted_variants`.
9. **Nothing untaught**: every answer uses a form taught by this lesson's card/explanation, an earlier lesson, or certain
   A2 knowledge (Q6b). If you need a new form for a boundary item, put it on the card/explanation first.
10. **Induction questions** (when the lesson has `ind`): predict a new case, find the counter-example or choose the rule
    that fits all examples; never "point at the repeated word"; never name the category and print the answer.
11. **≥ 1 item in 5 on the rule's boundary** (Ø, competing government, ci/ne vs full phrase).
12. Vary frames and names: no place name or sentence frame in more than 3 items; no answer 3 times in a row unless the
    lesson is blocked phrase practice.
13. Explanation ≤ limit in FORMATS.md (usually 180–350 words, 450 for some); rule card ≤ 3 sentences, one bold form each.

## Lexical lessons (L30–L37, L39–L41, L43–L46, L52–L54)
Intro card per target with `forms`; PI = 3–4 real phrases with **meaning competition** (context decides, not a
category hint); PC/PF situations must not echo the Polish preposition word for word; FX uses the calques Poles actually
produce (e.g. *aspettare per* , *chiedere a qualcuno di* wrong frames) and never puts a wrong preposition into a
learning file (T1). Polish government pairs: see `lexical_pairs.tsv` (congruency tag decides extra relearning, PHR-08).

## Drip cards
`banks/drip/<id>.jsonl` (see finished ones): 7–11 short items, all with `tr`, answers must vary (no D-SAME), never
a lesson-title giveaway.

## Hand-over (final reply: ≤ 12 lines)
files, counts by type, `check_*` results, doubts (id + why). Nothing else.
