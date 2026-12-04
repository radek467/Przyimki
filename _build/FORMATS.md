# FORMATS: bank formats for the prepositions course (authors MUST follow exactly)

Step S1, 2026-11-19. Fork of `Włoski/B1/_build/FORMATS.md`, changed for this course (BUILD_PLAN §6.1, §9).
Learner: native **Polish** speaker, solid A2 Italian overall, **zero** knowledge of prepositions at the start of the
course. Everything the learner reads in Polish follows `STYLE_PL.md`. All Italian must be correct standard Italian
(prepositions, articles, agreement, accents: è, perché, più, può, già, città…) and must agree with
`inventory/GROUND_TRUTH.tsv`.

Every file is UTF-8. **JSONL** = one complete JSON object per line, no trailing commas, no comments.
After writing, run from `_build/`:

```
python -X utf8 check_bank.py <files…>
python -X utf8 check_style.py <files…>
python -X utf8 check_lexicon.py <files…>
```

and fix until all three report **0 errors**. Never edit the checkers.

## 0. Rules that apply everywhere

- **Science first.** Formats come from `Science/20-exercise-templates.md`; the rule IDs are in brackets. Never invent
  another format. Forbidden: translation as the main task (F-07, F-29; the only exception is `TR`, §2), missing-letter
  or anagram items (F-27), matching grids or "reassemble the phrase" (F-18), "use it in a sentence" on first exposure
  (F-11), a wrong form as the last thing on screen (ANTI-12).
- **Ground truth.** Every preposition you put in an answer must follow a `confirmed` or `variant` row in
  `GROUND_TRUTH.tsv`. If a row lists `accepted_variants`, every item whose slot allows them must list them in
  `variants`. If you need a rule that has no row, stop and report it; do not invent it.
- **Answer uniqueness.** For every `GF`, `CT`, `MC`, `PC`, `PF`, `PS`, `TF`, `SF` item, list every answer a native
  speaker would accept. If two prepositions are both correct in your sentence, either change the sentence so that
  only one fits, or put both in `answer` + `variants`. The learner must never be marked wrong for a correct answer.
- **Variety.** Wide range of situations: home, work, shopping, travel, health, office, family, weather, news, school,
  culture, nature, food, technology. **No** running, marathons, cars-as-hobby or other personal hobbies of the
  learner. Vary names (Italian and international, women and men). Do not reuse one sentence frame for more than
  2 items in a file.
- **Vocabulary.** Words from `Włoski/italian_B1_wordlist_Profilo.md` plus obvious cognates. At most one other word per
  sentence, and then it gets a Polish gloss in `gloss` (VOC-04). Sentences short and natural: mostly 4–12 words.
- **Typography in Italian strings:** real apostrophes are `'` (straight); accents always written (è, perché, più).
  The gap is exactly three underscores `___`.
- **No enhancement of whole sentences.** `<b>…</b>` is allowed only in rule cards, intro cards and `expl`, on at most
  one form per sentence (GRM-14, ANTI-24).

## 1. Common item fields (every item file)

