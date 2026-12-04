# Polish edit + difficulty pass: L05 (grammar, rules, explain)

Editor: Polish editor (BRIEF_pl_editor, STYLE_PL, DIFFICULTY Q2/Q9/Q12). Italian, `answer`, `variants`, `options`, `type`, `target` untouched.

Strings checked: about 270 (60 items x expl/hint/l1_contrast/tr = 240, 9 PS situations, rule card 3 + 4 examples + contrast, explain 7 paragraphs + 6 examples).
Strings changed: 32 (about 12 %): hints 22, PS situations 2, expl 2, l1_contrast 2, tr 2, rule card 2, explain 1.
Checks: check_style 0 hits, check_bank 0 errors, check_difficulty 0 errors / 0 warnings (one D-HINT warning on L05-014 fixed).

## Typical before -> after
| where | before | after | why |
|---|---|---|---|
| L05-033 GF hint | Herbata jest w filiżance czy dodana do czegoś? | Spójrz na słowo przed luką: *tazza*. | Q2: named the category (content → *di*) |
| L05-035 SF hint | Woda jest dodatkiem czy zawartością? | Po polsku „butelka z wodą”. Czy polskie „z” musi tu dać *con*? | Q2, points to the calque |
| L05-043 MC hint | To cena czy środek płatności? | Przed luką stoi kwota, po luce kupiona rzecz. | Q2 |
| L05-039 GF hint | Chodzi o okres czy o warunki? | Co *piove da stamattina* mówi o słowie *tempo*? | Q2, points to evidence |
| L05-023 PS hint | Który z rzeczowników to narzędzie? | Które słowo stoi w narzędniku? | Q2 |
| L05-014 PS hint | Idziesz do niej czy razem z nią? | Kto pójdzie do teatru? | Q2 (checker D-HINT on the interim version) |
| L05-044 hint, L05-043/004 l1 | „zapłaciłem za rachunek”, „napisałem do Giulii” | „zapłacić za rachunek”, „pisać do kogoś” | gender-marked Polish in learner-facing text |
| L05-010 tr | Czy wczoraj wieczorem zostawiłam u ciebie parasol? | Czy wczoraj wieczorem nie został u ciebie mój parasol? | narrator gender not forced by Italian |
| L05-015 PS | Zapraszasz znajomych na sobotnią kolację do siebie. Zaproponuj to. | Chcesz zaprosić znajomych do siebie na sobotnią kolację. Zapytaj, czy przyjdą. | vague task |
| L05-052 PS | Powiedz, że Giulia bardzo ci pomogła i projekt jest skończony dzięki jej pomocy. | Powiedz mu, że Giulia bardzo pomogła ci go skończyć. | passive, repetition |
| rule card 3 | Polski narzędnik bez przyimka (*nożem*, *kartą*) daje *con* | („nożem”, „kartą”) zwykle oznacza *con* ... two sentences | Polish in Italian italics; one idea per sentence |
| L05-030 expl | Zdanie jest poprawne → *di fretta* ... | Zdanie jest poprawne: ..., a *con* stoi przed *calma*. | arrow misuse; check_bank sentence count |

## Open points
- Many `tr` keep a gendered first-person narrator where the Italian does not force it (L05-004, 011, 017, 019, 025, 027, 030, 034, 035, 044, 047, 048, 050, 052, 053, 054): Polish past tense always marks gender and a neutral rewrite would be unnatural. Genders are mixed across the lesson. Narrators are not the learner; kept.
- L05-056 tr „Czym otworzyłeś butelkę?” and L05-057/058 address a character, not the learner; *hai aperto* has no gender in Italian. Kept masculine.
- L05-052: the situation no longer contains „dzięki”, which tempted *grazie a*; the variants accept *grazie a Giulia* anyway.
- Many items have an empty `l1_contrast`; not added (outside the Polish-editor brief).
- No Italian errors noticed.
