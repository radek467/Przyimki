# L26 s3b: Polish editor pass

Date 2026-11-30. Files: banks/grammar/L26.jsonl, banks/rules/L26.json, banks/explain/L26.json.
Checked: 50 `tr`, all hints, all l1_contrast, 50 expl, 12 PS/CT prompts, rule card, contrast, induction, explanation.
Changed: 53 strings (hint 28, l1_contrast 22 incl. 17 removed, tr 2, explanation 1). Items touched: 39 of 50.
Checkers: check_bank 0, check_style 0, check_difficulty 0 errors / 0 warnings.

## Main categories
- Hints that named the category (Dlaczego...?, Co spowodowało...?, Co zamknęło...?) replaced by pointers to words of the sentence; 10+ copies of "Spójrz na czasownik" varied; jargon "cue" removed from PS hints; 028 hint no longer says "rodzajnik albo jego brak" (an either/or mapping onto per / di).
- `l1_contrast` copied verbatim 4 times (z powodu deszczu; płaczę z radości; drżę z zimna; dla ciebie; służbowo) and restating the card: removed where trivial, rewritten as item-specific traps in 007, 010, 038, 042, 043.
- `tr`: 035 "Zarezerwowano" (impersonal, odd) -> "Mam zarezerwowany stolik..."; 048 "turystycznie" -> "jako turyści".
- Rule card, contrast, explanation: Polish, style and gender checked; no change except one filler opening.

