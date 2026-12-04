# L31 Polish edit

Checked: 69 lexical + 10 drip items, rule card, explanation (all Polish fields).

| id | what | before | after |
|---|---|---|---|
| L31-003 | hint | Zwróć uwagę na czas czasownika w zdaniu. | Co mówi słowo *ieri*? |
| L31-005 | hint | Jakiego rodzaju jest słowo *vicino*? | Dopasuj lukę do słowa *vicino*. |
| L31-006 | l1_contrast | Po polsku „dzwonić do Marty” prosi o „do”, a po włosku *chiamare* go nie ma. | Po polsku „dzwonić do Marty” ma „do”, a po włosku *chiamare* nie ma przyimka. |
| L31-007 | hint | Przyjrzyj się liczbie rzeczownika *clienti*. | Co mówi końcówka słowa *clienti*? |
| L31-014 | hint | Przyjrzyj się słowu *messaggi*. | Wszystko zależy od słowa *messaggi*. |
| L31-019 | hint | Spójrz na rzeczownik na końcu zdania. | Znajdź w zdaniu to, co Sara wysyła. |
| L31-020 | hint | Zwróć uwagę na *una cartolina da ogni città*. | Co Paolo wysyła z każdego miasta? |
| L31-022 | hint | Spójrz na początek słowa *zii*. | O formie decyduje słowo *zii*. |
| L31-023 | expl | *Scrivere per* gazetę znaczy być jej autorem (dopuszczalne też *su*), a *scrivere a* to pisać do osoby. | Pisanie dla gazety → *per* (też *su*): *scrive per un giornale*. *Scrivere a* to pisanie do osoby. |
| L31-029 | hint | Przeczytaj zdanie od *voglio dire* do *nessuno*. | Weź pod uwagę *nessuno* po luce. |
| L31-030 | hint | Przyjrzyj się rzeczownikowi *genitori*. | Czego wymaga słowo *genitori*? |
| L31-037 | hint | Przyjrzyj się rodzajowi słowa *signora*. | Zobacz, jak kończy się *signora*. |
| L31-038 | expl | Źródło rzeczy to *da* (*da Luca*). *A* oznaczałoby odbiorcę, a Luca jest dającym. | Źródło rzeczy to *da*: *da Luca*. *A* oznaczałoby odbiorcę, a Luca jest tym, kto dał. |
| L31-041 | hint | Zwróć uwagę na okazję w pierwszej części zdania. | Co mówi *per il compleanno* o czynności? |
| L31-042 | hint | Porównaj liczbę podmiotu z końcówkami czasowników. | Końcówka czasownika musi pasować do podmiotu *i colleghi*. |
| L31-044 | hint | Zwróć uwagę na rodzaj słowa *direttore*. | Po luce stoi *direttore* i to ono decyduje. |
| L31-045 | hint | Co robi *Chiara* w tym pytaniu? | Czytaj pytanie od *regalo* do przecinka. |
| L31-046 | hint | Jaki czasownik rządzi słowem *Marta* w tym zdaniu? | Sprawdź, co stoi przed luką. |
| L31-046 | l1_contrast | Po polsku „dla Marty”; kusi *a*, ale bez czasownika stoi *per*. | (empty) |
| L31-054 | l1_contrast | Po polsku „ty lubisz” nie ma przyimka; po włosku osoba po *piacere* zawsze ma *a*. | Po polsku „tobie” to sam celownik, bez przyimka; po włosku zaimek po *piacere* też potrzebuje *a*. |
| L31-058 | hint | Sprawdź liczbę podmiotu *le due sorelle*. | Podmiotem są *le due sorelle*: dopasuj do niego końcówkę. |
| L31-061 | hint | Przyjrzyj się rodzajowi słowa *madre*. | Weź pod uwagę słowo *madre*. |
| L31-064 | expl | Brakuje kogoś komuś, czyli ktoś za kimś tęskni → *mancare a*: *manca a Sara*. | Tęskniąca osoba stoi po *a*, a ten, za kim tęskni, jest podmiotem: *la famiglia manca a Sara*. |
| L31-065 | hint | Sprawdź liczbę podmiotu *i colleghi*. | Znajdź w zdaniu podmiot czasownika. |
| L31-067 | hint | Czyj jest podmiot przy *mancano*? Czytaj od końca. | Porównaj *i vecchi vicini* z *Chiara*. |
| L31-068 | hint | Przyjrzyj się liczbie słowa *ragazzi*. | Co podpowiada końcówka *ragazzi*? |
| L31-068 | tr | Chłopaki, którzy spędzają zimę w mieście, tęsknią za morzem. | Chłopcy, którzy spędzają zimę w mieście, tęsknią za morzem. |
| D-loc.sotto-003 | hint | Przyjrzyj się słowu *me*. | Przeczytaj, co następuje po luce. |
| D-loc.sotto-007 | hint | Przyjrzyj się słowu *noi*. | Zajrzyj do słowa *noi*. |
| L31.json | text | Po polsku ta sama osoba występuje w trzech postaciach. | Po polsku tę samą osobę wyrażasz na trzy sposoby. |
| L31.json | text | Przy „dzwonić” i „pisać” słyszysz „do”, a przy „odpowiadać” „na pytanie”. | Przy „dzwonić” i „pisać” mówisz „do”, a przy „odpowiadać” – „na pytanie”. |
| L31.json | text | Krótkie formy *mi*, *ti*, *gli*, *le* same zastępują *a*: *gli dico*. | Krótkie formy *mi*, *ti*, *gli*, *le* zawierają już *a*: *gli dico*. |
| L31.json | text | *Assomigliare a* ma równorzędny czasownik *somigliare a*. | Równie dobrze możesz użyć czasownika *somigliare a*. |

Hints: openings varied (Przyjrzyj się 7 to 0; Zwróć uwagę 5 to 1); hints that named category (rodzaj/liczba) replaced by word pointers; 046 l1_contrast emptied (not a real Polish trap).

## Italian issues (not changed)
- Explanation Pułapki uses clitics mi/ti/gli/le (gli dico) not taught before L31 (Q6b); consider dropping.
- L31-047: PF cue says "da jej" (Polish), so *dà* is a natural answer; check that variants accept *dà* or reword the situation.
- L31-023: *su* accepted but not in GROUND_TRUTH variants (as in L31-it.md).
- IC L31-018 contrast says *scrivere per* = write in someone's name or for a paper; explanation says only author of a newspaper: align.

Second pass (check_bank 2-sentence limit): L31-023 expl now "Pisanie dla gazety to *per* (też *su*), jak w *scrive per un giornale*. Pisanie do osoby to *scrivere a*."; L31-038 expl now "Źródło rzeczy to *da*, jak w *da Luca*. *A* oznaczałoby odbiorcę, a Luca rzecz dał." (supersede rows above).
