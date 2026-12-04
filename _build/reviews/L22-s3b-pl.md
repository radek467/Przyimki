# L22 s3b Polish editor log (2026-11-30)

Files: banks/grammar/L22.jsonl (51 items), banks/rules/L22.json, banks/explain/L22.json, banks/drip/loc.dopo.jsonl (9 items).
Strings checked: 259 (tr, hint, expl, l1_contrast, PS/PF prompts, rule card, contrast, explanation paragraphs). Changed: 79 (30 %).

Main categories: 41 `l1_contrast` cleared (restated expl/tr, trivial „po polsku X, po włosku Y”, same formula „a nie dalle una” / „polskie a to e” copied across items) and 8 rewritten to a real Polish trap; 15 hints (formula repetition „Zacznij od …”, „Jak zaczyna się/brzmi…”, hints that named the connector or the category, unclear hints 014, 031); 6 expl (clumsy, 017 contradicted the model answer, „kalka” wording); rule card (one over-long sentence split into short ones, *trwanie do* corrected to *początek trwania*); explanation (3 paragraphs, word count kept within 180–350); 1 stray gloss (023 *undici*, word not in the sentence).
All `tr` checked: natural Polish, no change needed. No gender-marked address in learner text. `l1_contrast` empty is allowed (check_bank), 41 of 51 grammar items now have none.

