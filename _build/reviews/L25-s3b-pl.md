# L25 s3b: Polish editor pass

Date 2026-11-30. Checked: 56 scored+IC lexical items (tr, hint, expl, prompt, contrast), rule card, explanation, 10 drip items. `l1_contrast` is empty everywhere (nothing to fix). Rule card and explanation: natural, no change needed.

| id | what | before | after |
|---|---|---|---|
| L25-004 | hint | Co sugeruje *quasi ogni mattina*? | Zastanów się, co robi słowo *quasi* przed *ogni mattina*. |
| L25-005 | hint | Co oznacza *quasi mai*? | Zastanów się nad końcem zdania: *quasi mai dopo*. |
| L25-011 | hint | Porównaj *il mese scorso* i *domani*. | Zestaw *il mese scorso* z *domani*. |
| L25-012 | hint | Co sugeruje *la stessa*? | Zwróć uwagę na *la stessa* i na *ha spiegato tutto*. |
| L25-014 | hint | Porównaj *nuovo* z pierwszą linią. | Przeczytaj zdanie jeszcze raz, razem z pierwszą linią. |
| L25-018 | hint | Zwróć uwagę na *senza ombrello* i *ma*. | Zestaw *senza ombrello* z końcem zdania. |
| L25-018 | expl | Brak parasola, ale bez skutków → *per fortuna*: *per fortuna non piove*. | Brak parasola, ale deszczu nie ma → *per fortuna*: *per fortuna non piove*. |
| L25-019 | tr | Test był trudny, ale na szczęście Giulia uczyła się wystarczająco. | Test był trudny, ale na szczęście Giulia nauczyła się wystarczająco dużo. |
| L25-023 | hint | Spójrz na *non aveva programmato niente*. | Zastanów się, co Giulia zaplanowała. |
| L25-025 | hint | Spójrz na *mentre cercava un'altra cosa*. | Czego Elena właściwie szukała? |
| L25-026 | hint | Spójrz na *senza guardare la mappa*. | Zastanów się nad słowami *senza guardare la mappa*. |
| L25-028 | hint | Porównaj zdanie z pierwszą linią słowo po słowie. | Przeczytaj na głos słowa wokół *caso*. |
| L25-032 | hint | Spójrz na *Lecce o Trieste*. | Jaką rolę pełnią *Lecce o Trieste* wobec pierwszej części zdania? |
| L25-033 | hint | Zwróć uwagę na listę po przecinku. | Jaką rolę pełni część zdania po przecinku wobec *verdure fresche*? |
| L25-035 | hint | Co stoi przed *esempio* w zdaniu, a co w pierwszej linii? | Sprawdź słowo tuż przed *esempio*. |
| L25-037 | hint | Spójrz na słowo *ma*. | Zestaw *di solito* z *quando piove*. |
| L25-039 | hint | Zwróć uwagę na *preferisce* i *ma*. | Zestaw *preferisce stare a casa* z drugą częścią zdania. |
| L25-040 | hint | Co mówi *quasi sempre*? | Zwróć uwagę na *quasi sempre* i *due giorni*. |
| L25-042 | hint | Porównaj początek zdania z pierwszą linią. | Przyjrzyj się pierwszemu słowu zdania. |
| L25-044 | hint | Spójrz na *già buio*. | Pomyśl, ile trwała rozmowa, skoro *fuori era già buio*. |
| L25-046 | hint | Spójrz na *tre anni*. | Pomyśl o słowach *tre anni di ricerche*. |
| L25-046 | tr | Do pracy dyplomowej Marta długo pracowała w bibliotece miejskiej: trzy lata badań. | Przy pisaniu pracy dyplomowej Marta długo pracowała w bibliotece miejskiej: trzy lata badań. |
| L25-047 | tr | Po meczu Marco długo spał: był skrajnie zmęczony. | Po meczu Marco długo spał: był wyczerpany. |
| L25-048 | tr | Długo czekałem. | Czekanie trwało długo. |
| L25-049 | hint | Porównaj *studiato lungo* z pierwszą linią. | Przyjrzyj się słowom po *studiato*. |
| L25-051 | hint | Porównaj *alle nove* i *le dieci*. | Zwróć uwagę na dwie godziny w zdaniu. |
| L25-053 | hint | Spójrz na *per la nebbia*. | Zwróć uwagę na *per la nebbia*. |
| L25-054 | hint | Spójrz na *le due di notte*. | Która była godzina, gdy Marta wróciła? |
| L25-056 | hint | Porównaj *sono ritardo* z pierwszą linią. | Przeczytaj *sono ritardo* na głos i porównaj z pierwszą linią. |
| D-loc.a.causa.di-007 | hint | Spójrz na słowo po luce. | Sprawdź rodzaj rzeczownika *neve*. |

Summary: 30 strings changed in 28 items (26 hints, 3 `tr`, 1 `expl`) of ~66 Polish-bearing strings groups checked; main reasons: one hint formula repeated ("Spójrz na", "Porównaj", "Co sugeruje/mówi") and category hints ("lista", "rodzaj"); gendered `tr` (048 "czekałem"); stiff `tr` (019, 046, 047).

## Italian / content issues for the Italian reviewer (not changed)
- D-009 PF: the scene is the learner's own child ("twojego syna") and the model answer is `Mio figlio è a casa…`. Needs an Italian change (e.g. `Marco è a casa a causa dell'influenza`) plus a neutral Polish scene; Polish left as is because the two must change together.
- L25-055 model `Sono in ritardo perché il treno è in ritardo` repeats *in ritardo* twice; `…perché il treno è fermo` is more natural (but variant already exists).
- L25-007 etc. FX: fine.
