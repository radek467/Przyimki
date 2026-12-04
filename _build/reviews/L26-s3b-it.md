# L26 s3b: Italian review

Reviewer: Italian reviewer (not the author). Files: banks/grammar/L26.jsonl, banks/rules/L26.json, banks/explain/L26.json.
Items checked: 50 scored + rule card, induction, explanation. Items changed: 5 (10 %), all variants only (no answer changed).
Checkers: check_bank 0 errors, check_style 0, check_lexicon 0/0, check_difficulty 0 (per 12/26).

| id | before | after | reason |
|---|---|---|---|
| L26-003 | variants per il, di | variants per il | *svenire di caldo* is not attested (Treccani caldo has only *dal caldo*); *per il caldo* is normal |
| L26-010, 011 | variants dalla | variants dalla, per la | *piangere per la gioia* is natural (Treccani gioia: *saltare per la gioia*) |
| L26-016 | variants without per la | + *La nonna / Mia nonna piange per la gioia.* | same |
| L26-027 | variants `per | dalla` | + `per | per la` | same |

GROUND_TRUTH.tsv: cause.di accepted_variants extended with *per la gioia* and *dal sonno* (Treccani sonno: "cadere, cascare, morire dal s. o di s."; gioia: "saltare per la gioia"); cause.da note: *svenire dal caldo / per il caldo* accepted, *di caldo* not. No new key (no checker reads variants against GT; keys stay in sync with inventory).

## Checked and confirmed
- Italian, agreement, mergers, accents: no errors. Answer uniqueness: 004/001 *con* reading is another meaning, not accepted; 044 only *da*.
- `tr` of all 50 items match the Italian. 023 "umiera z senności" is acceptable Polish.
- *di sonno / dal sonno*: confirmed (Treccani). *per il caldo*: fine; *dal caldo*: attested ("si scoppia dal caldo").

## DIFF findings: 3 of 50 (6 %), below the 10 % limit, not fixed
- 008, 033, 048 SF ok=true are easy (author's own doubt; Q4). 048 and 033 would need untaught constructions (*per colpa di*, *a causa di*) to be tempting.

## Doubts
- 012/013/029 *morire dalla fame* is colloquially heard; not accepted (standard is *di fame*, GT cause.di).
- Induction distractors "di la neve / da la neve" are unmerged forms (weak Q3); left, since the item tests the *per* decision.
