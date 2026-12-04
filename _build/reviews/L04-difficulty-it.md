# L04 (in): Italian review after the difficulty rewrite

Reviewer: Italian reviewer agent (not the author), 2026-11-20.
Files: `banks/grammar/L04.jsonl` (58 items), `banks/rules/L04.json`, `banks/explain/L04.json`.
GT rows checked: in.country, in.region, in.room, in.vehicle (variant: con il treno), in.month (variant: a/di maggio),
in.season (variant: d'estate), in.within, in.lang; plus R-A (L02: a.city, a.fixed, a.age, a.ed, q.a), R-DA (L03: da.since, da.org).

Items checked: 58 (+ rule card, 5 explain sections, all examples). Changed: 3 (5.2 %). DIFF: 1 (1.7 %).

| id | before | after | reason |
|---|---|---|---|
| L04-012 | variants `[]` | variants `["nel"]` | uniqueness: *nel bagno* is also said by natives (GT in.room note); accepting it costs nothing, it is not required (Q6b) |
| L04-017 | 6 variants starting `È è in cucina…` / `È è sta…` | `È in cucina…`, `È sta…`, `È prepara…` | broken Italian in accepted answers (generator bug) |
| L04-036 | hint "Wiosna to pora roku, nie miesiąc ani dzień." | hint "Porównaj z *lunedì*: czy *primavera* też może stać bez przyimka?" | DIFF (Q2): the hint named the category that maps 1:1 to the answer |

## Author doubts, resolved
- L04-034 `d' | a`: correct variant (GT in.season). *di estate* (unelided) not added: rare, Treccani gives *d'estate*. Kept.
- L04-025 `con l' | a`: correct (GT in.vehicle variant). *va in centro* in the frame is natural and does not give the gap away (both lines share it). Kept.
- L04-019 `in` + `con la`: correct, complete (gap is before *bici*, so *in bicicletta* is not a gap answer). Kept.
- L04-021 MC (in/a/da): unique among the options; *con l'aereo* is not an option, named in expl. L04-027: variants a/di are not among the options, harmless; *in giugno* is natural. Kept.
- L04-038 *fa Roma-Milano in tre ore*: natural, unique among in/da/per. Kept.
- L04-054 *Di dove sei?*: *Da dove sei?* is a colloquial/regional calque, not standard; *Di* is the only accepted answer; taught in L01 (origin with *essere*). Kept.
- L04-058 *originari di*: correct (*essere originario di*); *da* is wrong here. Kept.

## Other checks (no change)
- Q6b: every non-*in* answer is on the card/explanation (a + city, a casa/scuola/letto, a piedi, lunedì Ø, di + subject, d'estate, a maggio, A che ora, Di dove) or from L02/L03 (a vent'anni, da + duration). No articulated forms required; *in un piccolo paese* (011) is in + indefinite article, no merger.
- GF answers: in ×3, a ×3, da ×2, di ×1, In/A ×2 → slot not predictable (Q1, Q11 quotas OK per check_difficulty).
- `tr` fields match the Italian in meaning for all 58 items (gendered Polish forms left to the Polish editor).

## Open doubts (not changed)
- L04-020 hint "Nogi to nie pojazd. Wyrażenie jest stałe." is close to naming the answer; kept because *piedi* is visible anyway.
- L04-011 *paese* → „wieś”: *paese* is also „miasteczko”; meaning acceptable.
- L04-058 confusion_set includes `TIME-PT`, which does not fit a place/origin pair (metadata only).

Checkers: check_bank 0 errors; check_style (3 files) 0 hits; check_lexicon 0 errors; check_difficulty 0 errors.
