# L34 Italian review (lexical L34, rules, explain, drip loc.fuori)

Checked: 71 lexical items (24 scored GF/MC-type, plus IC/PI/PC/PF/FX), rule card, explanation, 9 drip items.
Changed: 11 lexical items + 1 drip item + explanation (1 sentence) = about 17 % of lexical items (12/71). DIFF findings: 5 (L34-019, 044, 047, 065, 045) = 7 %, under 10 %.
check_bank, check_style, check_lexicon (jsonl), check_difficulty, check_inventory: 0 errors.

| id | before | after | reason |
|---|---|---|---|
| L34-005 | variants incl. `si innamora di` | removed present tense | tense clash with `ha visto ... e` |
| L34-012 | tr "martwi się, czy będzie dość krzeseł" | "dba o to, żeby krzeseł starczyło" | `preoccuparsi di + inf` here means "take care that" |
| L34-019 | hint "Czym kończy się praca..." | "Czytaj razem *tesi* i *in più*." | clumsy hint (DIFF) |
| L34-024 | contrast `ho paura per mio fratello` | `ha paura per il fratello` | neutral learner |
| L34-043 | `...feste di compleanno.` | `...: è così che paga l'affitto.` | `si occupa di` also fitted; continuation excludes it |
| L34-044 | hint named "źródła utrzymania" | "Spójrz na *di quello* po słowie *e*." | hint named the category (DIFF) |
| L34-045 | `Paolo ___ 900 euro`, variant `vive di` | `Paolo ___ i 900 euro al mese della sua pensione`, no variant | decision: cut variant; with `i 900 euro` only `con` is natural |
| L34-047 | hint "Czyje są obrazy..." (no evidence) | "Porównaj przyimek po *vive*..." | meaningless hint (DIFF) |
| L34-054 | 5 variants | + `Sì, ...` forms | complete |
| L34-059 | variants none | `ridete di`, `ridi di` | imperative plural / statement fit |
| L34-065 | PI `deve ___` with options as infinitives (distractors impossible after `deve`) | `Gianni ___ sport...`, options `fa a meno di / ha voglia di / ha bisogno di` | Q3 filler distractors (DIFF) |
| explain | `Błąd brzmi *ho bisogno aiuto*` | wording without wrong sentence | no wrong forms in learning text |
| drip -004 | variants `fuori di città`, `fuori da città` | removed | not standard Italian |

## Decisions
- `fare senza` kept as a variant (GF 067-069, PC, PF); natural Italian. Added a note to GROUND_TRUTH v.fare.a.meno (GT_pairs.tsv and inventory/GROUND_TRUTH.tsv).
- `preoccuparsi per` kept as variant (GROUND_TRUTH) in finite-noun items; the infinitive item allows only `di`.
- PI options stay L34-only (L33 not written). Weak distractors remain in 057, 049 (mild).

## Unsure
- FX 063 uses `su` for Polish `z`; the real Polish error is `con`, avoided because `ridere con` is correct with another meaning.
- 029 and 036 accept other aspect forms (`ancora`, `ha avuto`) by author choice; fine.
- Hint openings: max 2 per opening, ok.