| field | type | content |
|---|---|---|
| `id` | str | `<FILE>-001`, `<FILE>-002`… unique, 3 digits (`L03-014`, `D-loc.sopra-002`, `CP-M3-007`) |
| `type` | str | one of the codes in §2 |
| `target` | str | the `case_id` (rule items) or pair `id` (lexical items) this item trains; must exist in `parts.json` / `lexical_pairs.tsv` (CORE-03: links all items of one target) |
| `prompt` | str | what is shown; `\n` for a new line |
| `answer` | str | canonical correct answer (see type) |
| `variants` | list[str] | other fully correct answers; `[]` if none |
| `options` | list[str] or null | `SI`, `MC`, `PI`: 2–4 options, answer among them, no duplicates; else `null` |
| `ok` | bool or null | `SF` only; else `null` |
| `expl` | str | Polish, the reason, ≤ 2 sentences, ≤ 200 characters, no praise (CORE-10, GRM-11, P-FB-03). The correct form appears in it |
| `hint` | str | Polish clue that does **not** contain the answer; `""` for `IC` and items on brand-new targets is allowed (P-FB-04) |
| `mode` | str | `comp` (`SI`, `MC`, `PI`), `prod` (all scored others), `none` (`IC`) (GRM-04 tagging MUST) |
| `confusion_set` | list[str] | the competitor sets (`csets`) this item discriminates; from the case/pair row; `[]` allowed only for `IC` |
| `l1_contrast` | str | Polish one-liner where Polish predicts the error (GRM-13, PHR-08), else `""` |
| `theme` | str | one of: `dom`, `praca`, `zakupy`, `podróże`, `zdrowie`, `biuro`, `rodzina`, `pogoda`, `wiadomości`, `szkoła`, `kultura`, `przyroda`, `jedzenie`, `technologia`, `miasto`, `czas wolny` |
| `gloss` | object | `{"<Italian word>": "<Polish gloss>"}` for the ≤ 1 word outside the Profilo list; `{}` if none |
| `tr` | str | Polish translation of the whole correct Italian sentence, shown after the check (DIFFICULTY.md Q12); required for every scored item in new or rewritten files |
| `unlock` | str | `""` (normal), `"ic"` (only after the target's intro card was seen, PHR-04), `"learned"` (only after ≥ 1 delayed correct production recall of the target, P-SCH-22; for `FX`, `TR`) |

**"No preposition" answers.** When the correct slot is empty (e.g. *aspettare l'autobus*, *voglio partire*), the
`answer` is `Ø`. The engine also accepts typed `-`, `0`, `nic`, `brak`. Use this only where Polish has a preposition
and Italian has none (L30, L43, Polish-trap items).

**Grading.** Answers are compared after normalising case, outer spaces, final punctuation and apostrophe type;
missing accents are accepted but logged as an accent error (engineering choice, CORE-02 delivery note; profile:
accents marked separately).

## 2. Item types

### Rule items (`banks/grammar/<LESSON>.jsonl`; kind `rule` or `mixed`)

- **SI — structured input** (EX-GRM-03, GRM-05). An Italian sentence where **only the preposition** tells the
  meaning, then a Polish question; options in Polish. Remove every other clue.
  `{"type":"SI","prompt":"Studio italiano da due anni.\nCzy nadal się uczę?","options":["tak, uczę się dalej","nie, skończyłem dwa lata temu"],"answer":"tak, uczę się dalej",…}`
  Options must not mark the speaker's gender; rewrite as above only if unavoidable (STYLE_PL §2).
- **GF — gap-fill** (EX-GRM-04). Exactly one `___`; `answer` = only the gap text (`a`, `al`, `dalla`, `Ø`). A cue in
  parentheses after the gap only when needed for uniqueness and it must not give the answer (e.g. `(kierunek)`).
  `{"type":"GF","prompt":"Domani vado ___ Napoli.","answer":"a",…}`
- **TF — transformation** (EX-GRM-04). Polish instruction + `: ` + Italian sentence; `answer` = the whole new sentence.
  Used for articulated forms and article/no-article changes.
  `{"type":"TF","prompt":"Zamień rodzajnik na liczbę mnogą: Metto il libro sul tavolo.","answer":"Metto i libri sui tavoli.",…}`
- **MC — competitor choice** (EX-GRM-05, GRM-08). Exactly one `___`; 2–4 options, all **competitors from the
  case's confusion set** (other prepositions or forms that compete for the slot). Context decides. Rule items only.
- **CT — contrast pair** (EX-GRM-05 contrast variant). Two lines with the same frame and different contexts, one `___`
  each. `answer` = the two gap texts joined by ` | ` (`"da | per"`); `variants` = other full answer strings in the same
  format. Only on competitors the learner has already met (both targets taught earlier or in this lesson's blocked
  phase).
- **PS — sentence from a situation and cues** (EX-GRM-06, freer production, GRM-02). Polish situation line, `\n`,
  Italian cue words in parentheses separated by ` / `. `answer` = one short sentence; realistic `variants` (word order,
  articulated vs. bare where both are standard). **Not** a translation: the Polish line gives only the situation.
  `{"type":"PS","prompt":"Powiedz koledze, że od trzech lat mieszkasz w Krakowie.\n(abitare / Cracovia / tre anni)","answer":"Abito a Cracovia da tre anni.","variants":["Da tre anni abito a Cracovia."],…}`
- **SF — spot and fix** (EX-GRM-07, GRM-15). One Italian sentence. `ok=true` → `answer` = the same sentence;
  `ok=false` → exactly **one** preposition error (wrong, missing, extra, wrong merger) and `answer` = the corrected
  sentence. Per file `ok=true` share 45–55 % (P-GRM-04).

### Lexical items (`banks/lexical/<LESSON>.jsonl`; kind `lexical` or `mixed`; and `banks/drip/<pair id>.jsonl`)

Order the engine follows per target: `IC` → `PI` → `PC` → `GF` → `PF` → (`FX`, after learned). PHR-04: never ask for
part of a phrase before its intro card.

- **IC — intro card** (EX-PHR-01, PHR-03/04/08). Not scored, never a review. Extra fields: `it` (the intact
  construction, e.g. `pensare a qualcuno / qualcosa`), `pl` (Polish meaning), `ex` = `{"it","pl"}` one natural
  example, `congruent` (`y|n|p` from the pair row), `contrast` (Polish note: "Po polsku *myślę o*, po włosku
  *penso a*."; required when `congruent` ≠ `y`), `forms` = list of the short forms of the phrase that `PI` items may
  offer as options (`["pensare a", "penso a", "pensi a", "pensa a"]`). `prompt` = `it`, `answer` = `it`,
  `mode` = `none`.
- **PI — intact-phrase choice** (EX-PHR-02, PHR-05). Italian sentence with one `___` + Polish meaning of the gap in
  parentheses; options = **whole correct phrases** taken from the `forms` of intro cards of this lesson or earlier
  lessons (the checker enforces it); never a
  wrong preposition, never a calque (PHR-05 MUST NOT, F-18). Example options: `["penso a", "parlo di", "credo in"]`
  where each is a real phrase.
- **PC — L1-cued whole-phrase recall** (EX-PHR-03). `prompt` = Polish meaning of the whole phrase with a short slot
  filler, e.g. `myśleć o (wakacjach)`; `answer` = the Italian phrase with that filler (`pensare alle vacanze`);
  `variants` list inflected forms the prompt allows. Never a first-letter cue.
- **GF** (as above), `unlock: "ic"`. Two per target, in different sentences and themes.
- **PF — free recall from a situation** (EX-PHR-04). Polish situation, no partial cue; `answer` = a short Italian
  sentence that uses the phrase; generous `variants`.
- **FX — fix the calque** (EX-PHR-06, PHR-08). `prompt` = line 1 the correct phrase (`Pamiętaj: aspettare qualcuno.`),
  line 2 a sentence with the Polish-literal error; `answer` = corrected sentence; `unlock: "learned"`. Only for
  `congruent` = `n` or `p`.
- **CT** (as above) for pairs that compete (L36 *pensare a / di*, L46 *a / di / Ø + infinitive*), only between targets
  whose intro cards came in earlier lessons.

**MC with wrong prepositions is forbidden in lexical files** (T1, PHR-05). It is allowed only in `banks/tests/`.

### Restricted types

- **TR — Polish → Italian sentence** (no template; GRM-15 C, F-29). `prompt` starts with `Wariant bez wagi w nauce:`.
  Only for pairs with `congruent` = `n` that are already learned (`unlock: "learned"`), only in L55–L59, at most 5 %
  of a file's production items. Never counts toward "learned".

## 3. Quotas per file (the checker enforces them)

**Rule lesson** (`kind` `rule`, lessons that have cases): at least 4 items per case, ≥ 2 of them `prod`; and in total

| type | minimum |
|---|---|
| GF | 14 |
| MC | 8 |
| SF | 8 (45–55 % ok=true) |
| PS | 6 |
| CT | 4 (from the second lesson on) |
| SI | 4 if the lesson has flag `si` (and at least 1 on each case flagged `si`) |
| TF | 4 in L10–L13 |
| total | ≥ 48, and ≥ 4 × number of cases |

**Lexical lesson** (and the lexical part of `mixed`): per target ≥ 1 `IC`, ≥ 1 `PI`, ≥ 1 `PC`, ≥ 2 `GF`, ≥ 1 `PF`;
≥ 1 `FX` per target with `congruent` `n` or `p`; `CT` ≥ 4 in L36 and L46.

**Micro-card** (`banks/drip/<pair id>.jsonl`): 1 `IC` + ≥ 4 scored items (≥ 1 `PI`, ≥ 1 `PC`, ≥ 1 `GF`, ≥ 1 `PF`).

**Production share:** in every file, `prod` items ≥ `comp` items (GRM-04, P-GRM-05).

**Checkpoint** (`banks/tests/CP-M<n>.jsonl`): 24 items, ≥ 60 % `prod`, ≥ 6 items from earlier modules; MC with wrong
prepositions allowed (assessment after learning, PHR-05). **Final test** (`FINAL-1.jsonl`, `FINAL-2.jsonl`): 35 items
each, ≥ 60 % `prod`, every module covered.

## 4. Rule card: `banks/rules/<LESSON>.json`

```
{ "part": "L03",
  "title": "<Polish title from parts.json>",
  "rule": ["<sentence 1>", "<sentence 2>", "<optional sentence 3>"],     // 1–3 sentences (P-GRM-01)
  "examples": [ {"it": "...", "pl": "..."}, ... ],                         // 2–4
  "contrast": "<Polish–Italian contrast where Polish predicts the error, else "">",
  "induction": null }
```

Lessons with flag `ind` **must** carry (EX-GRM-02, GRM-03):

```
"induction": { "examples": [ {"it": "...", "pl": "..."}, ... ],            // 3–6 contrasting examples
               "questions": [ {"q": "<Polish>", "options": ["..",".."], "answer": ".."} ],   // 1–3
               "rule_options": ["<rule A>", "<rule B>", "<rule C>"],
               "answer": "<identical to one rule_option>" }
```

The rule card is always shown after the induction: it is the confirmed rule (GRM-03 MUST).

## 5. Explanation text "Dlaczego?": `banks/explain/<LESSON>.json`

User wish D10 (T5: longer than ANTI-16 suggests; no benefit claimed). Always followed by practice in the same lesson.

```
{ "part": "L03",
  "sections": [ {"h": "O co chodzi", "p": ["...", "..."]},
                {"h": "Jak to jest po polsku", "p": ["..."]},
                {"h": "Zasada", "p": ["..."]},
                {"h": "Pułapki", "p": ["...", "...", "..."]},
                {"h": "Przykłady", "p": ["<it> – <pl>", ...]} ] }
```

- The five headings exactly in this order. *Pułapki*: 3–5 concrete traps. *Przykłady*: 4–8 lines `Italian – Polish`.
- Length 180–350 words (Polish + Italian together); up to 450 in L21, L26, L27, L36, L48–L51.
- The learner must be able to answer "dlaczego tu *a*, a nie *in*?" from the text. Full sentences, `ty`, no jargon
  without an explanation, no telegram style (STYLE_PL).
- No bold in this text (first read for meaning, GRM-14); Italian in `*…*`.

## 6. Writing task: `banks/writing/<ID>.json` (ID = `W01`…`W11`)

```
{ "id": "W03", "lesson": "L19",
  "prompt": "<Polish situation, 2–3 sentences>",
  "words": [60, 120],
  "target_categories": [1, 2, 4],
  "model_text": "<Italian model, 60–120 words, hidden until the learner submits>",
  "checklist": ["<Polish check line>", ...],                       // 4–6 lines, one per category used
  "reviewer_text": "<Italian, 60–120 words, 3–6 planted errors>",
  "key": [ {"span": "<exact wrong substring>", "category": 1, "fix": "<correct text>", "why": "<Polish ≤ 1 sentence>"} ],
  "recheck_of": null,                                               // or "W03" for the delayed new-text task
  "min_days_after": 7 }
```

Error categories: 1 wrong preposition · 2 missing preposition · 3 extra preposition (Polish-caused) · 4 wrong merger
(articulated form) · 5 article added/omitted after a preposition · 6 preposition + infinitive (*a* / *di* / Ø) ·
7 accent and spelling (marked separately, profile). Flow: reviewer text (EX-WRT-05, WRT-14) → own text → model and
checklist → self-mark → typed rewrite of marked sentences → "Skopiuj dla Claude'a" (CORRECTION_PROTOCOL.md). Mastery
only from the delayed new text (`recheck_of`, ≥ 7 days, WRT-05, P-SCH-26).

## 7. Item ids and files per lesson

| lesson kind | files |
|---|---|
| `rule` | `rules/L..json`, `explain/L..json`, `grammar/L..jsonl` |
| `lexical` | `rules/L..json` (short card on the lesson's pattern), `explain/L..json`, `lexical/L..jsonl` |
| `mixed` | all of the above, items split by target kind |
| review / CP (no cases) | `explain/L..json` only if new text is needed; content comes from earlier banks and `tests/` |
| drip card | `drip/<pair id>.jsonl` |