| id | field | before | after |
|---|---|---|---|
| L22-003 | hint | Jak zaczyna się słowo *una*? | Zerknij na pierwszą literę słowa *una*. |
| L22-009 | hint | Zbuduj oba końce przedziału i sprawdź, jak zaczyna się *una*. | Ułóż oba końce przedziału osobno i zwróć uwagę na słowo *una*. |
| L22-012 | hint | Jak brzmi *11* po włosku? | Przeczytaj na głos *11 maggio*. |
| L22-014 | hint | Jakie słowo stoi po liczbach? | Porównaj lukę z formą *al* w dalszej części zdania. |
| L22-028 | hint | Kiedy rozmówca będzie wolny? Przeczytaj *adesso sono in riunione*. | Spójrz na *adesso* i na słowo *ore*. |
| L22-030 | hint | Spójrz, czym połączone są godziny: *e le nove*. | Zobacz, jak zdanie podaje drugą godzinę: *e le nove*. |
| L22-031 | hint | Który wyraz otwiera ten przedział? | Spójrz na to, co stoi przed luką: *tra le otto*. |
| L22-033 | hint | Sprawdź słowo, które łączy dwie godziny. | Porównaj *tra l'una* z tym, co stoi po luce: *le due*. |
| L22-046 | hint | Jak brzmi nowa liczba po włosku? | Nazwij nową liczbę po włosku i zobacz, jak się zaczyna. |
| L22-027 | hint | Zacznij od *La domenica il negozio* … | Podmiotem jest *il negozio*; dodaj czasownik i godzinę. |
| L22-035 | hint | Zacznij od *Passo da te* … | Do *passare* dodaj, do kogo wpadasz, a potem godziny. |
| L22-001 | expl | Czekasz od ósmej i nadal czekasz, więc to początek trwania → *dalle otto*. *Alle otto* to jeden moment i nie pasuje do *sono già le nove*. | Czekanie trwa od ósmej do teraz → *dalle otto*. *Alle otto* to jeden moment i nie pasuje do *sono già le nove*. |
| L22-017 | expl | Przedział dni → *dal … al …*: *dal lunedì al giovedì*. | Przedział dni → *da lunedì a giovedì* albo *dal lunedì al giovedì*, bez mieszania par. |
| L22-027 | expl | Początek trwania → *dalle undici*. | Sklep jest otwarty od jedenastej, więc to początek trwania → *dalle undici*. |
| L22-029 | expl | Po *tra le nove* drugą godzinę łączy *e* z rodzajnikiem → *e le dieci*. *Alle dieci* to kalka polskiego „a”. | Po *tra le nove* drugą godzinę łączy *e* z rodzajnikiem → *e le dieci*. Polskie „a” kusi, by dać *alle dieci*. |
| L22-031 | expl | Po *tra le otto* drugą godzinę łączy *e* → *tra le otto e le nove*. *Alle* i *fino alle* to kalki polskiego „a” i „do”. | Po *tra le otto* drugą godzinę łączy *e* → *tra le otto e le nove*. Polskie „a” i „do” kuszą, by dać *alle* albo *fino alle*. |
| L22-033 | expl | Po *tra l'una* drugą godzinę łączy *e* → *tra l'una e le due*. *Alle* to kalka polskiego „a”. | Po *tra l'una* drugą godzinę łączy *e* → *tra l'una e le due*. Polskie „a” kusi, by dać *alle*. |
| L22-001 | l1_contrast | Po polsku „czekam od ósmej”, po włosku *ti aspetto dalle otto*; *alle otto* znaczyłoby „o ósmej”. | (empty) |
| L22-002 | l1_contrast | Po polsku „od dwunastej”, ale po włosku *mezzogiorno* stoi bez rodzajnika, więc *da mezzogiorno*, nie *dalle*. | (empty) |
| L22-003 | l1_contrast | Po polsku „od pierwszej”, po włosku *dall'una*, a nie *dalle una*. | W polskim „od pierwszej” nic się nie skraca; po włosku *una* z rodzajnikiem *l'* zlewa się z przyimkiem: *dall'una*. |
| L22-004 | l1_contrast | Po polsku „do pierwszej”, po włosku *all'una*, a nie *alle una*. | (empty) |
| L22-005 | l1_contrast | Po polsku „od siódmej” i „od siedmiu godzin” mają to samo „od”; po włosku *dalle sette* i *da sette ore*. | Polskie „od” obejmuje godzinę i czas trwania („od siódmej”, „od siedmiu godzin”); włoski je rozdziela: *dalle sette* i *da sette ore*. |
| L22-006 | l1_contrast | Po polsku samo „od trzeciej”, po włosku przyimek zlany z rodzajnikiem: *dalle tre*. | (empty) |
| L22-007 | l1_contrast | Po polsku „od ósmej” bez rodzajnika; po włosku *dalle otto*. | (empty) |
| L22-008 | l1_contrast | Po polsku „od dziewiątej do dwunastej”, po włosku *dalle nove a mezzogiorno*, nie *alle mezzogiorno*. | (empty) |
| L22-009 | l1_contrast | Po polsku „od ósmej do pierwszej”, po włosku *dalle otto all'una*. | (empty) |
| L22-010 | l1_contrast | Po polsku „od 8 do 12 marca”, po włosku *dall'8 al 12 marzo*. | (empty) |
| L22-011 | l1_contrast | Po polsku „od czerwca do września”, po włosku *da giugno a settembre*, bez rodzajnika. | (empty) |
| L22-012 | l1_contrast | Po polsku „do 11 maja”, po włosku *all'11 maggio*. | (empty) |
| L22-013 | l1_contrast | Po włosku obie pary są poprawne: *dal martedì al giovedì* i *da martedì a giovedì*, ale nie mieszasz ich. | (empty) |
| L22-014 | l1_contrast | Po polsku „od 5 do 9 czerwca” bez rodzajnika; po włosku *dal 5 al 9 giugno*. | (empty) |
| L22-015 | l1_contrast | Po polsku „od 3 sierpnia” bez rodzajnika; po włosku *dal 3 agosto*. | W polskim „od 3 sierpnia” nie ma rodzajnika, więc łatwo go pominąć; po włosku data go ma: *dal 3*. |
| L22-016 | l1_contrast | Po włosku obie pary są poprawne: *dal giovedì alla domenica* i *da giovedì a domenica*. | (empty) |
| L22-017 | l1_contrast | Po polsku „od poniedziałku do piątku”, po włosku *dal lunedì al venerdì* albo *da lunedì a venerdì*. | (empty) |
| L22-018 | l1_contrast | Po polsku „odjeżdża o szóstej”, ale „jest otwarty od szóstej”; po włosku *parte alle sei*, *è aperto dalle sei*. | Polski odróżnia „odjeżdża o szóstej” od „jest otwarty od szóstej” jedną literą; po włosku to *alle sei* i *dalle sei*. |
| L22-019 | l1_contrast | Po polsku „od dwudziestu minut” i „od dwudziestej” mają to samo „od”; po włosku *da venti minuti*, ale *dalle venti*. | (empty) |
| L22-020 | l1_contrast | Po polsku „od siódmej aż do obiadu”, po włosku *dalle sette fino a pranzo*. | (empty) |
| L22-021 | l1_contrast | Po polsku „na jedenastą piętnaście” albo „o jedenastej piętnaście”; po włosku *alle undici e un quarto*. | (empty) |
| L22-022 | l1_contrast | Po polsku „od piątej”, po włosku *dalle cinque*, nie *alle cinque*. | (empty) |
| L22-023 | l1_contrast | Po polsku „pada od szóstej”, po włosku *piove dalle sei*. | (empty) |
| L22-024 | l1_contrast | Po polsku „od dziewiątej aż do piątej”, po włosku *dalle nove fino alle cinque*. | (empty) |
| L22-025 | l1_contrast | Po polsku „od godziny” i „od pierwszej” brzmią podobnie; po włosku *da un'ora* i *dall'una*. | (empty) |
| L22-026 | l1_contrast | Po polsku „o pierwszej”, po włosku *all'una*, nie *alle una*. | (empty) |
| L22-028 | l1_contrast | Po polsku „za dwie godziny”, po włosku *fra due ore* albo *tra due ore*. | (empty) |
| L22-029 | l1_contrast | Po polsku „między dziewiątą a dziesiątą”; polskie „a” to tu włoskie *e*, nie *a*. | Polskie „a” w „między dziewiątą a dziesiątą” to po włosku *e*, nie *a*. |
| L22-030 | l1_contrast | Po polsku „między ósmą a dziewiątą”, po włosku *tra le otto e le nove*; *dalle otto* wymaga *alle nove*. | (empty) |
| L22-031 | l1_contrast | Po polsku „między ósmą a dziewiątą”; polskie „a” to tu *e*. | (empty) |
| L22-032 | l1_contrast | Po polsku „między drugą a trzecią”, po włosku *tra le due e le tre*. | (empty) |
| L22-033 | l1_contrast | Po polsku „między pierwszą a drugą”; polskie „a” to tu *e*, nie *a*. | (empty) |
| L22-034 | l1_contrast | Po polsku „między dwunastą a pierwszą”, po włosku *tra mezzogiorno e l'una*. | (empty) |
| L22-036 | l1_contrast | Po polsku „od jedenastej”, po włosku *dalle undici*, nie *dall'undici*. | (empty) |
| L22-037 | l1_contrast | Po polsku „do ósmej”, po włosku *alle otto*, nie *all'otto*. | (empty) |
| L22-038 | l1_contrast | Po polsku „zamyka o ósmej”, po włosku *chiude alle otto*. | (empty) |
| L22-039 | l1_contrast | Po polsku „od wpół do dziewiątej do południa”, po włosku *dalle otto e mezza a mezzogiorno*. | (empty) |
| L22-040 | l1_contrast | Po polsku „od czwartej”, po włosku *dalle quattro*. | (empty) |
| L22-041 | l1_contrast | Po polsku „od północy”, po włosku *da mezzanotte*, bez rodzajnika. | (empty) |
| L22-042 | l1_contrast | Po polsku „od dwunastej”, ale *mezzogiorno* nie jest liczbą godzin: *da mezzogiorno*. | (empty) |
| L22-043 | l1_contrast | Po polsku „od jedenastej do pierwszej”, po włosku *dalle undici all'una*. | (empty) |
| L22-044 | l1_contrast | Po polsku „od pierwszej”, po włosku *dall'una*, nie *dalle una*. | (empty) |
| L22-045 | l1_contrast | Po polsku „do północy”, po włosku *a mezzanotte*, nie *alle mezzanotte*. | (empty) |
| L22-046 | l1_contrast | Po polsku „od 8 lipca”, po włosku *dall'8 luglio*. | (empty) |
| L22-047 | l1_contrast | Po polsku „od siódmej do południa”, po włosku *dalle sette a mezzogiorno*. | (empty) |
| L22-048 | l1_contrast | Po polsku „od ósmej” i „o ósmej”, po włosku *dalle otto* i *alle otto*. | (empty) |
| L22-049 | l1_contrast | Po polsku „za trzy godziny” i „między trzecią a czwartą”; po włosku *fra tre ore* i *tra le tre e le quattro*. | Polskie „za trzy godziny” i „między trzecią a czwartą” to dwa różne przyimki, a po włosku oba zaczynają się od *tra* albo *fra*. |
| L22-050 | l1_contrast | Po polsku w obu zdaniach „od 3”; po włosku *dal 3 al 7 aprile*, ale *dalle 3 alle 7*. | W obu zdaniach po polsku stoi „od 3”; o włoskiej formie decyduje dopiero koniec: *al 7* albo *alle 7*. |
| L22-051 | l1_contrast | Po polsku „od godziny” i „od pierwszej”; po włosku *da un'ora* i *dall'una*. | (empty) |
| L22-023 | gloss | {'undici': 'jedenaście'} | {} |
| D-loc.dopo-005 | hint | Przypomnij sobie formy z karty. | Wróć do przykładów z karty z *cena* i *pranzo*. |
| D-loc.dopo-006 | hint | Spójrz na zaimek w nawiasie. | Przyjrzyj się słowu w nawiasie po „po”. |
| D-loc.dopo-008 | hint | Spójrz na słowo po luce: *lei*. | Zwróć uwagę na *arrivo ___ lei*. |
| D-loc.dopo-009 | hint | Pomyśl o słowie *pranzo*. | Pomyśl, jak brzmi *dopo* z *pranzo*. |
| rules.rule[0] | rule | Godziny mają rodzajnik *le*, więc przedział to <b>dalle … alle …</b>; dni i daty mają *il*, więc *dal … al …* (*dal 2 al 4 ottobre*, *dall'8*, *all'11*), a przy dniach tygodnia także *da … a …* bez rodzajnika, ale bez mieszania par; miesiąc stoi bez rodzajnika (*da maggio a ottobre*). | Godziny mają rodzajnik *le*, więc przedział to <b>dalle … alle …</b>. Dni i daty mają *il*, więc stoi *dal … al …* (*dal 2 al 4 ottobre*, *dall'8 all'11*). Przy dniach tygodnia możesz też użyć *da … a …* bez rodzajnika, ale nie mieszaj obu par. Miesiące stoją bez rodzajnika: *da maggio a ottobre*. |
| rules.rule[1] | rule | Czasownik chwili (*parte*, *arriva*, *chiude*) bierze *alle*, a trwanie do jakiegoś punktu (*è aperto*, *sono qui*, *fino a*) bierze *dalle*; „między … a …” to *tra le … e le …* z polskim „a” zamienionym na *e*, a *fra due ore* i *da un'ora* (lekcja 21) to odstęp i trwanie, nie godzina. | Czasownik chwili (*parte*, *arriva*, *chiude*) bierze samo *alle*; początek trwania (*è aperto*, *sono qui*, *piove*) bierze *dalle*. „Między … a …” to *tra le … e le …*: polskie „a” zamienia się w *e*. *Fra due ore* i *da un'ora* (lekcja 21) to odstęp i czas trwania, nie godzina. |
| rules.rule[2] | rule | Formy: *le otto* i *le undici* są w liczbie mnogiej, więc *dalle otto*, *alle undici* bez apostrofu; apostrof ma tylko *l'una* (*dall'una*, *all'una*), a *mezzogiorno* i *mezzanotte* stoją bez rodzajnika (*da mezzogiorno*, *a mezzanotte*). | *Le otto* i *le undici* są w liczbie mnogiej, więc piszesz *dalle otto* i *alle undici*, bez apostrofu. Apostrof ma tylko *l'una*: *dall'una*, *all'una*. *Mezzogiorno* i *mezzanotte* nie mają rodzajnika: *da mezzogiorno*, *a mezzanotte*. |
| explain O co chodzi[0] | p | Przedział w czasie ma dwa końce i oba budujesz z przyimka i rodzajnika. Najpierw decydujesz: jeden moment, początek trwania czy „między”. | Przedział w czasie ma dwa końce. Najpierw decydujesz: jeden moment, początek trwania czy „między … a …”. |
| explain Zasada[0] | p | Jeśli godzina zaczyna przedział albo trwanie do teraz (*è aperto*, *sono qui*, *piove*), stoi *da* + *le* → *dalle*; koniec przedziału to *a* + *le* → *alle*. Jeśli czasownik nazywa chwilę (*comincia*, *chiude*, *parte*), stoi samo *alle*. | Jeśli godzina zaczyna przedział albo trwanie, które nadal trwa (*è aperto*, *sono qui*, *piove*), stoi *da* + *le* → *dalle*. Koniec przedziału to *a* + *le* → *alle*. Jeśli czasownik nazywa chwilę (*comincia*, *chiude*, *parte*), stoi samo *alle*. |
| explain Zasada[2] | p | Jeśli mówisz „między … a …”, używasz *tra* (albo *fra*) i *e*: *tra le quattro e le cinque*. | Jeśli mówisz „między … a …”, używasz *tra* (albo *fra*) i *e*: *tra le quattro e le cinque*. |
| explain Jak to jest po polsku[1] | p | W „między dziewiątą a dziesiątą” polskie „a” kusi, by napisać *alle dieci*; po włosku stoi *e le dieci*. | W „między dziewiątą a dziesiątą” polskie „a” kusi, by dać *alle dieci*; po włosku stoi *e le dieci*. |
| explain Pułapki[3] | p | Par nie mieszasz: *dal lunedì al venerdì* albo *da lunedì a venerdì*. Przed datą brakuje czasem *il* (*da 3 al 10*), a przed miesiącem rodzajnik jest zbędny (*dal maggio*). | Częste błędy: *da 3 al 10* (brak *il* przed datą) i *dal maggio* (rodzajnik przed miesiącem). Dni tygodnia mają dwie poprawne pary, ale ich nie mieszasz. |

## Italian issues (not changed)
1. Family members fix the learner's family: 005 *Mia sorella*, 020 *mio padre*, 031 *Mia madre*, drip 007 *Mio padre*. Prefer a named person (*Marta*, *Luca*) or *il mio collega*; `tr` then follows.
2. 017 answer `da lunedì a giovedì` is fine; the instruction mentions only one pair, so *dal lunedì al giovedì* must stay in variants (it is).
3. drip 008 (`dopo ___ lei`): gap is open (Ø possible); weakest drip item, as already noted in the Italian log.
4. 045 TF „le dieci” inside *alle dieci*: slightly clumsy, already noted.

Checks (python -X utf8, 4 files): check_bank 0, check_style 0, check_difficulty 0.
