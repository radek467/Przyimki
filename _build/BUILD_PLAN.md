# BUILD_PLAN: Italian prepositions course (`kurs-przyimki.html` + `przyimki-skrypt.html`)

Master plan of the build. It exists so that **any agent can pick the work up cold** and so that it survives context resets.
Created 2026-11-19 from the intake interview (grilling session, 3 rounds). Status of every stage: §12.

## 0. Resume protocol (read this first in every new conversation)

The user starts with e.g. *"Kontynuuj budowę kursu przyimków"* / *"Continue the prepositions course"*. Then:

1. Read this file top to bottom (§12 stage table, §14 open items, §15 log).
2. Follow `Języki/CLAUDE.md` (auto-loaded). Read `Włoski/italian-learner-profile.md`, section **"Kurs: Przyimki"** (§2 mirrors it).
3. Find the **first stage in §12 whose status is not `DONE`**. If it is a gate stage `WAITING FOR APPROVAL`, ask the user for approval or changes first.
4. Load `Science/`: **`00-README.md` in full, always**, plus exactly the files the stage lists in §12. Never `90-references.md` unless the user asks about a source. Never `_research_notes/` (only when changing `Science/`).
5. Before redoing work, run the stage's acceptance check: files may exist from an interrupted run.
6. Do the stage. **Cite rule IDs for every design decision**; label engineering choices `(eng)` and inferences `(inference)`; never cite studies from memory.
7. **End-of-stage routine (mandatory):** run the acceptance check and report real numbers → set status in §12 → add one dated line to §15 → add departures from `Science/` to §4 and open questions to §14 → update `_build/INDEX.md`.
8. Then **stop** and tell the user what was done, what to check, and that the next stage starts in a new conversation (unless the user said to continue). A stage that is too big for one context is split into `n a`, `n b` in §12 and logged.

**Hard rules for every stage**
- Never edit `Science/`, `Włoski/B1/`, `Włoski/Skrypt/`, `Włoski/Ćwiczenia/`, `Angielski/`. Read them freely; **copy** code into `_build/`, never import from them.
- Build sources, scripts, validators and research files live in `Włoski/Przyimki/_build/`. Deliverables live in `Włoski/Przyimki/`. Nothing goes in `Science/`.
- Python: run with `PYTHONIOENCODING=utf-8` and `python -I` when reading untrusted/downloaded files. Node (for simulation and Chrome verification) as in `Włoski/B1/_build/`. Check versions first (`python --version`, `node --version`).
- All learner-facing text is **Polish**, written to `STYLE_PL.md` (Stage 2). All Italian must be correct standard Italian (agreement, articles, accents: è, perché, più, può, già, città…).
- Learner-facing content uses a **wide variety of vocabulary and situations**: home, work, shopping, travel, health, office, family, weather, news, school, culture, nature, food, technology. Do **not** tailor to running, cars or any personal hobby (profile). Vary personal names (Italian and international, female and male).
- Do not audit or change the old trainers. Where this course touches the same ground as `Włoski/Skrypt/04-przyimki.html` or the B1 trainer, report conflicts as information only.

## 1. Fixed facts

