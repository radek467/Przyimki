# Polish edit + difficulty pass: L06 *su* (grammar, rules, explain)

Editor: Polish editor (BRIEF_pl_editor, STYLE_PL, DIFFICULTY Q2/Q9/Q12). Italian, `answer`, `variants`, `options`, `type`, `target` untouched.

Strings checked: 255 (grammar bank 234: 60 items x expl/hint/tr, 39 non-empty l1_contrast, 15 PS situations; rule card 3 sentences + 4 example translations + contrast; explanation 13 paragraphs).
Strings changed: 53 (about 21 %): hints 33, tr 10, l1_contrast 5, expl 2 (bank: 50 strings in 42 of 60 items); rule card 2; explanation 1. PS situations read and kept.
Checks: check_style 0 hits (3 files), check_bank 0 errors (3 files), check_difficulty 0 errors / 0 warnings.
Main problem: hints named the category that maps 1:1 to the answer (Q2): „ludzie czy coś na asfalcie?”, „sposób podróży, nie konkretny pociąg”, „Capri traktuje się jak miasto”. Since the lesson's own decision rule is the word before the noun (*un/una/questo* vs nothing), most hints now point there.

## Typical before -> after
| where | before | after | why |
|---|---|---|---|
| L06-027 PS hint | Polskie „na” tu akurat prowadzi dobrze. | Po polsku „27 na 30”. Czy to ten sam rodzaj liczenia co „siedmiu z dziesięciu”? | gave the answer |
| L06-034 SF hint | Po polsku „na Capri”. Capri traktuje się jak miasto. | Po polsku „na Capri”. Jak duża jest Capri w porównaniu z Sardynią? | Q2 |
| L06-040 GF hint | Kto tu jest na ulicy: dzieci czy coś, co leży na asfalcie? | Czy przed *strada* stoi rodzajnik albo *questa*? | Q2, points to evidence |
| L06-048 SF hint | Mówisz o sposobie podróży, nie o jednym konkretnym pociągu. | Po polsku „pociągiem”. Co stoi między przyimkiem a *treno*? | Q2 |
| L06-011 SF hint | Po polsku „film wojenny”, nie „film o wojnie”. | Spójrz, czy przed *guerra* stoi rodzajnik albo *questa*. | hint was the answer |
| L06-039 l1_contrast | …po włosku *in Sicilia*, ale *su un'isola*. | …po włosku *in Sicilia*, ale *su una nave*. | did not fit the item |
| L06-023 l1_contrast | Po polsku „z dziesięciu”, a *z* kusi… | Po polsku „ośmiu z dziesięciu”; polskie „z” kusi… | Polish in italics |
| L06-001 tr | Nie zgubiłeś kluczy: są w szufladzie… | Klucze się nie zgubiły: są w szufladzie… | gender-marked addressee |
| L06-028 tr | Trzy szklanki na pięć są stłuczone. / Trzy kieliszki wina poproszę. | Trzy z pięciu szklanek są stłuczone. / Poproszę trzy kieliszki wina. | natural Polish |
| rule card 2 | Rzeczownik bez rodzajnika zwykle bierze *in*: … a duże wyspy i regiony to *in Sicilia*, małe wyspy to *a Capri*. | Przed rzeczownikiem bez rodzajnika zwykle stoi *in*: … przed dużą wyspą lub regionem (*in Sicilia*), a mała wyspa bierze *a* (*a Capri*). | Q9, structure |
| explain „Zasada” p2 | Temat książki, artykułu, filmu → *su*; rozmowa → *parlare di*; autor → *di* | Gdy mówisz o temacie książki, artykułu albo filmu, wybierasz *su*. Po *parlare* stoi *di*, a autora też wprowadza *di* | telegram style |

