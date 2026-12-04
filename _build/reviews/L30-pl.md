# L30 Polish editor log (2026-11-30)

Checked: 56 lexical items + loc.fino.a (10) + rule card + explanation (~66 items, ~300 Polish strings).

| id | what | before | after |
|---|---|---|---|
| L30-002 | hint | Spójrz na wyrażenie *è in ritardo*. | Co mówi wyrażenie *è in ritardo*? |
| L30-004 | hint | Co dzieje się między *aspetta* a *il taxi*? | Zobacz, jak *aspetta* łączy się z *il taxi*. |
| L30-007 | hint | Porównaj miejsce po czasowniku z pierwszą linią. | Zerknij na słowo po *aspetto* i zestaw je z pierwszą linią. |
| L30-009 | hint | Zastanów się nad początkiem zdania: *prima di firmare*. | Sens zdania wyznacza początek: *prima di firmare*. |
| L30-009 | expl | Czyta i sprawdza umowę przed podpisem → *guarda il contratto*. | Przed podpisem umowę się przegląda → *guarda il contratto*. |
| L30-009 | tr | Przed podpisaniem Giulia uważnie ogląda umowę. | Przed podpisaniem Giulia uważnie przegląda umowę. |
| L30-009 | prompt | Prima di firmare, Giulia ___ il contratto con attenzione. (ogląda) | Prima di firmare, Giulia ___ il contratto con attenzione. (przegląda) |
| L30-011 | hint | Czy między *guardano* a *il mare* coś stoi w tym zdaniu? | Zajrzyj do słów tuż po *guardano*. |
| L30-012 | hint | Zwróć uwagę na rodzajnik i rzeczownik *occhi*. | Przeczytaj lukę razem z rzeczownikiem *occhi*. |
| L30-012 | expl | Wyrażenie stałe: *guardare qualcuno negli occhi*, bo *in* + *gli* = *negli*. | Stałe wyrażenie: *guardare qualcuno negli occhi*, bo *in* + *gli* = *negli*. |
| L30-014 | hint | Przyjrzyj się słowu po *guarda* w obu liniach. | Sprawdź słowo po *guarda* w obu liniach. |
| L30-016 | hint | Spójrz na wyrażenie *con la carta di credito*. | Co mówi wyrażenie *con la carta di credito*? |
| L30-016 | expl | Kartą płaci się rachunek → *paga il conto*. | Rachunek to rzecz, a po *pagare* rzecz stoi wprost → *paga il conto*. |
| L30-018 | hint | Co łączy *pago* i *la cena*? | Tuż po luce stoi *la cena*. |
| L30-019 | hint | Co mówi rzeczownik *euro* przed luką? | Słowo *euro* tuż przed luką. |
| L30-021 | hint | Porównaj, co stoi po *pagato*, z pierwszą linią. | Zestaw słowo po *pagato* z pierwszą linią. |
| L30-023 | hint | Czego dotyczy prośba w zdaniu *non capisco la domanda*? | Co mówi początek zdania: *non capisco*? |
| L30-025 | hint | Co stoi między *chiedere* a *un'informazione*? | Przeczytaj razem *chiedere* i *un'informazione*. |
| L30-026 | hint | Kto jest odbiorcą pytania: *una signora*? | Przeczytaj głośno *la strada ___ una signora*. |
| L30-029 | hint | Co sugeruje cytat z *grazie*? | Przyjrzyj się cytatowi po dwukropku: *siete stati gentili*. |
| L30-031 | hint | Zastanów się, co stoi między czasownikiem a rzeczownikiem *signora*. | Przyjrzyj się miejscu tuż przed *la signora*. |
| L30-033 | expl | Przed bezokolicznikiem dziękujesz też przez *di*: *ringrazio Elena di aver risposto*. | Przed bezokolicznikiem po *ringraziare* stoi *di*: *ringrazio Elena di aver risposto*. |
| L30-037 | expl | Ślub w kościele → *sposa Paolo*. | Ślub to *sposare*, a osoba stoi bez przyimka → *sposa Paolo*. |
| L30-039 | hint | Zobacz, co łączy *sposa* z *Elena*. | Zerknij na miejsce między *sposa* a *Elena*. |
| L30-039 | tr | Luca żeni się z Eleną we wrześniu w kościele w wiosce. | Luca żeni się z Eleną we wrześniu w wiejskim kościele. |
| L30-040 | tr | Giulia wyszła za Paola w Neapolu, przy wielu przyjaciołach. | Giulia wyszła za Paola w Neapolu, w obecności wielu przyjaciół. |
| L30-042 | hint | Porównaj słowo po *sposa* w obu liniach. | Zestaw drugą linię z pierwszą: słowo po *sposa*. |
| L30-044 | hint | Spójrz na wyrażenie *due sere alla settimana*. | Znaczenie podpowiada wyrażenie *due sere alla settimana*. |
| L30-046 | hint | Co stoi między *frequenta* a *il liceo*? | Sprawdź, co występuje po *frequenta*. |
| L30-051 | hint | Spójrz na wyrażenie *con la funivia*. | Pomyśl o wyrażeniach *con la funivia* i *in venti minuti*. |
| L30-053 | hint | Przeczytaj *raggiungiamo ... il lago* bez luki. | Sprawdź, co łączy *raggiungiamo* z *il lago*. |
| L30-054 | hint | Jaki czasownik opisuje ruch pociągu? | Zwróć uwagę na czasownik *arriva*. |
| D-loc.fino.a-008 | hint | Zwróć uwagę na słowa *non prima*. | Zestaw *stasera esco* z *non prima*. |
| explain | Zasada p1 | Rzecz lub osoba, na którą czekasz, którą oglądasz, o którą prosisz albo którą bierzesz za żonę czy męża, stoi bez przyimka: *pago la cena*, *chiedo un caffè*, *ringrazio il cameriere*. | Czekasz na kogoś, oglądasz coś, prosisz o coś, dziękujesz komuś: po włosku dopełnienie stoi wprost po czasowniku, bez przyimka. Na przykład *pago la cena*, *chiedo un caffè*, *ringrazio il cameriere*. |

Rule card: unchanged (checked).

## Italian issues (not changed)
- Explanation example *Raggiungiamo il lago a piedi* duplicates the correct sentences of L30-053/056 (D-COPY); replace with another noun, e.g. *il paese*.
- L30-021 FX: `pagato per il taxi` marked wrong; GROUND_TRUTH allows `pagare per`; kept (see Italian review doubt).
- L30-040 tests *a* + city, not the verb (boundary item, known).
- L30-009: *guardare il contratto* is acceptable but *leggere* would be more natural; cue now "przegląda".
