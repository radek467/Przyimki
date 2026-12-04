# DIFFICULTY: the item-quality standard (MUST for every author, reviewer and editor)

Written 2026-11-20 after learner feedback on L01: the items were patronising. The learner is a numerate
adult at solid A2 (profile). Prepositions start from zero, but the learner's reasoning and Italian do not. An item they
can answer by knowing only the lesson title teaches nothing. It also fails CORE-16: a difficulty must be
"meaningful", and an item that takes no thought is not retrieval practice (CORE-01).

This file overrides any looser wording in `FORMATS.md` and `BRIEF_bank.md`. Quotas and formats in `FORMATS.md`
stay as they are.

## The one test

> **Could someone who knows only the lesson title ("di", "a", "con"…) answer this item without reading the sentence?**
> If yes, the item is rejected.

Every scored item must need **a decision that depends on the sentence**: which preposition, which form, Ø or not,
which of two readings. Recognising the lesson's own preposition is not a decision.

## Rules

**Q1. Real competitor in every item.** Each GF, MC, SF, CT, PS and TF must have at least one answer that is
**plausible but wrong** for a Polish speaker at A2. Sources, in this order:
1. the Polish calque (*z* → *con / da*; *do* → *a / in / da*; *w* → *in / a*; *od* → *da / di*; *o* → *di / su*;
   *na* → *su / a / in*);
2. prepositions taught in earlier lessons, or other cases of this lesson that need a different form;
3. **Ø** (no preposition), when Polish has none or the learner may add one;
4. form traps: *d'* vs *di*, *a* vs *ad*, *a* vs *alle*, capital letter at the start of a question.

From the **first** lesson on, **≥ 50 % of blocked-phase items have the lesson's preposition as the wrong answer**,
or need a form choice, so that the slot is never predictable. Blocked practice (GRM-08) means one *case* at a
time. It does **not** mean that every gap is the same word.
In lesson 1 (only *di* taught), the competition comes from Polish calques, Ø and *d'* (the learner is A2 and
knows *a, in, da, con* passively). From lesson 2 on, it comes from every earlier lesson.

**Q2. Prompts must not give the answer away.**
- PS cue words never contain the target preposition or a phrase that contains it (`(di dove / …)`, `(da bambino / …)`,
  `(con chi / …)` are forbidden). Give the content words only: `(bicicletta / Anna)`.
- A cue in parentheses after a gap never translates the gap (`(od maja)`, `(w maju)`) and never names the case
  (`(właściciel)`, `(słuchacz)`, `(ile to trwa)`). If a sentence needs a cue to be unique, rewrite the sentence so
  that the context decides.
- Hints point to evidence in the sentence (the verb, the time word, what is being measured). They never name the
  category that maps one-to-one to the answer. "Kto jest właścicielem?" in a lesson where owner = *di* is a giveaway.
  An either/or hint whose two halves map one-to-one onto the options ("ruch czy pobyt?", "miasto czy kraj?",
  "liczba pojedyncza czy mnoga?", "jest określenie czy nie?") gives the answer away and is forbidden. A hint
  names a **word in the sentence** to look at, without saying what to conclude: "Spójrz na czasownik *abito*.",
  "Co mówi słowo *ancora*?", "Porównaj *Svizzera* i *Ginevra*." Vary the wording; one formula repeated in many hints
  becomes a cue itself.

**Q3. Distractors that a Pole would actually choose.** MC options and SF errors must be errors that Polish
speakers really make: calques, overgeneralisation from the previous lesson, wrong form. A distractor that nobody
would pick (*Faccio un regalo ___ Marta*: a | di) is filler. If you cannot find a real competitor, use another
item type.

**Q4. SF items test judgement.** The error comes from Q3 (never a random preposition). Correct sentences
(`ok=true`) contain a choice that looks wrong to a Pole but is right (*Vado in Spagna*, *Sono di Cracovia*,
*un libro di cucina*, *Abito qui da due anni*, *Telefono a Marta*). A correct sentence that is obviously correct
is a free point.

**Q5. Sentences are A2+ Italian.** 6–14 words, natural; past tenses, *perché*-clauses and questions are allowed
from lesson 1. Vocabulary: Profilo list, so it does not have to be A1-only. The difficulty sits in the preposition
decision, never in rare words (CORE-16: no difficulty from noise).