## Open points
- Many hints now read „Co stoi przed *X*?”. They are honest pointers to evidence, but the learner may learn the shortcut „nothing before noun → *in*”; this is the lesson's own rule (rule card s2), so I kept it. Wording varied to avoid identical repeats.
- Narrator gender in tr: Polish past 1st person is gendered; mixed (003, 015, 042, 049 feminine; 004, 009, 014, 017, 027 masculine). 051 stays masculine because Italian *sono salito* forces it. 2nd-person addressees mixed (016, 057 feminine).
- 054 hint „Tu nikt z nikim nie rozmawia” and 030 „Czy kolacja jest powierzchnią?” eliminate a distractor rather than point to the answer; kept.
- Rule card s1 is one long list sentence (five uses); kept as a list because splitting it doubles the card length.
- No Italian errors noticed. 049 *su un autobus* for a forgotten umbrella is fine; *in autobus* would be the more common Italian (Italian reviewer may confirm).

## Batch log (chronological)
- Batch 1 (L06-001..015): 11 strings changed. Hints 006 („schowana / na widoku” mapped 1:1 to *in*/*su*, Q2; now points to *sotto i documenti* / *vicino a una lampada*), 009 (named „temat tekstu”, Q2), 011 (the hint said „film wojenny”, i.e. the answer; now points to the missing article), 015 („Giulia nie jest miejscem, tylko osobą” names the category), 004, 005 („każde potrzebuje innego przyimka” gave half the answer), 007 („bierze” → „łączy się z”, STYLE_PL §3). 009 l1_contrast: Polish in italics, and the stated trap did not fit. tr 001 („Nie zgubiłeś” gender-marks the addressee → „Klucze się nie zgubiły”), 003 and 015 narrator feminine to mix genders.
- Batch 2 (L06-016..030): 14 strings changed. Hints 020, 023 („Który przyimek wybiera włoski przy sieci / proporcji?” names the category that maps to *su*, Q2), 021 („naprawdę / na ekranie” mapped 1:1), 022, 026, 028 (now point to the numbers / words after the gap), 027 („Polskie «na» tu akurat prowadzi dobrze” gave the answer). l1_contrast 016 (case named with its question at first use), 023, 024 (Polish „z” was in italics, which are for Italian). expl 026 („Rzeczownik może stać przed *su* albo po liczbie” was unclear). tr 016 (addressee feminine, mix), 018 (word order, „przez WhatsAppa”), 028 (Polish „trzy z pięciu szklanek”, „Poproszę…”).
- Batch 3 (L06-031..045): 14 strings changed. Hints 031 („Sycylia to region Włoch”), 034 („Capri traktuje się jak miasto” gave the answer), 032 („w ławce czy na niej?”), 038 („plaża jako miejsce, nie konkretna”), 039 („region / coś, co pływa”), 040, 041, 042, 044, 045 („ludzie czy coś na asfalcie?” mapped 1:1 to *in*/*su*): all Q2; they now point to the evidence the rule card uses, the word before the noun (*una*, *questa*, nothing). l1_contrast 039 said *su un'isola* in an item about *una nave*. expl 037 „bierze” → „łączy się z” (STYLE_PL §3). tr 042 narrator feminine, Polish word order.
- Batch 4 (L06-046..060): 11 strings changed. Hints 046, 048, 049, 050 („jakim środkiem, a nie w którym autobusie”, „sposób podróży, nie konkretny pociąg”, „jeden, nieokreślony autobus” named the category that maps to *in*/*su*, Q2; now point to the word before the noun), 058 („Polskie *na* tu akurat prowadzi dobrze” gave the answer, Polish in italics), 060 („skąd ktoś jest” maps to *di*), 051 („Czy włoski wsiada «do» czy «na»?” nearly gave *su*), 057, 059 („Jaki przyimek bierze…” → „Z czym łączy się…”). tr 049 narrator feminine, 057 addressee feminine and „oglądać film”.
- Batch 5 (rule card + explanation): rule card s1 restructured as a list of five uses („coś leży na wierzchu czegoś z *un*” was clumsy); s2 rewritten into two sentences with the island boundary. Explanation „Zasada” p2 from telegram style into full sentences. Word count 330 (limit 350).
- After batch 4: L06-027 PS tr „Dostałem 27 na 30” → „Mam 27 na 30”: the PS model answer is the learner's own line, Italian *ho preso* does not force a gender.
