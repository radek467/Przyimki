# L17 s3b: Polish editor pass

Files: banks/grammar/L17.jsonl, banks/rules/L17.json, banks/explain/L17.json, banks/drip/loc.dentro.jsonl. Read: BRIEF_pl_editor, STYLE_PL, DIFFICULTY, both L17-s3b reviews.

## Summary
- Checked: 62 items (54 grammar + 8 drip), every `tr`, `hint`, `expl`, `l1_contrast`, PS/PF/SI prompts, rule card (3 paragraphs + contrast), explanation (5 sections).
- Changed: 40 of 62 items (65%); 45 strings in items (hint 36, tr 2, expl 2, l1_contrast 6 ... see table) + 3 strings in the rule card + 3 in the explanation.
- Categories: (1) hints that named a category or were either/or / yes/no (Q2): 010, 018, 005, 006, 035, 043, 052, 053, 024-026, drip 005; (2) one formula repeated ("Spójrz na czasownik...", "Co stoi po luce?", "Sprawdź słowo po...") varied; (3) hint "ta kobieta" (007) and "skąd i dokąd" (008) leaking; (4) l1_contrast repeated verbatim on 001/004/008/015 and 028/032/036/044, now one per item; (5) tr: 022 unnatural "idzie się pieszo", 041 tr of the wrong sentence; (6) expl 031 muddled, 010 wording; (7) explanation: unclear sentence about *attraverso* as verb, "rzeczownik z rodzajnikiem" vs *attraverso Verona*; rule card: sentences over 20 words split.
- No change to Italian. Checks: check_bank 0, check_style 0, check_difficulty 0/0 on all four files.

