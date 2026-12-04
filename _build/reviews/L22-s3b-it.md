# L22 s3b Italian review (2026-11-30)

Checked: 51 grammar items, rule card, explanation, 9 drip loc.dopo items (8 scored). Changed: 5 grammar items (10 %), 1 drip item (variant), card + explanation (1 word each), 1 GT row + 1 cases row.
DIFF findings: 018 (not unique), 022 (inference) = 2 of 51 (4 %), under 10 %.

| id | before | after | reason |
|---|---|---|---|
| 018 | `Il bar … apre ___ sei` alle | `Il treno per Bologna parte ___ sei e dieci, quindi stasera preparo la valigia.` alle | *apre dalle sei* is natural Italian: answer not unique (DIFF/uniqueness); *parte* only takes *alle* |
| 022 | `è sveglio ___ cinque e adesso ha di nuovo sonno` | `… e adesso, dopo pranzo, non ne può più.` | closes the author's inference doubt: *dopo pranzo* excludes *alle cinque* |
| 017 | answer `dal lunedì al giovedì` | answer `da lunedì a giovedì` (old form kept as variant) + `fino a` variant | for one specific week bare *da … a …* is the natural form |
| 004, 011, 012, 013, 037 | no variant | variant `fino all'` / `fino a` / `fino alle` | *da X fino a Y* is standard, native would fill the gap so |
| 021 | variants none | variant `per le` | *dare appuntamento per le undici* is standard |
| drip 007 | no variant | variant `quella` | *dopo quella cena di ieri sera* is fine |
| rule card, explanation | *apre* listed as moment verb | *parte, arriva, chiude* / *comincia, chiude, parte* | *apre dalle* exists, so *apre* is not a clean marker (examples with *apre alle* stay correct) |
| GT | none | new row `da.a.month` (+ cases.tsv row) | see open point 1 |

## Open points of the author log
1. **Months without article (011).** Treccani *da* and *settembre* entries checked: no month example, so not confirmed by Treccani. It is standard usage (*da maggio a ottobre*; *dal maggio* is wrong). GT row added with status `variant`, source Treccani *da* and a note saying it is usage-based. Needs a corpus/Crusca check if you want `confirmed`.
2. **028 / 049 fra/tra.** Correct per GT `fra.fut.rev`, `tra.fut` (*fra due ore* = *tra due ore*), variants complete. 028 could also be filled by *entro* (different meaning, "within"); not accepted, the tr says "za dwie godziny".
3. **022.** Rewritten (above).

## Checked and left, doubts
- 010, 012, 046: written *dal 8 / dal 11* is common in print; we accept only *dall'8* (spoken form). Accepting *dal* would remove the item's point.
- 013 (mixed *da martedì al giovedì*) stays wrong per the explanation.
- drip 003, 008: *dopo lei* without *di* occurs in speech; GT `loc.dopo` says *dopo di* + pronoun (Treccani). In 008 the gap is open (Ø possible); kept, but it is the weakest drip item.
- 045 TF instruction „le dieci” sits inside *alle dieci*; fine but slightly clumsy.
- Hints on 003, 010, 012 point at the vowel of the number; acceptable under Q2 (point at a word, no conclusion), not logged as DIFF.

Checks (python -X utf8, on the 4 files): check_bank 0, check_style 0, check_lexicon 0/0, check_difficulty 0/0, check_inventory 0/0.