## Changes
| id | what | before | after |
|---|---|---|---|
| L26-001 | hint (Q2: category / repeated formula / "cue") | Dlaczego zostajesz w domu? | Zwróć uwagę na to, co stoi po luce. |
| L26-001 | l1_contrast | Po polsku „z powodu deszczu”, po włosku *per la pioggia*: polskie „z powodu” to tu *per*. | (removed) |
| L26-002 | hint (Q2: category / repeated formula / "cue") | Co spowodowało opóźnienie? | Co mówi słowo *sciopero*? |
| L26-002 | l1_contrast | Po polsku „z powodu deszczu”, po włosku *per la pioggia*: polskie „z powodu” to tu *per*. | (removed) |
| L26-003 | l1_contrast | Po polsku „mdleję z upału”, po włosku *svengo dal caldo*: polskie „z” to tu *da* albo *di*. | (removed) |
| L26-004 | hint (Q2: category / repeated formula / "cue") | Dlaczego Marta nie idzie do pracy? | Porównaj *non va* i *mal di schiena*. |
| L26-005 | hint (Q2: category / repeated formula / "cue") | Dlaczego okno zostaje zamknięte? | Spójrz na rzeczownik na końcu zdania. |
| L26-006 | hint (Q2: category / repeated formula / "cue") | Co zamknęło szkołę? | Zwróć uwagę na *è chiusa* i *la neve*. |
| L26-007 | hint (Q2: category / repeated formula / "cue") | Spójrz na przyimek przed *sciopero*. | Sprawdź przyimek przed *sciopero*. |
| L26-007 | l1_contrast | Po polsku „z powodu deszczu”, po włosku *per la pioggia*: polskie „z powodu” to tu *per*. | Polskie „z” kusi, by wstawić *con*, ale *con* znaczy tu „razem z”, a nie „z powodu”. |
| L26-009 | hint (Q2: category / repeated formula / "cue") | Dlaczego się spóźniasz? | Użyj rodzajnika przed ostatnim słowem z nawiasu. |
| L26-010 | hint (Q2: category / repeated formula / "cue") | Spójrz na słowo po luce. | Przyjrzyj się słowu *gioia*. |
| L26-010 | l1_contrast | Po polsku „płaczę z radości”, po włosku *piango di gioia*: polskie „z” to tu *di* albo *da*. | Polskie „ze szczęścia” zaczyna się od „z”, więc kusi *con*; po włosku stoi tu *di*. |
| L26-011 | hint (Q2: category / repeated formula / "cue") | Zwróć uwagę na czasownik *piange*. | Co mówi czasownik *piange*? |
| L26-011 | l1_contrast | Po polsku „płaczę z radości”, po włosku *piango di gioia*: polskie „z” to tu *di* albo *da*. | (removed) |
| L26-012 | l1_contrast | Po polsku „płaczę z radości”, po włosku *piango di gioia*: polskie „z” to tu *di* albo *da*. | (removed) |
| L26-013 | hint (Q2: category / repeated formula / "cue") | Porównaj *dalla mattina* z miejscem luki. | Co mówi fragment *dalla mattina*? |
| L26-014 | hint (Q2: category / repeated formula / "cue") | Spójrz na przyimek przed *fame*. | Przeczytaj uważnie koniec zdania. |
| L26-014 | l1_contrast | Po polsku „płaczę z radości”, po włosku *piango di gioia*: polskie „z” to tu *di* albo *da*. | (removed) |
| L26-016 | hint (Q2: category / repeated formula / "cue") | Zacznij od podmiotu, potem czasownik z cue. | Zacznij od podmiotu, potem dodaj czasownik z nawiasu. |
| L26-017 | hint (Q2: category / repeated formula / "cue") | Spójrz na czasownik *tremo*. | Zwróć uwagę na *senza giacca* i *tremo*. |
| L26-017 | l1_contrast | Po polsku „drżę z zimna”, po włosku *tremo dal freddo*: polskie „z” to tu *da* albo *di*. | (removed) |
| L26-018 | l1_contrast | Po polsku „drżę z zimna”, po włosku *tremo dal freddo*: polskie „z” to tu *da* albo *di*. | (removed) |
| L26-020 | l1_contrast | Po polsku „drżę z zimna”, po włosku *tremo dal freddo*: polskie „z” to tu *da* albo *di*. | (removed) |
| L26-022 | hint (Q2: category / repeated formula / "cue") | Zacznij od czasownika w 1. osobie. | Zacznij od czasownika w pierwszej osobie. |
| L26-023 | hint (Q2: category / repeated formula / "cue") | Spójrz na czasownik *muore*. | Porównaj *muore* z rzeczownikiem po luce. |
| L26-023 | l1_contrast | Po polsku „umieram z głodu”, po włosku *muoio di fame*: polskie „z” to tu *di*. | (removed) |
| L26-024 | hint (Q2: category / repeated formula / "cue") | Zwróć uwagę na czasownik *trema*. | Zwróć uwagę na *trema* i *temporale*. |
| L26-025 | hint (Q2: category / repeated formula / "cue") | Co mówi druga część zdania po dwukropku? | Przeczytaj całe zdanie, także część po dwukropku. |
| L26-028 | hint (Q2: category / repeated formula / "cue") | Porównaj, co stoi po obu lukach: rodzajnik albo jego brak. | Porównaj *la febbre* i *paura*. |
| L26-030 | hint (Q2: category / repeated formula / "cue") | Dlaczego zostajesz w domu? | Odmień czasownik z nawiasu w pierwszej osobie. |
| L26-031 | hint (Q2: category / repeated formula / "cue") | Zacznij od czasownika z cue. | Zacznij od czasownika z nawiasu. |
| L26-032 | l1_contrast | Po polsku „z powodu deszczu”, po włosku *per la pioggia*: polskie „z powodu” to tu *per*. | (removed) |
| L26-034 | hint (Q2: category / repeated formula / "cue") | Spójrz na rzeczownik po luce. | Przyjrzyj się rzeczownikowi *colleghi*. |
| L26-034 | l1_contrast | Po polsku „dla ciebie”, po włosku *per te*. | (removed) |
| L26-035 | l1_contrast | Po polsku „dla ciebie”, po włosku *per te*. | (removed) |
| L26-035 | tr | Zarezerwowano stolik dla mojej rodziny. | Mam zarezerwowany stolik dla mojej rodziny. |
| L26-037 | hint (Q2: category / repeated formula / "cue") | Co mówi druga część zdania po dwukropku? | Co robi portierka w drugiej części zdania? |
| L26-038 | hint (Q2: category / repeated formula / "cue") | Spójrz na czasownik *telefono*. | Zwróć uwagę na czasownik *telefono*. |
| L26-038 | l1_contrast | Po polsku „dzwonię do mamy”, po włosku *telefono a mia madre*: tu *a*, nie *per*. | Polskie „do mamy” nie podpowiada przyimka *per*: po włosku *telefono a mia madre*. |
| L26-039 | l1_contrast | Po polsku „dla ciebie”, po włosku *per te*. | (removed) |
| L26-041 | l1_contrast | Po polsku „dla ciebie”, po włosku *per te*. | (removed) |
| L26-042 | hint (Q2: category / repeated formula / "cue") | Porównaj *Londra* i słowo po luce. | Porównaj *Londra* z rzeczownikiem po luce. |
| L26-042 | l1_contrast | Po polsku „jestem tu służbowo”, po włosku *sono qui per lavoro*. | Polskie „służbowo” to jedno słowo, a po włosku potrzebny jest rzeczownik: *per lavoro*. |
| L26-043 | l1_contrast | Po polsku „jestem tu służbowo”, po włosku *sono qui per lavoro*. | Polskie „na studiach” brzmi jak miejsce, a po włosku to cel: *per studio*, nie *in* ani *a*. |
| L26-045 | hint (Q2: category / repeated formula / "cue") | Porównaj *Genova* i słowo po luce. | Zwróć uwagę na miasto i rzeczownik po luce. |
| L26-046 | hint (Q2: category / repeated formula / "cue") | Zwróć uwagę na czasownik *resta*. | Co mówi czasownik *resta*? |
| L26-047 | l1_contrast | Po polsku „jestem tu służbowo”, po włosku *sono qui per lavoro*. | (removed) |
| L26-048 | tr | Jesteśmy w Neapolu turystycznie. | Jesteśmy w Neapolu jako turyści. |
| L26-049 | hint (Q2: category / repeated formula / "cue") | Zacznij od czasownika, potem miejsce i rzeczownik z cue. | Zacznij od czasownika, potem miejsce i rzeczownik z nawiasu. |
| L26-049 | l1_contrast | Po polsku „jestem tu służbowo”, po włosku *sono qui per lavoro*. | (removed) |
| L26-050 | hint (Q2: category / repeated formula / "cue") | Spójrz na rzeczownik z cue i na brak rodzajnika. | Spójrz na rzeczownik z nawiasu i na brak rodzajnika. |
| explain L26 Pułapki | filler opening | Pamiętaj, że *da* + *il* daje... | *Da* + *il* daje... |

## Italian problems (not changed)
- L26-039 *i miei figli*: the learner's own children (profile rule: no own child); suggest *i suoi figli* / *i loro figli* (tr then "swoich").
- L26-015, 010, 011, 016, 025, 027: the frame "piange (di/dalla) gioia" appears six times (D-SAME risk, 025 and 027 share *Il nonno piange ___ gioia*).
- L26-015 *piange dalla gioia* as the only ok=true SF is the colloquial end of acceptable; the Italian reviewer accepted it, keep an eye on it.
- 008, 033, 048 SF ok=true are easy (known, Q4).

## Doubts outside my scope
- Induction question 2 ("Który przyimek stoi przed uczuciem lub głodem, jak w *piange ___ gioia*?") names the category and its answer *di* is printed in the examples (Q8 lookup question, Q2). Needs a redesign by the author.
- 023 tr "umiera z senności" is correct but stiff; left because it mirrors *sonno*.