## Italian issues (not changed)
- 007 `sono stanca ... tornata` + tr "zmęczona/wróciłam": fixes the learner as a woman (STYLE_PL §2, neutrality). Suggest a neutral subject (e.g. *Luca è appena tornato dall'ufficio...* or a non-gendered frame).
- 008 `Mio marito ... un regalo per me` + tr "Mój mąż": fixes the learner's family and gender. Suggest *Il mio collega* or a named person (*Paolo è appena tornato da Bologna con un regalo per Marta.*).
- 013 PS prompt names *Giulia* (neutral, ok). No other Italian errors found.

## Changed strings (id | field | before | after)
| id | field | before | after |
|---|---|---|---|
| L17-001 | hint | Spójrz na czasownik po *il formaggio … al mercato*: *è*. | Co mówi czasownik *è* o tym serze? |
| L17-002 | hint | Spójrz na czasownik *viene*: co robi pociąg? | Zwróć uwagę na *viene* i *arriva alle otto*. |
| L17-003 | hint | Spójrz na czasownik *esco*, a potem na rodzaj słowa *supermercato*. | Zwróć uwagę na *esco* i na słowo po luce. |
| L17-004 | l1_contrast | Po polsku „jestem z Rzymu” i „wracam z Rzymu” mają to samo „z”, po włosku *sono di Roma*, ale *torno da Roma*. | „Jest z Faenzy” i „wraca z Faenzy” brzmią po polsku tak samo, a po włosku to dwa różne przyimki. |
| L17-005 | hint | Spójrz na czasownik, a potem na to, jakim miejscem jest *Toscana*. | Zwróć uwagę na *viene* i na końcówkę słowa *Toscana*. |
| L17-006 | hint | Spójrz na czasownik i na to, jakim miejscem jest *Londra*. | Spójrz na *viene* i na słowo po luce. |
| L17-007 | hint | Co ta kobieta robi zaraz po powrocie? | Spójrz na *tornata* i na pierwszą literę słowa po luce. |
| L17-008 | hint | Spójrz na czasownik *tornare*: skąd i dokąd? | Przymierz do *è tornato* po kolei przyimki, które znasz. |
| L17-008 | l1_contrast | Po polsku „jestem z Rzymu” i „wracam z Rzymu” mają to samo „z”, po włosku *sono di Roma*, ale *torno da Roma*. | Polskie „z” pasuje i do pochodzenia, i do powrotu, ale *tornare* bierze tylko *da*. |
| L17-010 | expl | *Da* jest dobre, ale region ma rodzajnik jak kraj (L14), więc *dalla Lombardia*. | Przyimek *da* jest dobry, ale region ma rodzajnik jak kraj (L14), więc *dalla Lombardia*. |
| L17-010 | hint | Jakim miejscem jest *Lombardia*? | Zwróć uwagę na końcówkę słowa *Lombardia* i na to, co stoi przed nim. |
| L17-014 | hint | Spójrz na czasownik *arrivare*. | Co mówi czasownik *arrivare* o drodze pociągu? |
| L17-015 | l1_contrast | Po polsku „jestem z Rzymu” i „wracam z Rzymu” mają to samo „z”, po włosku *sono di Roma*, ale *torno da Roma*. | „Jest z Turynu” może po polsku znaczyć też „jedzie z Turynu”, ale *è di Torino* mówi tylko o pochodzeniu. |
| L17-017 | hint | Spójrz na rodzaj słowa *fermata*. | Sprawdź słowo *fermata* po luce. |
| L17-018 | hint | Jakim miejscem jest *Polonia*? | Zwróć uwagę na to, jak zapisano *Italia* na końcu trasy. |
| L17-019 | hint | Co stoi na drugim końcu trasy i jaki ma rodzajnik? | Zwróć uwagę na początek zdania i na słowo *museo*. |
| L17-021 | hint | Spójrz na początek trasy: *dal centro*. | Sprawdź pierwszą literę słowa *ospedale*. |
| L17-022 | hint | Sprawdź drugi koniec trasy. | Sprawdź słowo *mercato* po *a*. |
| L17-022 | tr | Z centrum na targ idzie się pieszo pięć minut. | Z centrum na targ dojdzie się pieszo w pięć minut. |
| L17-024 | hint | W każdym zdaniu sprawdź, które miasto jest początkiem, a które końcem. | Spójrz na czasowniki *parte* i *arriva* w obu zdaniach. |
| L17-025 | hint | Co stoi przed początkiem trasy, a co przed jej końcem? | Zacznij od czasu (*venti minuti*), potem dodaj trasę. |
| L17-026 | hint | Co stoi przed początkiem drogi, a co przed jej końcem? | Zacznij od czasownika z nawiasu, potem dodaj oba miasta. |
| L17-029 | hint | Spójrz na czasownik *ci fermiamo* i na to, co robimy w Pizie. | Co robimy w Pizie? Sprawdź czasownik *ci fermiamo*. |
| L17-030 | hint | Spójrz na czasownik *passiamo* i na to, co stoi po luce. | Zwróć uwagę na czasownik *passiamo* i na słowo po luce. |
| L17-031 | expl | Miejsce po drodze → *per*, a kraj ma rodzajnik (L14), więc *per la Svizzera*. Samo *attraverso* bez rodzajnika jest błędem (*attraverso la Svizzera*). | Miejsce po drodze → *per*, a kraj ma rodzajnik (L14), więc *per la Svizzera*. Bez rodzajnika zdanie byłoby błędne. |
| L17-032 | hint | Spójrz, co stoi po *passo*. | Przyjrzyj się słowu po *passo*. |
| L17-032 | l1_contrast | Po polsku „przez Florencję” i „przez park” to to samo „przez”, po włosku *per Firenze*, ale *attraverso il parco*. | Polskie „przez” podsuwa *per* wszędzie, a „wpaść do Marka” to po włosku *passare da Marco*. |
| L17-035 | hint | Którędy jedzie autobus? | Zacznij od słowa *autobus*, potem dodaj czasownik z nawiasu. |
| L17-036 | l1_contrast | Po polsku „przez Florencję” i „przez park” to to samo „przez”, po włosku *per Firenze*, ale *attraverso il parco*. | *Per* ma dwa znaczenia: *passo per Firenze* (po drodze) i *parto per Firenze* (cel). |
| L17-041 | hint | Sprawdź słowo po *attraverso*. | Przyjrzyj się grupie *attraverso parco*. |
| L17-041 | tr | Idziemy przez park, żeby dotrzeć szybciej. | Przechodzimy przez park, żeby dotrzeć szybciej. |
| L17-043 | hint | Pomyśl, którędy idziesz względem parku. | Zbuduj zdanie: czasownik z nawiasu, potem trasa przez park. |
| L17-044 | l1_contrast | Po polsku „przez Florencję” i „przez park” to to samo „przez”, po włosku *per Firenze*, ale *attraverso il parco*. | Polskie „przez plac” to po włosku *attraverso la piazza*, bez *per*. |
| L17-045 | hint | Którędy idzie spacer między dwoma mostami? Potem sprawdź rodzajnik. | Spójrz na *dal ponte vecchio al ponte nuovo* i na formę po luce. |
| L17-048 | hint | Gdzie rosną drzewa, pod którymi idziecie? Potem sprawdź formę. | Spójrz na *sotto gli alberi della riva*. |
| L17-049 | hint | Spójrz na *per due chilometri*, potem sprawdź formę. | Co mówi *per due chilometri* o trasie? |
| L17-050 | hint | Sprawdź słowo po *lungo*. | Przyjrzyj się grupie *lungo del lago*. |
| L17-052 | hint | Którędy idziesz względem morza? | Zacznij od czasownika z nawiasu i dodaj morze z rodzajnikiem. |
| L17-053 | hint | W którym zdaniu wchodzisz do parku? | Porównaj *esco in via Verdi, dall'altra parte* z *senza entrare*. |
| L17-054 | hint | Spójrz na słowo przed *il fiume*. | Zwróć uwagę na pierwszy wyraz po *Andiamo*. |
| D-loc.dentro-002 | hint | Co stoi po luce? | Zwróć uwagę na *la borsa* po luce. |
| D-loc.dentro-003 | hint | Co stoi po luce? | Przeczytaj głośno *lo sento ___ me* i posłuchaj, jak to brzmi. |
| D-loc.dentro-004 | hint | Co stoi w nawiasie? | Zacznij od *dentro*, potem dodaj słowo z nawiasu z rodzajnikiem. |
| D-loc.dentro-005 | hint | Co stoi w nawiasie? | Przypomnij sobie, jak po włosku brzmi „ja” po przyimku. |
| D-loc.dentro-007 | hint | Co stoi po luce? | Spójrz na *sé* tuż po luce. |
| rule[0] | rule | `...stoi *da*: *torno da Roma*, a kraj i region dostają rodzajnik: ...` | split into two sentences |
| rule[1] | rule | `...też *da*), ale postój to ...` (one 45-word sentence) | `...też *da*). Postój to jednak ...` |
| rule[2] | rule | `z rodzajnikiem tam, gdzie go zwykle ma` | `z rodzajnikiem, jeśli go ma` |
| explain/O co chodzi | p | `o trasie, czy o drodze po niej` | `o całej trasie, czy o przejściu przez jakieś miejsce` |
| explain/Jak to jest po polsku | p | `Bywa też odwrotnie: ... bo tu *attraverso* to czasownik *attraversare*.` | `Bywa też odwrotnie: polski ma przyimek, a włoski nie. ... *attraverso* jest tu formą czasownika *attraversare*.` |
| explain/Zasada | p | `po obu od razu stoi rzeczownik z rodzajnikiem: *lungo la spiaggia*.` | `..., z rodzajnikiem, jeśli go ma: *lungo la spiaggia*, *attraverso Verona*.` |

Rule contrast ("z" -> di/da, "przez" -> per/attraverso/Ø) and examples checked: not trivial, no change.
