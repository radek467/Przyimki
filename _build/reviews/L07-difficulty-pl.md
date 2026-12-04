# Polish edit + difficulty pass: L07 *per* (grammar, rules, explain)

Editor: Polish editor (BRIEF_pl_editor, STYLE_PL, DIFFICULTY Q2/Q9/Q12). Italian, `answer`, `variants`, `options`, `type`, `target` untouched.

Strings checked: 283 (grammar bank 262: 69 items x expl/hint/tr, 40 non-empty l1_contrast, 15 PS situations; rule card 3 sentences + 4 example translations + contrast; explanation 13 paragraphs).
Strings changed: 50 (about 18 %): hints 20, tr 12, l1_contrast 10, expl 2 (bank: 44 strings in 37 of 69 items); rule card 3; explanation 3. PS situations read and kept.
Checks: check_style 0 hits (3 files), check_bank 0 errors (3 files), check_difficulty 0 errors / 0 warnings.
Main problem, as in L06: binary hints whose two halves map 1:1 to two prepositions („rzecz czy osoba?” after *grazie*, „u ciebie czy twoja ocena?”, „jedziesz nim czy się przez niego kontaktujesz?”, „procent czy pytania z testu?”). Hints of the form „Czy ta czynność już się skończyła?” were kept: DIFFICULTY Q2 gives that form as the good example.

## Typical before -> after
| where | before | after | why |
|---|---|---|---|
| L07-034 SF hint | Co stoi po *grazie*: rzecz, za którą dziękujesz, czy osoba? | Co reszta zdania mówi o Giulii i o pracy? | Q2 |
| L07-040 MC hint | Ta restauracja jest u ciebie czy to twoja ocena? | Przeczytaj drugą część zdania: co mówiący proponuje i dlaczego? | Q2 |
| L07-047 MC hint | Telefon jest tu przedmiotem w ręku czy drogą kontaktu z restauracją? | Czy przed *telefono* stoi rodzajnik? Co z tego wynika dla *con*? | Q2, evidence |
| L07-045 GF hint | Jak po włosku wysyłasz coś mailem, bez rodzajnika? | Po polsku „mailem”, bez przyimka. Przed *email* nie ma rodzajnika: co to wyklucza? | asked for the answer |
| L07-066 SF hint | Spójrz na odpowiedź i na czas czasownika. | Spójrz na czas czasownika *studi*. Czy ta nauka już się skończyła? | sent the learner to *Da tre anni* |
| L07-003 expl | *A Venezia* znaczyłoby, że bilety kupiłeś w Wenecji. | *Biglietti a Venezia* to bilety w Wenecji, nie do niej. | gender-marked learner |
| L07-063 l1_contrast | Po polsku „do kogo piszesz?” → *A chi scrivi?* | Po polsku „do kogo dzwonisz?”, po włosku *A chi telefoni?* | did not fit the item |
| L07-028 PS tr | Chciałbym zarezerwować pokój na trzy noce. | Chcę zarezerwować pokój na trzy noce. | learner's own line, no gender |
| L07-056 tr | Dziewięćdziesięciu studentów na stu zdało… | Dziewięćdziesięciu na stu studentów zdało… | Polish word order |
| rule card 2 | czasowniki *dare*, … biorą *a*; czynność, która trwa do dziś, bierze *da* | *dare*, … łączą się z *a*; przy czynności, która trwa do dziś, stoi *da* | STYLE_PL §3, a situation does not „take” a preposition |

## L07-066 (known point): is the item fair?
SF *Per quanto tempo studi italiano? – Da tre anni, con un'insegnante di Roma.* The reply contains *da*, the corrected word. The old hint („Spójrz na odpowiedź…”) pointed straight at it, so the item became copy-the-reply. A careless Pole reads „jak długo uczysz się włoskiego?”, finds *per* natural (Polish „przez”) and may still accept the sentence; a careful one sees *da tre anni* and copies it without deciding anything about present vs finished time. Polish fix applied: the hint now points only to the present tense *studi* and the „finished?” question; the expl explains why question and reply must match. This makes the decision the right one, but the echo remains visible in the prompt. Logged as **DIFF for the Italian reviewer**: change the reply so it does not contain *da*, e.g. *– Tre anni a settembre, con un'insegnante di Roma.* or *– Quasi tre anni…*; the Polish strings (tr „Od trzech lat” → „Prawie trzy lata…”) would then need a one-line update.

