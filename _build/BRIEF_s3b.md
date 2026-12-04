# BRIEF_s3b: difficulty + translation pass for one existing lesson (L10–L29 and drip cards)

The lesson already exists and passed an Italian review and a Polish edit. It mixes several prepositions, so its
slots are not predictable in general. Your job is to bring it to the standard in `DIFFICULTY.md` and to add
translations. **Change only what fails the standard.** Good items stay as they are.

## Read
1. `DIFFICULTY.md`, all of it (Q1–Q12). The learner is a numerate adult at solid A2. He found earlier items
   patronising, wants judging (SF) and building (PS) more than gap-filling, and wants the translation after each check.
2. `FORMATS.md` §0–§2 (skim) and `STYLE_PL.md` (skim).
3. Your files: `banks/grammar/<L>.jsonl` or `banks/lexical/<L>.jsonl`, `banks/rules/<L>.json`,
   `banks/explain/<L>.json`, plus `banks/drip/<pair>.jsonl` if your task names one.
4. GT rows you need: grep `inventory/GROUND_TRUTH.tsv` (do not read the whole file).

## Do
1. **`tr` on every scored item** (Q12): natural Polish for the whole correct Italian sentence (CT: both lines
   joined by ` / `; SF: the corrected or correct sentence; PS/PF: the model answer; PC: the Italian phrase; PI/GF: the
   filled sentence). ≤ 160 characters. Do not gender-mark the learner (address in the 2nd person); narrators may have
   a gender when the Italian forces it. `IC` items get no `tr`.
2. **Fix what fails the standard:**
   - `check_difficulty.py` errors (D-CUE: a preposition in PS cues; D-LABEL: a label or translation after a gap)
     and D-HINT warnings;
   - hints that name the category that maps one-to-one to the answer (Q2), even if the checker misses them;
   - MC distractors nobody would choose (Q3): replace with a real competitor;
   - SF `ok=true` sentences that are obviously correct (Q4): make them contain a tempting-but-right choice;
     SF errors that are random rather than real Polish-speaker errors;
   - either/or hints whose halves map onto the options ("miasto czy kraj?", "liczba pojedyncza czy mnoga?") — the
     most frequent finding of the reviewers; replace with a pointer to a word in the sentence (DIFFICULTY Q2);
     the same for yes/no hints whose answer is the solution ("Czy X ma tu określenie?", "Jaki rodzajnik ma X?" when
     the article is the answer, "X to region") and for one hint formula repeated across many items;
   - over-used place names or frames across the lesson (the same city in 4 items): vary them;
   - when you add examples to the rule card or explanation, use sentences and noun phrases that no item uses;
   - items whose correct sentence is copied from the rule card or explanation (checker D-COPY; reviewers found
     many more near-copies): change the item, or change the example on the card/explanation;
   - TF instructions or hints that print the answer form ("Zamień na *sul*", "Zlej *su* z rodzajnikiem"): the
     learner must make the form decision;
   - induction questions answerable by looking (Q8);
   - rule cards / explanations that talk down (Q9);
   - any answer that needs a form not yet taught (Q6b/CORE-16): the lesson's own card and explanation, earlier
     lessons, or certain A2 knowledge only.
   Keep ids, targets and quotas (`check_bank.py`). Do not add new items unless a quota needs it.
3. Answer uniqueness and correct Italian in everything you touch; generous variants for PS/PF.

## Work rhythm (MUST)
A watchdog kills agents that make no progress for 10 minutes. Put your scripts in your own scratchpad subfolder
(`scratchpad/s3b_<L>/`, other agents work in parallel). Write the log `reviews/<L>-s3b.md` at the start. Apply
changes with a short Python script that loads the file, edits it and writes it back, after every ~15 items.

## Check until 0 errors
```
python -X utf8 check_bank.py <your files>
python -X utf8 check_style.py <your files>
python -X utf8 check_lexicon.py <your jsonl files>
python -X utf8 check_difficulty.py <your grammar/lexical jsonl>
```

## Log and hand-over
`reviews/<L>-s3b.md`: items with `tr` added; a table `id | what failed (Q-number) | before | after` for every
changed item; doubts. Final reply: number of items changed (and %), by Q-number; doubts. Nothing else.