**Q6. Every lesson has boundary items.** At least 1 in 5 items per lesson sits on the **boundary of the rule**,
where the obvious extension fails: Ø where Polish has a preposition, another preposition where the lesson's
preposition seems to fit, or a minimal pair that differs only in meaning (*la foto di Anna*: photo of Anna or
Anna's photo). The rule card must name these boundaries.

**Q6b. Hard, never a guess (CORE-16 MUST: present arbitrary items before testing them).** Every boundary answer
that is not the lesson's own preposition must be (1) shown on this lesson's rule card or in its explanation, or
(2) taught in an earlier lesson, or (3) certainly known at A2 (*a* + city, *in* + country, *in italiano*, *per te*,
*con* + person). Otherwise it is a guess, not a decision: add it to the explanation's traps or drop the item.

**Q7. Contrast items carry the logic.** CT pairs are minimal pairs: the same frame, one context word that changes
the answer (*Studio qui ___ settembre* / *Parto ___ settembre*). The context decides, not a label. From L02 on,
CT pairs mix the new preposition with every earlier one, not only with the previous lesson's.

**Q8. Noticing (induction) questions need inference** (GRM-03). Allowed: predict a new case before the rule;
find the example that breaks a candidate rule; choose the rule that explains all examples, including a
counter-example. Forbidden: point at a word that is visible in every example; "what do these examples have in
common" when the answer is printed on screen.

**Q9. Rule cards and explanations are written for an adult.** No "a preposition is a little word that…". State
the rule as a compact decision procedure (if → then, with the exceptions), name the Polish trap, and list the
boundaries. Size limits stay as in `FORMATS.md`.

**Q11. Item mix in single-preposition lessons (L01–L08).** Learner test of L01 (2026-11-20): a gap-fill in a lesson
named after one preposition is predictable even when some answers differ. In these lessons:
GF ≤ 10 items (checker minimum 6), SF ≥ 12, PS ≥ 8. The weight sits on **judging** (SF) and **building** (PS) a
sentence. Every remaining GF needs a context decision (Q1). From L10 on (several prepositions taught), the normal
FORMATS quotas apply.

**Q12. Every scored item carries a translation** in the field `tr`: natural Polish for the whole **correct**
Italian sentence (CT: both lines, separated by ` / `; SF: the corrected sentence; PS: the model answer). The engine
shows it after the check, together with the full Italian sentence. It is meaning support after the decision, never
a cue before it (it is not shown before the answer). ≤ 160 characters.

**Q10. Self-check before hand-over.** For every item, the author writes down mentally what a careless Pole would
answer. If that answer is the correct one, rewrite the item.

## Patterns: before → after (from the L01–L05 rewrite)

| problem | before | after |
|---|---|---|
| slot is predictable | GF `Ecco la macchina ___ Luca.` → di | GF `Ho comprato una tazza ___ caffè: è bellissima, la uso solo per il cappuccino.` → da (once *da* + purpose is taught) or, in L01, MC `Questa giacca è ___ cotone.` di / z-calque *con* / *da* |
| cue gives it away | PS `(bicicletta / di / Anna)` | PS `(bicicletta / Anna)` |
| label gives it away | CT `Lavoro qui ___ maggio (od maja). / Parto ___ maggio (w maju).` | CT `Lavoro qui ___ maggio, ormai sono esperta. / Parto ___ maggio, ho già il biglietto.` |
| filler distractor | MC `Faccio un regalo ___ Marta.` a / di | MC `Ho dato le chiavi ___ Marta prima di partire.` a / da / per (Polish *dałem Marcie* tempts Ø or *da*) |
| random SF error | `La casa a Elena è molto grande.` | `Ho comprato una borsa da pelle a Firenze.` (calque *z* → *da*) |
| free-point SF | `La macchina di Luca è nuova.` (ok) | `Abito in Polonia, ma sono di Cracovia.` (ok; *z* tempts *da*) |
| lookup induction | "Which word repeats?" | "Predict: *zdjęcie Anny*, *szklanka wody*, *klucz do domu*" |
| hint names the case | "Kto jest właścicielem?", "Miasto czy kraj?" | "Spójrz na słowo po luce: *Spagna*." |

## For reviewers

The Italian reviewer and the Polish editor reject an item that fails the one test, Q2 or Q3, in the same way
they reject an Italian error, and they log it as `DIFF`. A batch with more than 10 % `DIFF` findings goes back to
its author.