| Item | Value |
|---|---|
| Deliverable 1 | `Włoski/Przyimki/kurs-przyimki.html`: one offline trainer, all data inline |
| Deliverable 2 | `Włoski/Przyimki/przyimki-skrypt.html`: generated reference page (lookup only, no practice, never counts as review: CORE-01, ANTI-02) |
| Deliverable 3 | `Włoski/Przyimki/SPIS-LEKCJI.md`: lesson list for the user (Stage 1, gate) |
| Build dir | `Włoski/Przyimki/_build/` |
| Storage key | `it_przyimki_v1` (never the B1 or English keys) |
| Engine origin | copy of `Włoski/B1/_build/engine_core.js`, `engine_ui.js`, `engine_head.html`, `build.py`, `check_bank.py`, `simulate.js`, `verify.js`, `cdp.js`; borrow retake / read-only review / "Uznaj moją odpowiedź" from `Angielski/A1-A2/_build/engine_*` if present (Stage 3 decides; copy, don't import) |
| Learner | Polish adult, solid A2 Italian overall, **zero knowledge declared for prepositions** (user chose "from zero"), lives in Kraków, also knows English |
| Level target | prepositions from first principles to **B1** (CELI 2 / CILS B1 scope) |
| Explanation language | Polish |
| Delivery | offline single-file HTML, desktop first, must work on a phone; no audio, no microphone; Polish keyboard, Italian accents optional in typed answers |
| Lesson length | about 30 min; the learner may do **1 or 2 lessons a day**; no deadline |
| Course length | set by content: **56 lessons** in §8 (`(eng)`, ±3 after Stage 1 validation), about 28 h; ≈ 10 weeks at 1 lesson/day, ≈ 5 weeks at 2/day |
| Existing material (read-only context) | `Włoski/Skrypt/04-przyimki.html`; `Włoski/Ćwiczenia/_plan-budowy.md` rows 22–35; `Włoski/B1/_build/curriculum.py`; `Włoski/italian_B1_wordlist_Profilo.md`; `Włoski/italian_B1_CILS_CELI_topics.md` |

## 2. Decisions from the intake interview (2026-11-19)

Mirrored in the profile section "Kurs: Przyimki". These steer the build.

| ID | Decision | Source answer |
|---|---|---|
| D1 | Standalone course in its own folder; the B1 trainer and its scheduler stay untouched | Q1 |
| D2 | Budget **30 min/day for this course only** (profile's 75–90 min/day line unchanged); lessons sized for ~30 min; 2 lessons/day allowed; the second lesson of a day teaches a **different** topic | Q2, Q7 |
| D3 | Polish explanations, clear, full human sentences | Q3, Q11 |
| D4 | Start **from zero** in this topic: no pretest, no skipping | Q4 |
| D5 | Cover the topic **completely, zero → B1**; as many lessons as needed | Q5 |
| D6 | Scope = all 10 areas: simple, articulated, place/direction, time, verb+prep, adjective/noun+prep, other uses (means, cause, manner, purpose, material, quantity), prepositional phrases, prep + infinitive, contrasts with Polish; **many different cases per topic** | Q6 |
| D7 | Review intervals counted in **calendar days** (learner expects to be consistent); no special catch-up logic beyond "most overdue first" | Q8 (b) |
| D8 | All marking formats auto-gradable offline **plus** short free-writing / self-check tasks that the learner pastes into chat for Claude to correct | Q9 |
| D9 | Item retirement only after delayed recall; **checkpoint test at the end of every module** (reports, never gates) **and a final test** of ~60–80 items | Q10 (b)+(c) |
| D10 | Each lesson has a "why" explanation text, plus a short rule card; plus one generated reference page | Q11 |
| D11 | Single-file offline HTML in `Włoski/Przyimki/`, sources in `_build/`; export/import of progress | Q12 |
| D12 | Learner defers to `Science/` for all learning-science choices; ask the user only product questions, in plain words | memory: defers-to-science |

### 2.1 Review session (2026-11-19, second grilling, Opus) — supersedes conflicting lines above

| ID | Decision | Source |
|---|---|---|
| D13 | Plan kept; earlier Stage 1 output (light agent, stopped) is **audited and repaired**, not trusted: see §16 findings. Only one agent family writes `Przyimki/` at a time | R-Q1, R-Q2 |
| D14 | Scope extended with 4 topics (§8.4): questions with prepositions; fixed prepositional phrases (*di solito, per fortuna…*); *ci/ne* (preposition side only); relative pronouns with prepositions (*a/di/in/con/per cui*). Course ≈ 60 lessons | R-Q3 |
| D15 | `TR` translation variant kept as in T6 (≤ 5%, no mastery weight, labelled unsupported). O1 closed | R-Q4 |
| D16 | After the last lesson the trainer keeps a **"Powtórki" maintenance mode**: due items on long gaps (ladder continues 120, 240 d `(eng)`), a few minutes a day (P-SCH-23, inference) | R-Q5 |
| D17 | Build runs in **5 steps** (§12), one conversation each, **no user gates**: the user starts each step and sees the course at the end. Gates in the old stage table are removed; automatic checks (simulation, 30-min model, browser) stay | R-Q6, R-Q8 |
| D18 | Every bank file gets a separate Italian reviewer and Polish editor agent (≤ 3 agents at once; never review own files) | R-Q7 |

## 3. Science rules that drive the design

Load list per stage in §12. Grades from the files. `MUST` only for A/B.

| Design decision | Rules (grade) |
|---|---|
| Every review is a typed/recalled retrieval followed by the answer; no browse mode counts as review | CORE-01 (A), ANTI-02 (A), F-01 |
| Recall over recognition; every MC gets feedback; production items for every form the learner must produce; label scores "controlled accuracy" | CORE-02 (B), GRM-02 (A), GRM-04 (A), ANTI-09 (A) |
| New item: present intact first, then retrieve; no sentence writing on first exposures | CORE-12 (B), VOC-06/PHR-04 (B), ANTI-12 (B), ANTI-14 (B) |
| Session 1 per new target: 3 correct spaced recalls (≤ ~5 retrievals), lags ~5 → 10–15 → ~30 trials, never back-to-back; under time pressure 1–3 retrievals each | CORE-03/04/06 (B/A/B), P-SCH-01/02/03/06/10 |
| First relearning next day (sleep); relearn to 1 correct per due item; ≥ 3 relearning sessions before "stable" | CORE-18 (B), CORE-03 (B), P-SCH-04/05/13 |
| Grammar structures: gaps ~3 days early, never ≥ 7 d early, then ~1 week, then ladder | CORE-07 (C for grammar), GRM-07 (C), P-SCH-18 |
| Equal or expanding is free; total spacing is the lever | CORE-05 (A), P-SCH-14/15 |
| Blocked introduction per form, then mixed competitor sets across sessions; never revert to blocking because accuracy drops; no "one structure only" mode | CORE-14 (A), GRM-08 (A), CORE-17 (B), ANTI-25 (B) |
| Rule card: 1–3 sentences + 2–4 examples; guided induction where 3–6 contrasting examples reveal the rule, always ending in the explicit rule | GRM-01 (A), GRM-03 (C), P-GRM-01/02/03 |
| Structured-input items for forms learners misparse (da: origin vs duration vs agent; fra/tra future; a/da + person) | GRM-05 (A) |
| Polish contrast notes where Polish predicts errors | GRM-13 (C) |
| Verb/adjective/noun + preposition are **lexical government = phrases**: intact-phrase intro card, congruent/non-congruent tag, intact-phrase choice, L1-cued whole-phrase recall, free recall later, "fix the calque" only after learned; node sets of 2–6; weekly node revisit; ≥ 3 retrievals across sessions | PHR-03 (A), PHR-04 (B), PHR-05 (B), PHR-06 (B), PHR-07 (B), PHR-08 (A difficulty / C task) |
| Tight semantic sets (spatial prepositions, time prepositions) and near-synonyms: ≤ 1 new member per batch (= per lesson); contrast items only after each is individually recallable | CORE-15 (A for category sets; C for near-synonyms/look-alikes), VOC-09 (A/C), P-SES-03 |
| Feedback: correct answer immediately after every error + one task-level line (≤ 2 sentences); tick after a correct answer; no praise; no points for accuracy; optional 1 hint + 1 retry for taught structures only, answer after a failed retry | CORE-09/10/11 (B), GRM-10/11, P-FB-01..05, ANTI-18 (B) |
| Never retire on self-rating or same-session accuracy; no "I know this, hide it" button | CORE-17 (B), ANTI-03 (B), F-02 |
| Timed items only for structures already accurate untimed; never described as implicit knowledge | GRM-16 (B), EX-GRM-08 |
| Writing: direct correction + one-line rule + rewrite; mastery only from a **new text ≥ 1 week later**; reviewer/error-hunt before own text; offline = model + checklist self-check | WRT-01 (A), WRT-02 (B), WRT-05 (B), WRT-14 (A), GRM-12 (A), EX-WRT-01/02/05 |
| No typographic enhancement on a first read; a few targets may be bolded in rule cards, examples and feedback | GRM-14 (A), ANTI-24 (A) |
| Time-limited sessions: more items with fewer retrievals each; move extra retrievals to later days | CORE-06 (B), P-SCH-03 |
| Streaks/XP are not progress evidence; 30 min/day alone does not suffice | ANTI-19 (C), CORE-19 (B) |
| Gamification only on completed reviews, never on accuracy | CORE-19, P-FB-14 (inference) |

## 4. Departures, trade-offs and conflicts (to report honestly at the end)

Per `CLAUDE.md` §Precedence: a conflict with a MUST must be shown to the user; with a SHOULD/inference the user may be followed with a one-line note.

| # | Situation | Rule | Resolution in this plan | Needs user? |
|---|---|---|---|---|
| T1 | Verb/adj/noun + preposition: the natural drill is "choose a / di / su". PHR-05 forbids plausible wrong collocates as distractors **in learning items** | PHR-05 (B, MUST NOT) vs GRM-08 (A, MUST interleave competitors) | Learning mode for lexical government = **typed gap-fill** (no wrong candidates shown) or **L1-meaning-cued intact-phrase choice** (all options correct phrases). Competitor contrast for pensare a/di, credere a/in/di is done as **contrast items** (one frame, two contexts, typed answers `a` / `di`). Wrong-preposition MC appears **only** in checkpoint and final test (assessment after learning, which PHR-05 allows). Rule-governed uses (place, time, articulated forms) may use competitor MC (GRM-08) | no |
| T2 | Spatial and temporal prepositions are tight semantic sets; near-synonym groups exist (a causa di / per via di / grazie a …) | CORE-15 (A, MUST NOT 2+ new per batch), PHR-06 (B, MUST NOT synonymous collocations in one set) | **Drip-feed** (§8.3): max 1 new member of each tight set / synonym group per lesson, introduced as a 2–3 min micro-card; antonym partners (sopra/sotto) in different lessons; contrast items only after both are recalled. Cost: slower learning of the sets, which the rule says is not a final-recall loss | no |
| T3 | Articulated prepositions are look-alike forms (del, dello, della, dell', dei, degli, delle …) | CORE-15 / VOC-09 SHOULD NOT (C) | Taught as a **rule** (preposition + article merger), **per preposition** (L10–L12), blocked, then mixed; the paradigm cannot be split further without losing the rule. One-line note | no |
| T4 | Two lessons a day vs early-gap rule | GRM-07 (C), CORE-18 (B) | Second lesson of a day = different topic; its review queue contains only items due from **earlier days**; nothing introduced today is reviewed today (except in-lesson criterion trials). Effect: may need a few more lessons for equal retention | no (accepted D2/Q7) |
| T5 | Deep "why" explanations (user wish) vs "keep explanations short" | ANTI-16 (A) says SHOULD keep explanations short, **(inference)**: no study shows longer helps | User wish wins (SHOULD/inference). Mitigation: rule card stays 1–3 sentences (GRM-01); the "why" text is ≤ ~350 words, always followed by practice in the same lesson; feedback text stays ≤ 2 sentences (GRM-11). No evidence-based benefit claimed for the long text | no (one-line note) |
| T6 | Sentence-level Polish → Italian translation | GRM-15 (C): no controlled grammar evidence; F-29: MAY appear, labelled unsupported | Not a core format. Allowed only as type `TR`, ≤ 5% of production items, only for **non-congruent lexical pairs already learned** (PHR-08: contrastive translation has one supporting study, C) and in M10; no mastery weight. Polish→Italian direction is otherwise covered by phrase L1-cued recall (EX-PHR-03, B) and `PS` situation prompts | confirm (§14 O1) |
| T7 | Free writing cannot be auto-marked offline | GRM-02 (A), WRT-01 (A) | Offline: model text + error-category checklist, self-mark, typed rewrite (EX-WRT-01 offline variant). The learner **also** pastes the text into chat; Claude corrects per `CORRECTION_PROTOCOL.md` (direct correction + one-line rule + rewrite; WRT-02). Mastery from a **new text ≥ 7 days later** only (WRT-05); the rewrite never sets "mastered" | no |
| T8 | Course length ~56 lessons at 30 min vs the learner's "short course" wish | n/a | Chosen because the user asked for full coverage zero → B1 with many cases. Lesson count is `(eng)`; Stage 1 may merge or split ±3. The user may stop after any module; each module is self-contained for review | no |
| T9 | Study time only 30 min/day for this course | ANTI-19 (C) | Remains valid; production, delayed recall and the writing tasks provide what streaks cannot. State in the final report | no |

## 5. Folder and file map

```
Włoski/Przyimki/
  kurs-przyimki.html            deliverable 1 (built; never edited by hand)
  przyimki-skrypt.html          deliverable 2 (generated)
  SPIS-LEKCJI.md                lesson list, Stage 1, gate
  _build/
    BUILD_PLAN.md               this file
    INDEX.md                    file map + statuses (keep current)
    FORMATS.md                  bank formats (Stage 2), fork of Włoski/B1/_build/FORMATS.md
    STYLE_PL.md                 Polish style rules (Stage 2); model: Angielski/A1-A2/_build/STYLE_PL.md (read for ideas only)
    CORRECTION_PROTOCOL.md      how Claude corrects pasted texts (Stage 2)
    BRIEF_bank.md, BRIEF_explain.md, BRIEF_review.md, BRIEF_pl_editor.md   agent briefs (Stage 2)
    inventory/                  cases.tsv, lexical_pairs.tsv, tight_sets.tsv, pl_contrast.tsv, GROUND_TRUTH.tsv
    parts.json                  lessons/parts with scope, flags, competitors, needs (Stage 1)
    curriculum.json, CURRICULUM.md   generated by plan_curriculum.py (Stage 3)
    banks/
      rules/<LESSON>.json       rule card + induction
      explain/<LESSON>.json     "Dlaczego?" text
      grammar/<LESSON>.jsonl    items for rule-governed cases
      lexical/<LESSON>.jsonl    phrase items (verb/adj/noun + prep) incl. intro cards
      drip/<SET>.jsonl          micro-cards for tight sets
      writing/<TASK>.json       writing, reviewer and delayed-check tasks
      tests/CP-M<n>.jsonl, FINAL-*.jsonl   checkpoint and final test items
    check_bank.py, check_inventory.py, check_style.py, check_lexicon.py, check_drip.py, check_curriculum.py
    engine_core.js, engine_ui.js, engine_head.html, build.py, simulate.js, verify.js, cdp.js, make_skrypt.py
    reviews/                    review logs per file (Italian review, Polish-editor review)
    research/                   web-source notes
    shots/                      browser screenshots
```

## 6. Lesson design (the 30-minute lesson)

A lesson = one **topic** (one row of §8) + review + optional micro-card. Timings are `(eng)`: no evidence-based values exist for session composition (P-SES-01 "no evidence-based value"); the engine runs a **time budget** (CORE-06) and trims review, never feedback.

| Step | Min (eng) | What | Templates | Rules |
|---|---|---|---|---|
| 1 Relearning queue | ~8 | every item/structure **due today from earlier days**, most overdue first, to 1 correct each; errors re-queued later in the lesson | EX-GRM-04/05/06/07, EX-PHR-02/03/04 | CORE-03, P-SCH-04, session composition step 1 |
| 2 New topic: guided induction (if flagged) → "Dlaczego?" text → rule card | ~6–7 | induction: 3–6 contrasting examples, 1–3 noticing questions, learner picks the rule, rule shown; then the explanation; then the rule card | EX-GRM-02, EX-GRM-01, EX-PHR-01 (lexical lessons: intro cards) | GRM-01/03 (A/C), PHR-04, GRM-13 |
| 3 Practice of the new topic | ~11 | **blocked** per form/case (typed gap-fill, then structured input where flagged) → short **mixed** set with competitors from earlier lessons → new targets to criterion (3 correct, lags ~5/10–15/30 trials, never back-to-back) interleaved with the due items | EX-GRM-03/04/05/06/07; lexical: EX-PHR-02 → 03 → 04 | CORE-04/06/14, GRM-04/08, PHR-04/05 |
| 4 Micro-card (when scheduled) | ~2–3 | one new member of a tight set or synonym group (§8.3) with ≥ 2 later retrievals inside the lesson | EX-PHR-01 + EX-PHR-02/03 | CORE-15, P-SES-03 |
| 5 End-of-set review of today's errors | ~2 | missed items again; MAY | same items | CORE-11, P-FB-05 |
| (swap) Writing slot | replaces steps 1 tail + 5 (~8 min) in lessons marked **W** in §8 | reviewer/error hunt → own text → compare with model → self-mark checklist → typed rewrite → "Skopiuj dla Claude'a" | EX-WRT-05, EX-WRT-01 (offline) | WRT-01/02/14, P-WRT-04/05 |
| (swap) Checkpoint | last lesson of each module: replaces steps 1 and 5 (~10 min) | ~24 mixed items covering the module **and earlier modules**; report per case group; never gates, never retires | all production types + MC (assessment) | CORE-17, GRM-02 (label "controlled accuracy") |

**Item-count guide (eng):** ≈ 70–80 trials per lesson at ~15–20 s per typed trial incl. feedback. If a learner's due queue exceeds its time share, the surplus carries over (most overdue first); if the carried backlog exceeds two lessons' share, the next lesson is **review-only** (no new topic) — a protective engineering rule, adjustable.

**Same-day second lesson:** the lesson sequence advances to the next topic. Its step 1 queue = items due today that were **not** touched today. Items introduced today get their first relearning tomorrow (CORE-18).

### 6.1 Item types (extends Science templates; field names follow `Włoski/B1/_build/FORMATS.md`)

| Code | Name | Template | Mode | Use |
|---|---|---|---|---|
| `SI` | Structured input: only the preposition tells the meaning; options in Polish | EX-GRM-03 | comp | flagged cases (§8 `si`) |
| `GF` | Typed gap-fill, one `___`, cue in parentheses where needed | EX-GRM-04 | prod | main production format |
| `TF` | Transformation (e.g. "Zamień na formę ze zlanym przyimkiem: …") | EX-GRM-04 | prod | articulated forms, article/no-article |
| `MC` | Competitor choice, 2–4 options, context decides | EX-GRM-05 | comp | **rule-governed cases only**; assessment items for lexical pairs (T1) |
| `CT` | Contrast pair: one frame, two contexts, typed answers | EX-GRM-05 (contrast variant) | prod | lexical competitors (pensare a/di) and rule competitors |
| `PS` | Sentence from cues / from a Polish situation line (not a translation) | EX-GRM-06 | prod | freer production; accepted-pattern list |
| `SF` | Spot and fix; 45–55% correct sentences | EX-GRM-07 | prod | after the rule is known |
| `PI` | Intact-phrase choice, options = correct phrases, cued by Polish meaning | EX-PHR-02 | comp | lexical pairs, first retrievals |
| `PC` | L1-cued whole-phrase recall (typed) | EX-PHR-03 | prod | lexical pairs, from the 2nd retrieval |
| `PF` | Free recall from a Polish situation line | EX-PHR-04 | prod | lexical pairs, later sessions |
| `FX` | Fix the calque (Polish-literal sentence → correct); correct phrase shown first and last | EX-PHR-06 | prod | **locked** until the pair is learned (≥ 1 delayed success) |
| `TR` | Polish → Italian sentence, labelled "wariant, bez wagi w nauce" | none (GRM-15 C) | prod | T6 only |
| `TM` | Timed variant of GF/MC/CT with a response-time target `(eng)` | EX-GRM-08 | prod/comp | unlocked per structure after stable untimed accuracy |
| `IC` | Intro card (not scored, never a review) | EX-PHR-01 / EX-GRM-01 | – | every new case and lexical pair |

Forbidden (F-01…F-29 in `20-exercise-templates.md`): browse/"read again" as review, back-to-back repeats, guess-first for lexical pairs, copy drills, missing-letter/anagram items, matching grids, plausible wrong collocates in learning items, right/wrong-only feedback, praise, streaks as progress, "submit all then see results". `check_bank.py` enforces what it can.

## 7. Scheduler and engine specification (Stage 3)

All numbers `(eng)` unless a rule ID is given. Everything adjustable in one `CFG` block.

**Units:** a *target* = one case (e.g. `a + città, moto a luogo`) or one lexical pair (e.g. `pensare a`). A *structure* = one lesson's rule/part (for early-gap spacing, GRM-07).

**Per-target state:** `id, stage(new|learning|review), intro_date, due_date (local calendar day), rung, lapses, session_correct, sessions_done, last_seen_date, learned(bool), maxOk, history[(date, type, correct)]`. Receptive (`SI/MC/PI`) and productive (`GF/TF/CT/PS/PC/PF/SF/FX`) results stored separately (ANTI-10).

**In-lesson (session 1):** introduce (IC) → first retrieval after other items (P-SCH-08) → lags ~5, ~10–15, ~30 intervening trials (P-SCH-06 inference), criterion **3 correct spaced recalls**, ceiling ~5 retrievals (P-SCH-01/02); under the time budget 1–3 retrievals per target but **≥ 1 correct per target** (CORE-03 MUST); never back-to-back after a correct recall (P-SCH-10). A failed item: answer + one line immediately, re-queue at a short lag (CORE-09). Optional hint + 1 retry only for taught structures; new targets get the answer at once (P-FB-04).

**Day ladder per target:** offsets from `intro_date` in calendar days **1, 4, 7, 14, 30, 60** → gaps 1, 3, 3, 7, 16, 30. First relearning next day after sleep (CORE-18, P-SCH-13); early gaps ≤ 3 d then 7 d (GRM-07/P-SCH-18); the ladder shape is `(eng)` (CORE-05: free). Success at a rung = ≥ 1 **production** item correct that day; recognition success never advances a rung (P-SCH-22, ANTI-10). Lapse: rung − 1, due tomorrow, `lapses++` (P-SCH-20); after repeated lapses (threshold `(eng)` = 3) show a supplied contrast note, not a mnemonic default (P-SCH-21, ANTI-06).
**Non-congruent lexical pairs** (Polish government differs) get one extra relearning step at +2 d `(eng)` (PHR-08: more retrievals).
**Node revisit:** each verb/adjective node set returns at least once a week while active (PHR-07).
**Learned:** ≥ 1 correct production recall at a delayed (≥ 1 day) rung (P-SCH-22). **Stable:** ≥ 3 relearning sessions (P-SCH-05). No retirement within the course; the final test is the delayed check; maintenance beyond the course is out of scope (P-SCH-23).
**Overdue handling (D7):** order by overdue ratio, most overdue first; carry-over rule in §6. No other catch-up logic.
**Interleaving:** review sets draw across each case's `confusion_set` (GRM-08); no "one structure only" mode; no hide-known button; no self-rating influences the queue (CORE-17). Competitors of newly taught structures stay in the mix (GRM-08, Tode 2007 note).
**"Uznaj moją odpowiedź"** (accept my answer): stores the variant, corrects the score and the error register, never retires (CORE-17).
**Retake / read-only review of a finished lesson:** allowed; same-day retake does not move the schedule (CORE-04, CORE-17).
**Timed items (`TM`):** unlock per structure when rung ≥ 3 and the last 2 untimed sessions ≥ stable accuracy `(eng 80%)`; log latency; label "automatyzacja wiedzy jawnej" in UI text, never "intuicja" (GRM-16).
**Checkpoint items** count as retrievals (they update the schedule) but never set `learned` (CORE-17).
**Writing tasks:** state `{task, date_written, categories, rewrite_done, claude_checked}`; the delayed new-text check is created automatically `≥ 7 days` after the first and only that one updates mastery (WRT-05, P-SCH-26). Second check ≥ 14 d optional (inference).
**Export / import:** JSON file download + upload, versioned (`v1`); `localStorage` as convenience, wrapped in try/catch; page renders without it.
**Feedback UI:** error span marked where a diff finds it (GRM-11); answer last on screen (ANTI-12); one-line cue ≤ ~200 characters; no praise; tick after a correct answer (CORE-09, CORE-10).
**Accents:** typed answers match after normalising case, punctuation, and optional accents (engineering choice per CORE-02 delivery note; accents marked separately in the error register per profile).
**Layout:** works on a phone (≥ 360 px), keyboard-first flow on desktop, 16 px side gutters.

## 8. Curriculum

**S1 note (2026-11-19):** the tables below are the original draft (56 lessons). The **source of truth** is now
`inventory_src.py` → `parts.json` / `../SPIS-LEKCJI.md`: 61 lessons, 11 modules. Renumbering: L25 new (fixed phrases);
old L25–L46 → L26–L47; new module **M9** "Zaimki z przyimkiem: ci, ne, cui" = L48–L51; old M9 → **M10** (L52–L54);
old M10 → **M11** (L55–L61). Questions with prepositions are extra cases in L01–L08, L18, L21 (§8.4). Drip cards:
31, at most one per lesson, never in checkpoint/test lessons; fixed-phrase drips sit in L48–L50 and L55–L59 because
L14–L46 were already full (eng).

### 8.1 Module and lesson table (draft for the Stage 1 gate; superseded, see note above)

`W` = writing lesson, `CP` = ends with the module checkpoint, `ind` = guided induction, `si` = structured-input items, `L` = lexical (phrase) lesson. Levels are CEFR tags for the user, not gates (GRM-13: no strict developmental gating). "Cases" are the targets; Stage 1 turns each bullet into one or more cases with ≥ 4 items.

**M1 Podstawy: znaczenia prostych przyimków (A1–A2)** — 9 lessons
| ID | Topic | Cases (scope bullets) |
|---|---|---|
| L01 | Czym jest przyimek + **di** | po co przyimki (polskie przypadki ↔ włoskie przyimki bez deklinacji, krótka mapa); di: posiadanie/należenie (la macchina di Luca), pochodzenie z miasta (sono di Cracovia), materiał (di legno), zawartość/ilość (un bicchiere d'acqua) · `ind` |
| L02 | **a** | kierunek do miasta (vado a Roma), a casa/a scuola/a letto, dopełnienie dalsze (scrivo a Marta), godzina (alle otto), wiek (a vent'anni) · `si` |
| L03 | **da** | pochodzenie (vengo da Milano), da + osoba (vado da Marco), od kiedy (abito qui da due anni), da + inf później · `si` |
| L04 | **in** | w kraju/regionie (vivo in Italia), środek transportu (in treno), miesiące/pory roku/lata, w ciągu (in due ore) · polskie *w/na* |
| L05 | **con** | towarzystwo, narzędzie, sposób (con calma) |
| L06 | **su** | na (sul tavolo), o/na temat (un libro su Verdi), su internet / alla radio / in TV (kolokacje) |
| L07 | **per** | kierunek (un treno per Roma), cel/odbiorca (un regalo per te), czas trwania (per tre ore), cena/wymiana · polskie *dla/na/za/przez* |
| L08 | **tra / fra** | pozycja, „za dwa dni” (fra due giorni), pomiędzy ludźmi (fra amici) · `si` · **W1** |
| L09 | Powtórka M1: dziewięć przyimków razem | mieszane zbiory konkurentów a/in/da, di/da, per/da, con/in; **CP-M1** |

**M2 Przyimki zlane z rodzajnikiem (A2)** — 4 lessons
| ID | Topic | Cases |
|---|---|---|
| L10 | a + rodzajnik, di + rodzajnik | al/allo/all'/alla/alle/ai/agli; del/dello/dell'/della/dei/degli/delle · `ind`, przypomnienie wyboru rodzajnika |
| L11 | da + rodzajnik, in + rodzajnik | dal…, nel… (wszystkie 7 form) · `ind` |
| L12 | su + rodzajnik, con (col/coi) + mieszane | sul…, col/coi (rzadko); mieszana tabela 5 przyimków × rodzajniki; `TF` |
| L13 | Kiedy rodzajnik znika, kiedy jest | a casa / alla casa di Anna; in Italia / negli Stati Uniti / nel Veneto; z dzierżawczymi; partytywne del pane; **CP-M2** · **W2** |

**M3 Miejsce i kierunek (A2–B1)** — 6 lessons
| ID | Topic | Cases |
|---|---|---|
| L14 | Miasta, kraje, regiony, wyspy | a + miasto, in + kraj/region/kontynent, rodzajnik przy liczbie mnogiej i określeniach (negli Stati Uniti, nel Sud Italia), wyspy (a Capri / in Sicilia / a Cuba) · `ind`, polskie *w/na* |
| L15 | Typowe miejsca | **L** · a casa, a scuola, al bar, al cinema, in ufficio, in banca, in farmacia, in centro, in campagna, in montagna, al mare… grupowane wg węzła (andare/stare/essere), ≤ 6 na węzeł |
| L16 | **da** + osoba / sklep / firma | dal medico, dal panettiere, da me/da te; polskie *u/do* · `si` |
| L17 | Pochodzenie i droga | sono di / vengo da; da … a …; per, attraverso, lungo, via · `si` |
| L18 | Ruch i miejsce w jednym zdaniu | stato in luogo vs moto a luogo vs moto da luogo z czasownikami (essere/stare/andare/venire/arrivare/tornare); a/in/da/per jako konkurenci |
| L19 | Powtórka M3 | miejsce, kierunek, pochodzenie razem; **CP-M3** · **W3** |

**M4 Czas (A2–B1)** — 4 lessons
| ID | Topic | Cases |
|---|---|---|
| L20 | Punkt w czasie | a + godzina/święto/wiek; in + miesiąc/pora/rok/wiek (nel Novecento); di + sera/notte (nawyk); rodzajnik z datami · `ind` |
| L21 | Trwanie, początek, termin | **da / per / in / fra-tra** (od…, przez…, w ciągu…, za…); konkurenci naprzemiennie · `ind`, `si` |
| L22 | Od … do … | da … a …, dal … al …, dalle … alle …; kombinacje ze zlanymi przyimkami |
| L23 | Powtórka M4 + polskie *za/od/do/przez/w* w czasie | **CP-M4** · **W4** |

**M5 Inne znaczenia (B1)** — 5 lessons
| ID | Topic | Cases |
|---|---|---|
| L24 | Sposób i środek | a piedi, in treno/in macchina/in bici, con calma, di corsa, in fretta, a voce alta, a mano, per mezzo di · węzły po ≤ 6 |
| L25 | Przyczyna i cel | per (cel/przyczyna), di (morire di fame, piangere di gioia), da (tremare dal freddo), per + inf cel · `ind` |
| L26 | Materiał, zawartość, przeznaczenie | di legno / in cotone; una tazza di tè vs una tazza da tè; occhiali da sole, sala da pranzo, carta da lettere · `ind`, `si` |
| L27 | Sprawcza i cecha, miara, cena | scritto da; una ragazza dai capelli biondi / con la barba; a 3 euro al chilo, a cento all'ora, più alto di cinque centimetri |
| L28 | Partytyw i porównanie | del pane, un po' di, più/meno di, **di** vs **che**; **CP-M5** · **W5** |

**M6 Czasowniki + przyimek (A2–B1)** — 9 lessons, all `L`, grouped by node; 6–8 targets per lesson, ≤ 6 per node; non-congruent first
| ID | Topic | Cases |
|---|---|---|
| L29 | Gdzie polski ma przyimek, a włoski nie | aspettare (*czekać na*), cercare (*szukać*), ascoltare (*słuchać*), guardare (*patrzeć na*), pagare (*płacić za*), ringraziare + per |
| L30 | Czasowniki + a (osoba) | telefonare, rispondere, scrivere, dire, dare, chiedere a qualcuno; piacere a; assomigliare a |
| L31 | Czasowniki + a (rzecz, czynność) | pensare a, partecipare a, assistere a, rinunciare a, credere a, giocare a, servire a, abituarsi a |
| L32 | Czasowniki + di I | parlare di, ricordarsi di, dimenticarsi di, accorgersi di, occuparsi di, fidarsi di |
| L33 | Czasowniki + di II (uczucia i stany) | innamorarsi di, preoccuparsi di/per, aver bisogno/paura/voglia di, vivere di, soffrire di, ridere di |
| L34 | Czasowniki + da / in / su / con | dipendere da, guarire da; credere in, consistere in, trasformarsi in; contare su, puntare su; sposarsi con, litigare con, essere d'accordo con |
| L35 | Ten sam czasownik, różne przyimki | pensare a/di, credere a/in/di, chiedere a/di, finire di/con/per, partire per/da, parlare di/con — `CT` contrast items, only after each pair is learned |
| L36 | Czasowniki ruchu | entrare in, uscire di/da, salire su/in, scendere da, passare da/per, arrivare a/in/da, tornare a/da/in |
| L37 | Powtórka M6 | **CP-M6** (wrong-preposition MC allowed here, T1) · **W6** |

**M7 Przymiotniki i rzeczowniki + przyimek (B1)** — 4 lessons, all `L`
| ID | Topic | Cases |
|---|---|---|
| L38 | Przymiotniki + di | contento di, felice di, pieno di, capace di, stanco/stufo di, sicuro di, orgoglioso di, geloso di, curioso di |
| L39 | Przymiotniki + a/da/con/per/in | interessato a, abituato a, pronto a/per, simile a, diverso da, contrario a, favorevole a, allergico a, arrabbiato con/per, bravo a/in/con, preoccupato per |
| L40 | Rzeczowniki + przyimek | voglia di, paura di, bisogno di, motivo di, idea di, possibilità di, occasione di/per, risposta a, soluzione a/per, differenza tra/fra |
| L41 | Powtórka M7 | **CP-M7** · **W7** |

**M8 Przyimek + bezokolicznik (B1)** — 5 lessons, all `L`
| ID | Topic | Cases |
|---|---|---|
| L42 | Bez przyimka przed bezokolicznikiem | volere, potere, dovere, sapere, preferire, desiderare, lasciare, far fare |
| L43 | a + bezokolicznik | cominciare a, continuare a, riuscire a, imparare a, andare a, venire a, aiutare a, invitare a, provare a, mettersi a |
| L44 | di + bezokolicznik | finire di, smettere di, cercare di, decidere di, sperare di, dimenticare di, rifiutarsi di, permettere di, promettere di, avere voglia/intenzione di |
| L45 | a / di / bez przyimka razem | `CT` contrast items; stare per + inf; czasowniki dwoistej konstrukcji |
| L46 | per / da / senza / prima di / dopo / invece di + inf; **CP-M8** · **W8** | per + inf (cel), da + inf (qualcosa da mangiare), senza + inf, dopo aver/essere + part. pass., prima di (drip), invece di (drip) |

**M9 Wyrażenia przyimkowe (B1)** — 3 lessons (members obey §8.3)
| ID | Topic | Cases |
|---|---|---|
| L47 | Przyczyna i skutek | a causa di / per via di / grazie a / in seguito a — **one per lesson** from the group, rest by drip |
| L48 | Odniesienia i porównania | rispetto a, a differenza di, oltre a, a parte, tranne/eccetto, invece di/al posto di (grupowane wg §8.3) |
| L49 | Formalne i abstrakcyjne; **CP-M9** · **W9** | in caso di, a seconda di, nonostante, mediante/tramite, presso, circa, in base a / a proposito di / riguardo a (grupy synonimów po jednym) |

**M10 Polskie pułapki i całość (B1)** — 7 lessons
| ID | Topic | Cases |
|---|---|---|
| L50 | Polskie *do, z, u, od, dla* | do → a/in/da/per/fino a; z → con/di/da; u → da/presso; od → da; dla → per |
| L51 | Polskie *w, na, o, za, przez* | w/na → in/a/su/da; o → di/su/a; za → per/fra/dopo; przez → per/attraverso/da |
| L52 | Polskie *bez, według, mimo, dzięki, podczas, z powodu* | senza, secondo, nonostante, grazie a, durante, a causa di |
| L53 | Całość I: wszystkie moduły mieszane | cross-module mixed sets, error hunts · **W10** |
| L54 | Całość II: błędy, które ci zostały | adaptive set built from the learner's own lapses; reviewer tasks |
| L55 | **Test końcowy, część 1** | ~35–40 items, production ≥ 60% |
| L56 | **Test końcowy, część 2** i plan dalszej nauki | ~35–40 items; report per module, labelled "controlled accuracy" (GRM-02) |

### 8.2 Part definition (`parts.json`, Stage 1)

One object per lesson topic: `id` (L01…), `module`, `title` (Polish), `level` (A1/A2/B1 tag), `kind` (`rule` | `lexical`), `flags` (`ind`, `si`, `W`, `CP`), `cases[]` (each: `case_id`, Polish label, short scope, `l1_contrast` yes/no), `competitors[]` (case or part ids that compete for the same slot → feeds the mixed sets, GRM-08), `needs[]` (acyclic), `drip_sets[]`. Competitor map is **mandatory** per case: without it the scheduler cannot interleave (CORE-14).

### 8.3 Tight sets, synonym groups and the drip schedule (T2)

`inventory/tight_sets.tsv` lists, per set: members, antonym partners, synonym groups, `level`.

| Set | Members (Stage 1 verifies and may extend) | Rule |
|---|---|---|
| `TS-SPACE` | sopra, sotto, davanti a, dietro (a), accanto a, vicino a, lontano da, di fronte a, in mezzo a, dentro, fuori (di/da), intorno a, in cima a, in fondo a, a destra di, a sinistra di | ≤ 1 new per lesson; antonym partners in different lessons; each introduced as a micro-card after its **known** competitor (su, in, tra) is in place |
| `TS-TIME` | prima di, dopo, durante, fino a, entro, verso, oltre | same |
| `SG-CAUSE` | a causa di, per via di, grazie a, in seguito a | **one** member per lesson; contrast item only when ≥ 2 are recalled |
| `SG-TOPIC` | a proposito di, riguardo a, circa, in merito a | one per lesson |
| `SG-INSTEAD` | invece di, al posto di | different lessons |
| `SG-EXCEPT` | tranne, eccetto, salvo, a parte | one per lesson |
| `SG-BASIS` | secondo, in base a, stando a | one per lesson |
| verb sets | verbs sharing a Polish gloss (e.g. ricordare / ricordarsi di) | PHR-06: no synonymous collocations in one set |

**Drip rule:** at most **one micro-card per lesson** from L14 on; the planner (Stage 3, `plan_curriculum.py`) assigns members to lessons (≈ 23 cards across L14–L46, rest inside M9). `check_drip.py` rejects any lesson with 2+ new members of one set or with antonym partners together (CORE-15, VOC-09, P-SES-03).

## 9. Bank formats (Stage 2 writes the full `FORMATS.md`)

Fork `Włoski/B1/_build/FORMATS.md` and change only what follows.

**Common item fields:** `id` (`<LESSON>-001`), `type` (§6.1), `target_id` (case or pair), `prompt`, `answer`, `variants[]`, `options[]|null`, `ok|null`, `expl` (Polish, ≤ 2 sentences, ≈ ≤ 200 characters, task-level, no praise), `hint` (clue that does not reveal the answer), `mode` (`comp|prod`), `scope` (2–5 words), plus new fields: `case_id`, `kind` (`rule|lexical`), `confusion_set`, `l1_contrast` (Polish line or ""), `tags {level, theme}`, `unlock_after`, `gloss` (only if the sentence needs one non-A2/B1 word).

**Quotas (Stage 2 fixes the exact numbers after a trial; start here, all `(eng)`):**
- Rule lesson: ≥ 8 cases, **≥ 4 items per case**, ≥ 2 of them production, total ≥ 48; composition at least GF 14, TF 6 (where relevant), MC 8, SF 8 (45–55% `ok=true`), PS 6, CT 4, SI 4 if flagged. Every scope bullet ≥ 3 items.
- Lexical lesson: 6–8 targets over ≥ 2 nodes (≤ 6 per node); per target ≥ 5 items: 1 `IC`, 1 `PI`, 1 `PC`, 2 `GF` in different sentences, 1 `PF`; `FX` ≥ 1 per non-congruent pair (locked); `CT` for competing pairs; MC with wrong prepositions **forbidden** in lexical learning files (T1) and **allowed** only in `tests/`.
- Micro-cards (`drip/`): per member 1 `IC` + ≥ 4 items.
- Checkpoints: 24 items (≥ 60% production) per module, cumulative; final test 70 items in two halves.
- Production share across the course ≥ recognition share in later sessions (GRM-04, P-GRM-05).

**Rule card (`rules/<LESSON>.json`):** `{part, title, rule[1–3 sentences], examples[2–4 {it, pl}], contrast, induction|null}`; `ind` lessons must carry an `induction` object with 3–6 examples, 1–3 questions, 3 candidate rules (GRM-03). Bold only a few target forms (GRM-14).

**"Dlaczego?" text (`explain/<LESSON>.json`):** `{part, sections:[{h, p[]}]}` with fixed sections: *O co chodzi* (the idea behind the preposition or the construction), *Jak to jest po polsku* (the Polish case or preposition that does the same job, with the typical Polish-caused error, GRM-13), *Zasada* (the rule in full sentences, linked to the rule card), *Pułapki* (3–5 concrete traps), *Przykłady* (4–8 sentences, Italian + Polish). Target 180–350 words, up to ~450 for the hardest lessons (L21, L25, L26, L35). Full, natural Polish sentences; no telegram style; no unexplained jargon; "ty". The learner must be able to answer "dlaczego tu a, a nie in?" from the text (D10).

**Writing task (`writing/<TASK>.json`):** `{id, lesson, prompt (Polish situation), words 60–120, target_categories[], model_text (hidden until submit), checklist[], reviewer_text (60–120 words, 3–6 planted errors, key[{span, category, fix}]), recheck_of, min_days_after: 7}`. Error categories: 1 wrong preposition, 2 missing preposition, 3 extra preposition (Polish-caused), 4 merger error (articulated form), 5 article inserted/omitted, 6 preposition + infinitive (a / di / Ø), 7 accent and spelling (marked **separately**, profile). Topics from the wide-variety list in §0.

**Vocabulary control (`check_lexicon.py`):** sentences use words from `Włoski/italian_B1_wordlist_Profilo.md` plus cognates; ≤ 1 outside word per sentence, always glossed; no new vocabulary is taught here (VOC-06 intact-with-meaning if one slips in).

## 10. Italian correctness and Polish quality (ground truth)

The learner's weakest areas are accuracy and agreement; one wrong preposition in a bank is a taught error. Therefore:

1. **`inventory/GROUND_TRUTH.tsv`** (Stage 1): every rule, case and lexical pair in the course gets a row: `item`, `rule/government`, `source_url`, `source_name`, `date_checked`, `status` (`confirmed` | `variant` | `regional` | `disputed`). Sources: Treccani (Vocabolario, Enciclopedia dell'italiano), Accademia della Crusca, Sabatini-Coletti / Garzanti online, grammar of Serianni; use `WebSearch`/`WebFetch`. **Only `confirmed` and acceptable `variant` rows may appear in banks**; `regional`/`disputed` stay out or appear as accepted `variants` only.
2. **Italian review** of every bank file by a *different* agent than the author, against `GROUND_TRUTH.tsv` and a checklist (preposition, article, agreement, accents, sentence naturalness, answer uniqueness, `variants` completeness). Log in `reviews/<file>.md` with the share of items changed (quality signal: A1-A2 build saw about 5–30%; if it rises, tighten the brief).
3. **Answer uniqueness check:** for each `GF/MC/CT` item the author lists every defensible alternative; if two prepositions are acceptable the item is rewritten or both go into `variants` (a learner must never be marked wrong for a correct sentence).
4. **Polish-editor review** of all rule cards, explanations, hints and `expl` against `STYLE_PL.md`; `check_style.py` greps banned patterns (telegraphic notes, "należy zauważyć", doubled spaces, English calques, gendered address where a neutral form exists).
5. **Cross-check with existing material** (read-only): `Włoski/Skrypt/04-przyimki.html`, `_plan-budowy.md` rows 22–35. Differences are logged in §14 as information for the user; nothing is edited there.

## 11. Verification

| Check | Tool | Pass criterion |
|---|---|---|
| Bank structure, quotas, forbidden templates | `check_bank.py` (fork of B1) | 0 errors on every file |
| Lexical-learning files contain no wrong-preposition MC | `check_bank.py` rule | 0 hits (T1) |
| Tight sets / drip | `check_drip.py` | 0 lessons with 2+ new members of a set; no antonym partners together |
| Curriculum | `check_curriculum.py` | every case placed once; `needs` respected; every case has ≥ 1 competitor entry; ≥ 4 items per case; lessons within the time budget model |
| Vocabulary control | `check_lexicon.py` | ≤ 1 unlisted word per sentence, glossed |
| Polish style | `check_style.py` | 0 hits |
| Item difficulty (S3b) | `check_difficulty.py` + reviewer `DIFF` log | 0 errors (no PS cue with the answer preposition, no label cues, ≤ 50 % one answer per file); `DIFF` ≤ 10 % per batch |
| Scheduler | `simulate.js` at 70 / 85 / 95% simulated accuracy, 1 lesson/day and 2/day, with 3-day gaps | completes; no first review after ≥ 7 d for a new structure; no item reviewed on its intro day; backlog stays bounded; lesson ≤ 30 min in the model |
| Browser | `verify.js` via Chrome (`cdp.js`) on desktop and 390 px width | all lesson types render; export/import round-trips; progress survives reload; no console errors; screenshots in `shots/` |
| Honest report | final report §13 | see below |

## 12. Stages

Science files: numbers refer to `Science/NN-*.md`; `00` is always read in full; `01` and `02` always. Modules 13 (pronunciation), 14 (listening), 15 (reading), 17 (speaking) are **not loaded**: the course has no audio, reading strand or speaking (README loading guide: "Grammar items", "Collocations …", "Writing tasks"). 10 only where vocabulary glossing matters.

**Current stage table (D17, 2026-11-19).** Five steps, no user gates. The old table below is kept as the detailed definition of each sub-stage; its "Gate" column is void.

| Step | Covers old stages | What | Status |
|---|---|---|---|
| S1 | 1 + 2 | Audit/repair inventory (§16), add §8.4 topics, `GROUND_TRUTH.tsv` from Treccani/Crusca, final `parts.json` + `SPIS-LEKCJI.md` (~60 lessons), `check_inventory.py`, specs (`FORMATS.md`, `STYLE_PL.md`, `CORRECTION_PROTOCOL.md`), validators, briefs, sample bank | DONE 2026-11-19 (61 lessons, 233 cases, 177 pairs, GT 410 rows; check_inventory 0 errors; validator tests all pass) |
| S2 | 3 + 4 | Engine, calendar-day scheduler + Powtórki mode (D16), simulator, 30-min model check, pilot L01–L03 with both reviews, browser check (no user gate) | DONE 2026-11-20 (new engine, not a B1 fork; simulate.js passes 5 scenarios; verify.js passes; no plan_curriculum.py: placement and drip are fixed in parts.json) |
| S3 | 5.1–5.3 | Content M1–M5 incl. §8.4 questions + fixed phrases, reviews | DONE 2026-11-20 (L01–L08, L10–L18, L20–L29 + 9 drip cards = 1,717 items; L09 and L19 are checkpoint-only, content in S5; every file has Italian review + Polish edit logs in `reviews/`) |
| S3b | 5.1–5.3 redo | **Difficulty rewrite** after learner feedback (2026-11-20): `DIFFICULTY.md` (Q1–Q12) + `check_difficulty.py`. Learner test of L01 added: Q11 (L01–L08: GF ≤ 10, SF ≥ 12, PS ≥ 8; checker `SINGLE_PREP_UPTO`), Q12 (`tr` = Polish translation of every scored item, shown after the check with the full Italian sentence; engine done), GF with `___ (word)` graded with or without the word (the old *d'acqua* bug). Order per lesson: author pass → Italian review → Polish edit → rebuild + simulate + verify. Status 2026-11-20: **L01–L05 DONE** (author → Italian review → Polish edit; IT changed 5–18 %, DIFF ≤ 6.6 % per lesson; PL changed 10–27 %, mostly hints that named the answer); rebuilt `kurs-przyimki.html` (--upto=L29), bank/style/difficulty 0 errors, simulate --all and verify pass. Then: L06–L08 same treatment (raise `SINGLE_PREP_UPTO` to 8), `tr` for L10–L29 + drip (add each to `TR_REQUIRED`), DIFF pass over L10–L29 (D-CUE hits L13, L14, L17, L18, L21 …) | L01–L29 + all drip cards DONE 2026-11-30 (see S3B_QUEUE.md); S3b closed |
| S4 | 5.4–5.6 | Content M6 → end incl. *ci/ne* and relatives, reviews. **Authoring changes from S3b:** every author reads `DIFFICULTY.md` first; `check_difficulty.py` 0 errors is an acceptance check; reviewers log `DIFF` findings and a batch with > 10 % `DIFF` goes back to its author; lexical lessons: PI options are always 3–4 real phrases with **meaning** competition (not one obvious fit), PC/PF situations do not echo the Polish preposition word for word, FX calques are the ones Poles actually produce; at least 1 in 5 items per lesson on the rule's boundary (Ø, *ci/ne* vs full phrase, competing government) | TODO |
| S5 | 6 + 7 | Checkpoints, final test, writing tasks, skrypt page, full verification, final report, profile update | TODO |

| Stage | What | Science to load | Outputs | Acceptance check | Gate | Status |
|---|---|---|---|---|---|---|
| 0 | Setup: this plan, profile section "Kurs: Przyimki", folder | 00, 01, 02, 12, 20, 21, 11 | `_build/BUILD_PLAN.md`, profile section | files exist; plan cites rule IDs | – | DONE (2026-11-19) |
| 1 | **Inventory and ground truth**: expand §8 into `parts.json` with cases, competitors, needs; tight sets and synonym groups; lexical pair lists with Polish government and congruent/non-congruent tags; `pl_contrast.tsv`; `GROUND_TRUTH.tsv` verified from web sources; cross-check with old script; produce `SPIS-LEKCJI.md` | 00, 01, 02, 11, 12 | `inventory/*`, `parts.json`, `check_inventory.py`, `SPIS-LEKCJI.md`, `INDEX.md` | every case in exactly one lesson; every case has competitors; acyclic `needs`; every lexical pair has a ground-truth row with `confirmed`/`variant`; lesson count within 53–59 | **user approves `SPIS-LEKCJI.md`** | TODO |
| 2 | **Specs and quality tools**: `FORMATS.md`, `STYLE_PL.md`, `CORRECTION_PROTOCOL.md`, validators, agent briefs, sample bank | 00, 01, 02, 11, 12, 16, 20, 21 | specs, validators, `BRIEF_*.md`, sample files | good sample passes, bad samples fail on every rule (incl. T1, drip) | – | TODO |
| 3 | **Engine and planner**: fork B1 engine; calendar-day scheduler (§7); micro-cards; checkpoints; writing task flow; export/import; `plan_curriculum.py` (places cases, assigns drip cards, builds lesson ranges); simulator | 00, 01, 02, 20, 21 | engine files, `build.py`, `curriculum.json`, `CURRICULUM.md`, `simulate.js`, `verify.js` | stub build opens; simulation passes (§11); every case placed once; drip constraints pass | – | TODO |
| 4 | **Pilot**: lessons L01–L03 complete (rule cards, explanations, items, micro-cards if any), `przyimki-skrypt.html` skeleton; build; Chrome check | 00, 01, 02, 11, 12, 20, 21 (+10 for glosses) | pilot banks, `reviews/`, pilot `kurs-przyimki.html` | validators 0 errors; Italian review + Polish-editor review logs; browser check passes | **user tries it and approves** | TODO |
| 5.1 | Content M1 (L04–L09) | as stage 4 | banks, reviews | validators 0; both reviews logged | – | TODO |
| 5.2 | Content M2 + M3 (L10–L19) | as stage 4 | banks, reviews | same | – | TODO |
| 5.3 | Content M4 + M5 (L20–L28) | as stage 4 | banks, reviews | same | – | TODO |
| 5.4 | Content M6 (L29–L37) | as stage 4 + 16 | banks, reviews | same | – | TODO |
| 5.5 | Content M7 + M8 (L38–L46) | as stage 4 + 16 | banks, reviews | same | – | TODO |
| 5.6 | Content M9 + M10 (L47–L54) | as stage 4 + 16 | banks, reviews | same | – | TODO |
| 6 | **Tests and writing**: 9 checkpoints, final test (L55–L56), ten writing tasks with reviewer texts, delayed re-check tasks, `przyimki-skrypt.html` generation | 00, 01, 02, 16, 20, 21 | `banks/tests/`, `banks/writing/`, `przyimki-skrypt.html` | validators 0; every checkpoint covers module + earlier; final ≥ 60% production | – | TODO |
| 7 | **Verification and report**: full build, simulation, browser check on desktop and phone width, Italian spot audit of 5% random items by a fresh agent, final report to user (§13), update profile with course status | 00, 01, 02 | `kurs-przyimki.html`, `VERIFY.md`, report | §11 all green | **user accepts** | TODO |

**Agent work method (token-saving, as in the English A1-A2 build):** one author per 2–3 lessons, one Italian reviewer and one Polish editor per 4–5 files; authors read the stage work list, not the whole plan; at most 3 agents at once; reviewers never review their own files. Parallelise by lesson file; never two agents on one file.

### 12.1 Agent brief skeleton (copy into `BRIEF_bank.md`)

1. Read `FORMATS.md`, `STYLE_PL.md`, the lesson row in `parts.json`, the lesson's cases and `GROUND_TRUTH.tsv` rows. Do not invent a rule that is not in `GROUND_TRUTH.tsv`; if you need one, add the row with a source first.
2. Write the rule card, explanation, items (quota in §9) for the lesson; for lexical lessons, intro cards and items with the congruent tag and Polish contrast.
3. For every production item list all defensible answers in `variants`; for MC distractors use only **forms that compete in the rule** (rule lessons); never put a wrong preposition into a lexical learning file (T1).
4. Run `check_bank.py <files>` and `check_lexicon.py`; fix until 0 errors; do not edit the validators.
5. Hand over to the reviewer with a list of items where you were unsure.

## 13. Final report requirements (`CLAUDE.md` §How to work)

After Stage 7, report to the user in plain words:
- the rule IDs that shaped the course and where, by module;
- every departure from `Science/` (§4) and every place where the user's wish prevailed over a SHOULD/inference (T5, T6);
- which parts rest on **(inference)**, **grade C** or engineering choices: lesson length split, 3-day/7-day ladder offsets, drip schedule, quotas, thresholds, timed-item unlock, writing frequency (W lessons), checkpoint size;
- what the data can **not** show: controlled accuracy is not spontaneous use (GRM-02); 30 min/day with production and the writing tasks, not the streak, drives progress (ANTI-19);
- what the user should do next: send the W-lesson texts to Claude; do the delayed re-check after ≥ 7 days.

## 14. Open items and risks

| # | Item | Owner | Status |
|---|---|---|---|
| O1 | Confirm that the limited translation variant `TR` (T6) may exist, or drop it | user | **closed 2026-11-19: keep (D15)** |
| O2 | Lesson count ≈ 60 after D14; S1 may merge/split ±3 (acceptance range 57–64) | S1 | open |
| O3 | Which engine features come from `Angielski/A1-A2/_build/engine_*` (retake, accept-my-answer) vs the B1 engine | Stage 3 agent | open |
| O4 | Risk: Italian prepositions with lexical government have regional/variant usage (e.g. *a/in* with some places, *di/da* with some verbs); mitigated by `GROUND_TRUTH.tsv` status column and answer-uniqueness check | Stage 1/5 | open |
| O5 | Risk: 30-min lessons with 6–8 new lexical targets plus review may overrun; the simulator and the trial pilot (Stage 4) decide whether to cut to 6 targets `(eng)` | Stage 3/4 | open |
| O6 | Risk: user backlog if gaps ≥ 4 days; review-only lessons (§6) handle it; user asked for no other catch-up logic (D7) | Stage 3 | accepted |
| O8 | Agents' issue files list ~60 further B1 pairs (`research/GT_pairs_issues.md`) and meaning-shift traps (*pensare di* + noun, *credere a/in*, *contento per*); authors must avoid ambiguous frames. More pairs only if S3/S4 lessons have room (≤ 6 per node) | S3/S4 | open |
| O9 | Harder items (S3b) lower first-try accuracy → more requeues → longer lessons. Re-run `simulate.js --all` after every rewrite; if a lesson model exceeds 35 min, cut blocked items per case, never the difficulty | S3b/S4 | open |
| O7 | The learner's profile says weak points include articles/agreement; L10–L13 include article-choice reminders. Not a separate course | Stage 1 | accepted |

## 15. Log

- 2026-11-19: Stage 0. Intake interview (grilling, 3 rounds) → decisions D1–D12. Science read: 00, 01, 02, 12, 20, 21, and parts of 10 (VOC-09), 11 (PHR-03…08), 16 (WRT-01/02/05/14). This plan written; profile section "Kurs: Przyimki" added.
- 2026-11-19: Stage 1 partly done by a light agent (inventory/*.tsv, parts.json 56 lessons/195 cases, no GROUND_TRUTH), then stopped by the user. Review grilling (Opus) → D13–D18, §8.4, §16, 5-step table. Next: S1.
- 2026-11-19: **S1 done.** Science read: 00, 01, 02, 11, 12, 20, 21. Inventory audited and restructured (61 lessons, new L25 and M9; questions as cases; 8 fixed-phrase drips); Italian fixes from §16; congruency re-tagged with one rule (~45 tags changed, most multiword prepositions y→n); Polish-contrast table rewritten. Two source-check agents + own Treccani checks → `GROUND_TRUTH.tsv` (410 rows: no wrong Italian; ~100 rows with accepted variants that banks MUST list; Crusca pages unreachable (403), Treccani used throughout). Added rules: streets (in via/in piazza), days without preposition, contro, 5 pairs (mancare a, rendersi conto di, fare a meno di, pronto a/per, dire a qlcu. di). Specs, validators, briefs, validator tests written. Open: O8. Next: S2 (engine, scheduler, Powtórki, simulator, pilot L01–L03).

## 16. Audit findings on the earlier Stage 1 output (fix in S1)

- Italian to correct or variant-mark: *Abito su questa strada* (→ *in questa strada / in via…*); L12 *nel bar* taught before L15 *al bar* (use *al bar*); *caffè con latte* (→ *caffè con il latte* or another example); *in maggio* must accept *a maggio* (both standard).
- Profile rule broken: *Corro tre volte alla settimana* (running theme) → change topic; accept *a settimana* as variant.
- `congruent` tags in `lexical_pairs.tsv` inconsistent (e.g. *ridere di / śmiać się z* = y but *vivere di / żyć z* = p; *diverso da / różny od* = p but *lontano da / daleko od* = y). Re-tag every pair with one rule: **y** = the literal translation of the Polish government gives the correct Italian construction; **p** = Polish preposition maps to several Italian ones, one of them correct; **n** = literal translation gives a wrong construction (calque). Tags drive PHR-08 extra relearning.
- Every example and pair still needs a `GROUND_TRUTH.tsv` row; nothing is `confirmed` yet.

## 8.4 Scope additions (D14) — placement decided by `needs` (S1 finalises)

| Topic | Placement | Cases (S1 expands) |
|---|---|---|
| Questions with prepositions | inside L01–L08, L14–L18, L20–L22 as extra cases (no new lesson) | *Di chi è? Di dove? Con chi? A chi? A che ora? Da dove? Da quanto tempo? Per quanto tempo? Fra quanto? In che anno? Su che cosa?* |
| Fixed prepositional phrases | new lesson in M5 after L24 | *di solito, di nuovo, di sicuro, per fortuna, per caso, per esempio, a volte, a lungo, a presto, in ritardo, in anticipo, in orario, in tempo, in fretta (from L24), da solo, al massimo, almeno…*; near-synonym pairs split by drip (CORE-15 C) |
| *ci* / *ne* (preposition side) | new lesson after M7 (needs L31, L32, L38–L40) | *ci* = a/in/su + place or thing (*ci vado, ci penso, ci credo*); *ne* = di/da + something (*ne parlo, ne ho bisogno, ne sono contento, ne vengo*); partitive *ne* only as di + quantity; not a pronoun course |
| Relative pronouns with prepositions | 2 new lessons after the *ci/ne* lesson | *a cui, di cui, in cui, con cui, per cui, da cui, su cui, tra cui*; *il quale / la quale* with articulated prepositions (*al quale, della quale*) as B1 recognition-plus-production; *che* vs *cui*; reuses M6–M7 governments (*la persona a cui penso, il libro di cui parlo*); profile weak point 4 |

- 2026-11-20: **S2 + S3 done.** Engine written fresh (B1 engine is word/batch based): `engine_core.js` (calendar-day ladder gaps 1,3,3,7,16,30,60,120; non-congruent pairs 1,2,2,3,…; one production item per due target; first production attempt decides; hint + 1 retry only for structures taught on an earlier day; no typo tolerance because one letter separates da/di, a/e; accent-only misses accepted and logged; test hits never advance a rung, misses lapse; protective review-only lesson at backlog > 2.2 review shares), `engine_ui.js`, `build.py`, `simulate.js`, `verify.js`. Real M1–M5 build (29 lessons, 1,717 items): bank check 0 errors, style 0 hits, simulation 70/85/95 %, 2 lessons/day and 3-day gaps all pass, lesson time in the model 18–34 min (L28 39 min worst, `(eng)` constants in CFG.sec), browser check passes at desktop and 390 px. Italian review changed 7–21 % of items per batch, Polish edit 4–18 % of strings. Typical review findings fed back into the author briefs: variants not confirmed by GROUND_TRUTH, article alternatives, a second preposition that also fits, hints that reveal. Departures: none new from Science. Open for S4/S5: tests/writing/skrypt; L09/L19 checkpoints; the unexplained `check_lexicon.py` crash on .json files (use jsonl only).
- 2026-11-20: **S3b L01–L05 done.** Learner feedback: items patronising, gap-fills pointless in one-preposition lessons, wants translation after the check, *d'* grading bug. Made `DIFFICULTY.md` (Q1–Q12), `check_difficulty.py` (D-CUE, D-LABEL, D-SAME, D-TR, D-DUP, D-HINT), engine shows full sentence + `tr` after every check, GF with `___ (word)` graded with or without the word. L01–L05 rewritten (GF 9–10, SF 17–24, PS 9–13, `tr` everywhere; most frequent gap answer ≤ 50 %; no articulated forms before L10, CORE-16/Q6b). Logs `reviews/L0*-difficulty-{it,pl}.md`, originals in `reviews/difficulty/`. Next: L06–L08 same treatment, `tr` + DIFF pass for L10–L29, then S4 with the new standard.
- 2026-11-30: **S3b done.** L23–L29 rewritten (tr on all 1,747 items), Italian reviews L21–L29, Polish edits L11–L29, `TR_REQUIRED` = L01–L29 + drips. Rebuilt `kurs-przyimki.html` (--upto=L29): checks 0 errors, simulate --all ok (70 % accuracy worst lesson 39.6 min in the model, O9 still open), verify.js ALL PASS. Next: S4 (M6 → end), then S5.
