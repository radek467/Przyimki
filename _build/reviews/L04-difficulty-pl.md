# Polish edit + difficulty pass: L04 (grammar, rules, explain)

Editor: Polish editor (BRIEF_pl_editor, STYLE_PL, DIFFICULTY Q2/Q9/Q12). Italian, `answer`, `variants`, `options`, `type`, `target` untouched.

Strings checked: about 260 (58 items x expl/hint/l1_contrast/tr = 232, 8 PS situations, rule card 3 + 4 examples + contrast, explain 11 paragraphs + 5 examples).
Strings changed: 26 (about 10 %): hints 12, tr 6, PS situations 2, expl 1, l1_contrast 1, rule card 2, explain 3.
Checks: check_style 0 hits, check_bank 0 errors, check_difficulty 0 errors / 0 warnings.

## Typical before -> after
| where | before | after | why |
|---|---|---|---|
| L04-005 CT hint | Porównaj nazwy po luce: która oznacza kraj, a która miasto? | Czym różnią się *Svizzera* i *Ginevra*? | Q2: named the category that maps to the answer |
| L04-044 GF hint | Czy chodzi o język rozmowy, czy o przedmiot, którego ona uczy? | Spójrz na słowo przed luką: *insegnante*. | Q2 |
| L04-046 MC hint | Kuchnia to temat książki czy język? | Co mówi *cucina* o tej książce? | Q2: question answered itself |
| L04-024 PS hint | Metro to pojazd, a chodzenie pieszo ma stałe wyrażenie. | Dwa sposoby dojazdu, dwa różne przyimki. | Q2 |
| L04-038 MC hint | Czy chodzi o czas potrzebny na całą trasę, czy o coś, co trwa do dziś? | Pociąg kończy trasę w Mediolanie. Co mierzą trzy godziny? | Q2, points to evidence |
| L04-012 tr | może zostawiłem go w łazience | może został w łazience | narrator gender not forced by Italian |
| L04-041 tr | a włoskiego nauczyłem się w sześć miesięcy | a włoskiego udało mi się nauczyć w sześć miesięcy | same |
| L04-011 tr | w małej wsi (*paese*) | w małej miejscowości | meaning: *paese* is a village or small town |
| L04-035 PS | Powiedz, że ty jeździsz zawsze wiosną, bo latem jest tam za gorąco. | Odpowiedz, że zawsze jeździsz tam wiosną, bo latem jest za gorąco. | Polish word order, redundant *ty* |
| L04-042 PS | ile czasu zajmuje ci zrobienie kolacji | jak długo robisz kolację | stacked nouns |
| L04-002 l1 | Polskie „do” prowadzi do *a* | Polskie „do” kusi, żeby napisać *a* | awkward wording |
| rule card 3 | one 40-word sentence with 5 boundaries | three sentences | Q9, STYLE_PL §1 sentence length |

## Open points
- L04-051 tr: *hai finito l'università* has no gender in Italian; rendered gender-neutral as „Który rok był twoim ostatnim na studiach?”. Slightly freer than a literal translation; revert if the course prefers literal tr.
- L04-012/014/015/017 hints keep the pattern „Czy *X* należy do grupy *casa, scuola, letto*?”. It points at the decision (group membership), not the answer; kept, but it is the weakest Q2 spot of the lesson.
- L04-017 PS assumes the learner has a husband (*mio marito* is fixed in the Italian model answer). Not grammatically gender-marked; flag for the author if this matters.
- Explain example „Zaczęłam tu pracować w maju.” and rule-card narrators keep a gender (examples mix genders, STYLE_PL §2); not changed.
- L04-001: the sentence prints *in Spagna* right after the gap, which shows the contrast on screen; item design point for the author, not Polish.
- No Italian errors noticed.
