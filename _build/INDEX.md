# INDEX: files of the prepositions course build

Keep current at the end of every step (BUILD_PLAN §0 point 7).

| path | what | made by | status |
|---|---|---|---|
| `../SPIS-LEKCJI.md` | lesson list for the learner (61 lessons) | `make_inventory.py` | generated, S1 |
| `BUILD_PLAN.md` | master plan, decisions, stage table §12, log §15, audit §16 | hand | current |
| `inventory_src.py` | **single source** of lessons, cases, pairs, Polish contrasts | hand | S1 |
| `make_inventory.py` | generates `inventory/*.tsv`, `parts.json`, `../SPIS-LEKCJI.md` | hand | S1 |
| `parts.json` | lessons with cases, pairs, drip card, flags, needs | generated | S1 |
| `inventory/cases.tsv`, `lexical_pairs.tsv`, `tight_sets.tsv`, `pl_contrast.tsv` | inventory tables | generated | S1 |
| `inventory/GROUND_TRUTH.tsv` | every case and pair checked against Treccani / Crusca / grammars | merged from `research/GT_*.tsv` | S1 |
| `research/GT_cases.tsv`, `GT_pairs.tsv`, `*_issues.md` | source-check agents' raw output | agents | S1 |
| `check_inventory.py` | inventory acceptance check (counts, needs, competitors, nodes, drip, ground truth) | hand | S1 |
| `verify_pairs.py` | earlier agent's loose Treccani matcher; superseded by GROUND_TRUTH, kept for reference | earlier agent | obsolete |
| `FORMATS.md` | bank formats and quotas | hand | S1 |
| `STYLE_PL.md` | Polish style rules | hand | S1 |
| `CORRECTION_PROTOCOL.md` | how Claude corrects pasted writing | hand | S1 |
| `BRIEF_bank.md`, `BRIEF_review.md`, `BRIEF_pl_editor.md` | agent briefs (author also writes the "Dlaczego?" text; no separate BRIEF_explain) | hand | S1 |
| `check_bank.py`, `check_style.py`, `check_lexicon.py`, `lexicon_extra.txt` | bank validators | hand | S1 |
| `tests/test_validators.py` | validator acceptance test (good passes, 17 bad variants fail) | hand | S1 |
| `engine_core.js` | scheduler (calendar-day ladder 1/4/7/14/30/60, then 120/240), lesson builder, Powtórki mode, grading, replay | hand (new, not a B1 fork: B1 engine is word/batch based) | S2 |
| `engine_ui.js`, `engine_head.html` | screens: home, lessons, session cards (all item types, hint+retry, accept-my-answer), writing flow, errors, progress, export/import; CSS from the B1 trainer | hand | S2 |
| `build.py` | assembles `../kurs-przyimki.html` (`--upto=Lnn`, `--stub` synthetic items, `--force`) | hand | S2 |
| `simulate.js` | headless scheduler simulation (`--all`: 70/85/95 %, 2 lessons/day, 3-day gaps) | hand | S2 |
| `verify.js`, `cdp.js` | headless Chrome checks (render, resume, reload, export, 390 px) | hand | S2 |
| `kurs-stub.html`, `data.json` | generated test build / build data | generated | S2 |
| `banks/` | content: rules, explain, grammar, lexical, drip (L01–L29 done, reviewed); tests/writing in S5 | agents | S3 done |
| `reviews/*-it.md`, `*-pl.md` | review logs per batch | agents | S3 |
| `kurs-m1-m5.html`, `kurs-pilot.html` | partial builds for checks (not deliverables) | generated | S3 |
| `reviews/` | review logs | agents | empty |