## Open points
- L07-066: see above (Italian change recommended).
- L07-012 and 016 (*per* vs *di* „już twoja czy dopiero dostajesz?”) — 012 rewritten to point at *Tieni*; 016 PS kept, because the situation already decides it and a PS hint cannot be neutral there.
- Rule card s1 and s3 remain long lists (the lesson has eight uses and many boundaries). Within check limits; splitting would exceed three sentences (P-GRM-01). Candidate for a later trim if the card feels heavy on screen.
- Explanation is at 350 words (cut one word to fit); any addition needs a cut.
- Narrator/addressee gender in tr mixed (011, 014, 024, 033, 044 feminine; 067 addressee feminine). Masculine kept where Italian forces it (022, 029, 064 *rimasto/tornato/andato*). Explanation examples now mixed (mieszkałam / dałem / poznałem).
- 054 hint „Co łączy dwa rzeczowniki po włosku?” is close to naming *di* but points at the structure; kept.
- No Italian errors noticed besides the 066 design point.

## Batch log (chronological)
- Batch 1 (L07-001..015): 10 strings changed. Hints 002 („wyjazd czy przyjazd?” maps 1:1 to *per*/*a*, Q2), 012 („już jest twoja czy dopiero ją dostajesz?” maps to *di*/*per*). expl 003 („kupiłeś” gender-marks the learner). l1_contrast 003, 007 (Polish „do” was in italics), 010 (said „sąsiadce” in an item about a sister; case named with its question), 011, 014 („bierze” → „łączy się z”, STYLE_PL §3). tr 011, 014 narrator feminine (mix), „swój stary komputer”.
- Batch 2 (L07-016..030): 7 strings changed. Hints 021 („Ile czasu to zajęło?” names the category that maps to *in*), 027 („Jaki przyimek stoi przed nazwą kraju?” asked for the answer), 022 (two questions tidied). Hints of the type „Czy ta czynność już się skończyła?” (019, 020, 024) kept: DIFFICULTY Q2 gives this form as the good example. l1_contrast 019, 020 (Polish in italics). tr 028 PS model answer is the learner's own line: „Chciałbym” → „Chcę” (no gender for the learner); 024 narrator feminine (mix).
- Batch 3 (L07-031..045): 11 strings changed. Hints 032, 034, 038 („rzecz czy osoba?” maps 1:1 to *per*/*a* after *grazie*, Q2), 040 („u ciebie czy twoja ocena?” maps to *da*/*per*), 044 („kto idzie do czyjegoś domu?” maps to *da*), 043, 045 („Jak to powiesz po włosku?” asked for the answer; 045 now points to the missing article, which rules out *con*), 035 („Sprawdź na karcie” → a pointer in the sentence). l1_contrast 032 (Polish in italics). tr 033, 044 narrator feminine (mix).
- Batch 4 (L07-046..058): 10 strings changed. Hints 046 („jedziesz nim czy się przez niego kontaktujesz?”), 047 („przedmiot w ręku czy droga kontaktu?”), 052 („Jak mówisz *przez* przy kanale kontaktu?”, Polish in italics), 056 („ludzi z grupy czy procent?”): each named the category that maps to the answer (Q2); now they point to the article or the word order. 050 („Jak ten narzędnik wygląda po włosku?”). tr 051 („Pani” → „pani” in speech), 055, 056, 058 (Polish order „trzech na dziesięciu studentów”).
- Batch 5 (L07-059..069): 7 strings changed. Hint 061 („procent czy pytania z testu?” maps 1:1 to *per*/*su*), 066 (see open points: the hint sent the learner to the reply, which contains *da*). expl 066 (now says why the question and the reply match). l1_contrast 063 (spoke of *scrivere* in an item about *telefonare*), 068 (Polish in italics). tr 060 (Polish order), 067 addressee feminine (mix).
- Batch 6 (rule card + explanation): rule s1 „przed celem podróży” kept as „przed miastem, do którego jedziesz” (check_style bans „celem”), „w *per me* = „moim zdaniem”” → „w *per me* („moim zdaniem”)”; s2 „biorą/bierze” → „łączą się z / stoi”; s3 „Dalej:” → „Inne granice:”. Explanation „Zasada” p1 „biorą/bierze” → „łączą się z”; „Przykłady” one narrator feminine; „Jak to jest po polsku” trimmed by one word to meet the 350-word limit.
