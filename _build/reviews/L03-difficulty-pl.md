# Polish edit + difficulty pass: L03 (grammar, rules, explain)

Editor: Polish editor (BRIEF_pl_editor, STYLE_PL, DIFFICULTY Q2/Q9/Q12). Italian, `answer`, `variants`, `options`, `type`, `target` untouched.

## Progress
- Started 2026-11-20.
- Rule card and explanation edited (rule 1 wording, 2 example glosses, 3 explanation paragraphs).
- Batch 1 (L03-001..015): 7 items edited; 005 SI question and options rewritten (minimal pair *wraca do / z Paryża*), hint no longer restates the answer; 008, 012 hints named the category → evidence pointers. Applied.
- Batch 2 (L03-016..032): 12 items edited; telegram situations 021, 029 rewritten as scenes (no gendered past); hints 016, 017, 029, 030, 031 named the category (daje/odwiedza, stan/zdarzenie, chwila/trwa) → pointers to the verb; empty l1_contrast filled. Applied.
- Batch 3 (L03-033..058): 21 items edited; hints 034, 037, 042, 043, 048, 049, 052, 057 named the category (chwila/trwa, okres życia/liczba lat, miasto rodzinne/miejsce) → pointers to verb, tense or words in the sentence; calqued „Jako mały mój brat…” tr smoothed; empty l1_contrast filled. Applied.
- Gender check of `tr`: 017 („nie przeczytałeś go?”) and 054 („Komu wysłałeś…”) addressed an unknown „ty” with a masculine form → rephrased without gender. 058 keeps „byłaś” (Italian *sei stata*, Laura). 011 expl merged to one sentence (check_bank GRM-11).
- Checks: check_style 0 hits, check_bank 0 errors, check_difficulty 0 errors / 0 warnings.

## Summary
- Strings checked: 273 (bank 251: expl, hint, l1_contrast, tr × 58, 11 PS situations, 4 SI questions + option sets; rule card 8; explanation 14 paragraphs).
- Strings changed: 71 (26 %).
- `DIFF` findings: 15 hints named the category that maps to the answer (check_difficulty's word list did not catch them: „stan czy zdarzenie”, „jedna chwila czy trwa”, „okres życia czy liczba lat”, „daje czy odwiedza”) – all rewritten as pointers to the verb, the tense or words in the sentence.

## Before → after
| item | before | after |
|---|---|---|
| 005 SI | Dokąd Marta wieczorem przyjedzie? (do Paryża / nie do Paryża) | Co Marta robi dziś wieczorem? (wraca do Paryża / wraca z Paryża) |
| 005 hint | Paryż to punkt wyjścia czy cel? | Spójrz na przyimek przed *Parigi*. |
| 031 hint | Porównaj *è chiuso* i *ha chiuso*: stan czy zdarzenie? | Porównaj czasowniki: *è chiuso* i *ha chiuso*. |
| 049 hint | Po luce stoi okres życia czy liczba lat? | Porównaj słowa, które stoją po lukach. |
| 057 hint | Ktoś ma walizkę w ręku. Czy pytasz o miasto rodzinne, czy o miejsce, w którym był? | Spójrz na walizkę i na czasownik *tornare*. |
| 021 PS | Trzy lata temu przeprowadzka do Bolonii i mieszkasz tam do dziś. | Twoja przeprowadzka do Bolonii była trzy lata temu i nadal tam mieszkasz. |
| 050 tr | Jako mały mój brat chciał być lekarzem, a dziś jest kucharzem. | Gdy mój brat był mały, chciał zostać lekarzem, a dziś jest kucharzem. |
| 017 tr | Maila wysłałem ci wczoraj wieczorem: nie przeczytałeś go? | Maila wysłałem ci wczoraj wieczorem: nadal jest nieprzeczytany? |
| explain, Pułapki | Gdy mówisz o domu, a słowo *casa* stoi w zdaniu, wybierasz *a* … | Gdy w zdaniu stoi słowo *casa*, wybierasz *a*: *sono a casa di Paolo*. Bez słowa *casa* mówisz *sono da Paolo*. |
| rule 1 | *Da* stawiasz przy ruchu z jakiegoś miejsca … | *Da* stawiasz przed miejscem, z którego ktoś wychodzi albo przyjeżdża … |

## Open points
- Rule card has `induction: null` (no noticing questions). Not a Polish issue; flag for the lead if L03 should have GRM-03 induction like L01.
- No Italian errors noticed. Rule-card example 2 glosses *Marco* as „Marka” (Polish name), bank items use „Marca”; both are acceptable, left as is.
- check_difficulty's HINT_BAD list misses category pairs typical of *da* (stan/zdarzenie, chwila/trwa, okres życia/liczba lat); worth adding if the lead wants the checker to catch them.
