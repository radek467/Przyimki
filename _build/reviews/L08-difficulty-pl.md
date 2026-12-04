# L08 (tra/fra) - Polish editor log

## Batch log (chronological)
- Batch 1 (L08-001..012): 8 strings changed. Hints 001 („miasto czy dwa miejsca połączone przez *e*?” maps 1:1 to *a*/*tra*, Q2), 003 („na stronie czy między stronami?” maps to *su*/*tra*), 010 (restated the two SI options), 012 („kiedy czy ile czasu to zajęło?” maps to *tra*/*in*, Q2). l1_contrast 003 (now names the real calque „w książce” → *in*). expl 005 („bez liczby mnogiej” was unclear). SI 009 answer+option „to długość drogi” → „tyle zwykle trwa droga” (it is time, not distance). tr 003 narrator feminine (mix).
- Batch 2 (L08-013..024): 12 strings changed. Hints 014 („do odjazdu czy jazdy?”), 017 („zacznie się po nich czy będzie trwał?”), 019 („dzień przyjazdu czy czas dostawy?”), 022 („kiedy, a nie ile czasu”), 023 („kiedy czy jak długo?”), 024 (CT, „przed wyjazdem / w czasie jazdy”): each two-way question mapped 1:1 to *tra*/*in*/*per* (Q2); now they point to *sbrigati*, *dice il sito*, the continuation of the sentence, or ask from which moment the time is counted. 021 („Który przyimek liczy czas do przodu?” asked for the answer). 015, 016, 020 tidied toward evidence (*conosco già tutti*). 013 word order. expl 014 („ile trwa odjeżdżanie” odd). tr 019 natural order.
- Batch 3 (L08-025..036): 8 strings changed. Hints 026 („dni do lotu czy dni urlopu?” → *tra*/*per*), 028 („gości w domu czy tajemnica?” → *da*/*tra*), 029 („razem z tobą czy w ich gronie?” → *con*/*tra*), 034 (CT, „dom czy zaufanie?” → *da*/*tra*): all Q2, now they point to the second half of the sentence or the verb. 027 („Gdzie będziecie się uczyć?” → now the number of people after the gap, which is the trap with *tra me*). 032 („wy dwaj” gender-marks). 033 („jedyny odpowiednik „wśród” w tej lekcji” gave the answer). tr 025 narrator feminine (mix).
- Batch 4 (L08-037..047): 4 strings changed. Hints 046 („teraz czy po tych tygodniach?” was trivial and did not touch the real choice), 047 („już trwa czy się nie zaczął?” maps to *per*/*fra*), 043 (SF ok=true: „*io* czy *me*?” stated the rule; now a neutral check of pronoun and linking word). tr 038 („passa” → „będzie”, not „przyjedzie”). Count-type hints („Ile godzin/osób stoi po luce?”, 037, 041, 042) kept: they point to evidence, the count does not name a category.
- Batch 5 (L08-048..058): 8 strings changed, all hints. 050 and 057 („do przodu czy wstecz?” → *fra*/*da*), 051 („przeszłość czy przyszłość?”), 052 („kiedy odjedzie czy ile jedzie?” → *fra*/*in*), 053 („kiedy czy jak długo?” → *fra*/*per*), 054 („jak długo będzie jechał czy kiedy przyjedzie?”), 058 (CT, „długość pobytu” named the *per* category), 055 (SF ok=true, the hint described the *da* category): Q2. Now they point to *parli già benissimo*, *parte*, *Una settimana?*, *sono qui da mezz'ora*, the second half of the CT lines. 049 kept: both *tra* and *fra* are accepted, so naming the euphony choice reveals nothing.
- Batch 6 (rule card + explanation): rule s1 rebuilt so it starts with the subject („*Tra* (albo *fra*, to samo słowo) stawiasz, gdy…”) instead of „to jeden przyimek w dwóch wersjach: stawiasz go”; s2 „co stoi po luce” → „po przyimku” (a card is not an item), list split with a semicolon and dashes; s3 „a może” → „czy może”. Contrast „za pokój” → „zapłacić za pokój” (price reading clear). Explanation: p1 now gives the reason for the euphony choice (no repeated sounds) and drops „dokładnie”; „Po polsku piszesz” → „mówisz”, „rozpada się na trzy włoskie słowa” → „ma trzy włoskie odpowiedniki”; „Zasada” opening „zadaj jedno pytanie” (followed by four questions) → „zapytaj, co właściwie liczysz”. Explanation trimmed back under 350 words after the additions. Example translations kept.

## Summary
Editor: Polish editor (BRIEF_pl_editor, STYLE_PL, DIFFICULTY Q2/Q9/Q12). Italian, `answer` (except the Polish SI option 009), `variants`, `type`, `target` untouched.

Strings checked: 246 (grammar bank 225: 58 items x expl/hint/tr, 24 non-empty l1_contrast, 11 PS situations, 5 SI questions + 11 SI options; rule card 3 sentences + 4 example translations + contrast; explanation 13 paragraphs).
Strings changed: 48 (about 20 %): hints 33, tr 5, l1_contrast 1, expl 2, SI option 1 (bank 41 strings in 39 of 58 items); rule card 4; explanation 3. PS situations and SI questions read and kept.
Checks: check_style 0 hits (3 files), check_bank 0 errors (3 files), check_difficulty 0 errors / 0 warnings (most frequent answer *tra* 7/20).
Main problem, as in L06–L07: two-way hints whose halves map 1:1 to two prepositions („kiedy czy ile czasu?” → *tra*/*in*, „kiedy czy jak długo?” → *tra*/*per*, „do przodu czy wstecz?” → *fra*/*da*, „dom czy zaufanie?” → *da*/*tra*). Replaced mostly by „Od jakiej chwili liczysz…?” plus a pointer to the evidence word in the sentence (*sbrigati*, *dice il sito*, *conosco già tutti*, *Una settimana?*).

## Typical before -> after
| where | before | after | why |
|---|---|---|---|
| L08-012 GF hint | Raport jest już gotowy. Pytasz, kiedy, czy ile czasu to zajęło? | Raport jest już gotowy. Na co wskazuje dopisek *era facile*? | Q2 |
| L08-019 SF hint | Sklep podaje dzień przyjazdu czy czas dostawy? | Przeczytaj *dice il sito*. Co zwykle podaje sklep internetowy o dostawie? | Q2 |
| L08-028 MC hint | Gości ktoś w swoim domu, czy coś zostaje w tajemnicy? | Przeczytaj drugą część zdania: co mają przynieść goście? | Q2 |
| L08-033 PS hint | Polskie „wśród” ma tylko jeden włoski odpowiednik w tej lekcji. | Możesz zacząć od grupy albo od *nessuno*: oba szyki są dobre. | gave the answer |
| L08-032 PS hint | Kto ma znać tę sprawę? Tylko wy dwaj. | Kto ma znać tę sprawę? Tylko ty i kolega. | gender-marked |
| L08-052 MC hint | Pociąg jeszcze stoi. O co pytasz: kiedy odjedzie czy ile jedzie? | Spójrz na czasownik *parte*. Od jakiej chwili liczysz czas? | Q2 |
| L08-009 SI option | to długość drogi nad morze | tyle zwykle trwa droga nad morze | time, not distance |
| L08-005 expl | *In montagna* znaczy po prostu „w górach”, bez liczby mnogiej. | „W górach” w ogóle to *in montagna*, w liczbie pojedynczej. | unclear |
| rule s1 | *Tra* i *fra* to jeden przyimek w dwóch wersjach: stawiasz go, gdy… | *Tra* (albo *fra*, to samo słowo) stawiasz, gdy… | subject first, Q9 |
| explain p1 | Wybierasz według brzmienia: … | Wybierasz według brzmienia, żeby nie powtarzać tych samych głosek: … | gives the reason |

## Open points
- „Od jakiej chwili liczysz…?” now appears in about eight hints (013, 017, 020, 021, 022, 046, 050, 052, 057). It is the evidence question for *tra* vs *dopo*/*da*/*in*, but the repetition may itself become a cue; the authoring agent may want to vary it.
- Count-type hints („Ile godzin/osób stoi po luce?”, 002, 035, 036, 037, 041, 042) kept: they point to evidence. For 036 (*a mezzogiorno*) and 027 (*da me*) the count is the decisive evidence, so they are strong but not a category name.
- 049 PS hint names the *tra*/*fra* euphony choice; kept because both forms are accepted.
- 005 SF ok=true hint („Po polsku powiesz „w górach”. Czy to znaczy, że *tra* jest błędem?”) kept; borderline leading question.
- Narrator gender in tr mixed (003, 012, 025 feminine; 006, 015 masculine; none forced by Italian).
- Explanation at about 349 words; any addition needs a cut.
- No Italian errors noticed.
