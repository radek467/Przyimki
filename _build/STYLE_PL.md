# STYLE_PL: how the Polish in the prepositions course is written

Step S1, 2026-11-19. Applies to every Polish string the learner sees: rule cards, "Dlaczego?" texts, `expl`, `hint`,
situations, glosses, intro cards, checklists, interface, `SPIS-LEKCJI.md`, the reference page. Decision D3: clear,
full human sentences, the way a good teacher talks to an adult. `check_style.py` catches the mechanical problems; the
Polish-editor pass (`BRIEF_pl_editor.md`) catches the rest. Model: `Angielski/A1-A2/_build/STYLE_PL.md` (read for ideas).

## 1. Voice

- Talk to the learner with **"ty"**, directly and calmly. "Tu pasuje *a*, bo mówisz o mieście."
- **Short sentences**, one idea each. A rule sentence ≤ ~20 words; a feedback line ≤ ~15 words.
- **Plain words.** *Używamy*, not *stosujemy*; *mieć*, not *posiadać*; *przez*, not *poprzez*; *żeby*, not *w celu*.
- **Verbs, not nouns**; **active voice**; Polish word order.
- **No praise, no drama** (CORE-10, ANTI-18): no "Świetnie", "Brawo", "Niestety", "Uwaga". A tick after a correct answer.
- **No filler.** Every sentence teaches something.
- "Dlaczego?" texts (D10) are longer, but the same voice: full paragraphs, each with one point, a concrete Italian
  example in every paragraph.

## 2. Gender-neutral address

Do not guess the learner's gender. Avoid *zrobiłeś/zrobiłaś*, *jesteś pewny/pewna*, *byłeś*. Use the imperative,
present tense, impersonal forms or nouns ("Twoja odpowiedź", "W zdaniu brakuje *di*."). No slashes like *-łeś/-aś*.
In Italian example sentences, mix women and men.

## 3. Terminology (fixed)

| concept | Polish in this course | note |
|---|---|---|
| preposition | przyimek | |
| simple preposition (*di, a, da, in, con, su, per, tra, fra*) | przyimek prosty | |
| articulated preposition (*del, al, nel…*) | przyimek zlany z rodzajnikiem (krócej: forma zlana) | first use: "forma zlana (*preposizione articolata*)" |
| prepositional phrase (*a causa di*) | wyrażenie przyimkowe | |
| fixed phrase (*di solito*) | stałe wyrażenie | |
| definite / indefinite article | rodzajnik określony / nieokreślony | *il, lo, la, l', i, gli, le* / *un, uno, una, un'* |
| elision (*d'acqua, all'amico*) | skrócenie z apostrofem | |
| noun / verb / adjective / adverb / pronoun | rzeczownik / czasownik / przymiotnik / przysłówek / zaimek | |
| infinitive | bezokolicznik | |
| direct / indirect object | dopełnienie bliższe (*kogo? co?*) / dalsze (*komu? czemu?*) | |
| relative pronoun (*che, cui, il quale*) | zaimek względny | |
| pronominal particles *ci*, *ne* | zaimek *ci*, zaimek *ne* | no "partykuła" |
| verb government | czasownik „łączy się z” przyimkiem | never "rekcja" without explanation |
| Polish cases | mianownik, dopełniacz, celownik, biernik, narzędnik, miejscownik | with the question: "dopełniacz (*kogo? czego?*)" at first use in a lesson |
| place where / motion to / motion from | gdzie jestem / dokąd idę / skąd przychodzę | no Latin terms (*stato in luogo*) for the learner |
| controlled accuracy | dokładność w ćwiczeniach kontrolowanych | GRM-02 label in the report |

## 4. Typography

- Italian inside Polish text between asterisks: `*vado a Roma*`; shown in italics. Never Italian in quotes.
- Polish quotes „…”. Spaced en dash " – ". **No em dash "—".** No "!" in rules, `expl`, `hint`, texts.
- `<b>…</b>` only in rule cards, intro cards and `expl`, at most one form per sentence. No bold in "Dlaczego?" texts.
- Numbers: words below 10 in running text, digits from 10.
- An arrow `→` is fine in `expl` and intro cards ("myśleć o → *pensare a*").

## 5. Banned words and patterns (the checker reports them)

| banned | write instead |
|---|---|
| warto zauważyć, warto pamiętać, należy zauważyć, należy pamiętać, co istotne, istotne jest, kluczowe jest, kluczowy | say the thing |
| w tym kontekście, w kontekście, w przypadku gdy, w przypadku | tu, gdy, jeśli |
| pozwala na, umożliwia | say what it does |
| dokonać, dokonywać, stanowić, posiadać, poprzez, w celu, celem, w oparciu o, na bazie, bazować | zrobić, być, mieć, przez, żeby, na podstawie |
| realizować, adresować, dedykowany, aplikować, implementować | robić, dotyczyć, przeznaczony, używać |
| "Jest to…" / "To jest…" at the start of a rule | start with the subject |
| Oto, Zanurzmy się, podróż (metaphor), świat (gramatyki), fascynujący, niesamowity, kompleksowy, efektywny | delete |
| Świetnie, Brawo, Super, Dobra robota, Gratulacje, Niestety, Uwaga | nothing |
| Przetłumacz, przetłumacz (outside `TR`) | forbidden task (F-29) |
| em dash "—"; "!" in rules, `expl`, `hint`, texts | " – ", "." |
| rekcja (unexplained), stato in luogo, moto a luogo, complemento | plain words (§3) |
| gender-marked 2nd person: zrobiłeś, zrobiłaś, byłeś, byłaś, jesteś pewny, jesteś pewna, gotowy?, gotowa? | §2 |

Editor watch (not grep): stacked nouns, chains of *który*, English or Italian word order in Polish, calques
("robić sens", "na końcu dnia"), repeated openings, explanations that only restate the answer without a reason.

## 6. Formats

**Rule card** (1–3 sentences). Sentence 1: when. Sentence 2: the form. Sentence 3 (optional): the Polish trap.
> Przed nazwą miasta stawiamy *a*: *vado a Roma*, *abito a Torino*. Przed nazwą kraju stawiamy *in*: *vivo in Italia*.
> Po polsku w obu wypadkach mówisz „do” albo „w”, więc polski nie podpowie ci wyboru.

**`expl`** (after an error): the reason first, the correct form inside. ≤ 2 sentences, ≤ 200 characters.
> Miasto → *a*: *a Napoli*.
> Czynność trwa do dziś → *da*: *studio qui da due anni*.

**`hint`**: a question or pointer that does not give the answer: "Miasto czy kraj?" "Czy to nadal trwa?"

**Situation (`PS`, `PF`)**: one or two short sentences that set a scene and say what to communicate; never a sentence
to translate.
> Koleżanka pyta, od kiedy uczysz się włoskiego. Odpowiedz, że od dwóch lat.

**Gloss**: the plain Polish equivalent, 1–3 words, lower case: *szuflada*, *spóźnić się*.

**Intro card contrast**: "Po polsku *czekam na autobus*, po włosku bez przyimka: *aspetto l'autobus*."

**Interface**: imperative for buttons ("Sprawdź", "Dalej", "Uznaj moją odpowiedź", "Pokaż podpowiedź",
"Skopiuj dla Claude'a"), nouns for screens ("Dzisiaj", "Lekcje", "Powtórki", "Postęp", "Ustawienia").

## 7. Bad → good

| # | bad | good |
|---|---|---|
| 1 | Warto zauważyć, że przyimek „a” jest stosowany w przypadku nazw miast. | Przed nazwą miasta stawiamy *a*: *a Roma*. |
| 2 | Brawo! Poprawna odpowiedź. | ✓ |
| 3 | Niestety, to błąd. Poprawna odpowiedź to „in”. | Kraj → *in*: *in Spagna*. |
| 4 | Przyimek „da” posiada wiele znaczeń. | *Da* ma kilka znaczeń. Najczęstsze: „od”, „z” (skąd) i „u kogoś”. |
| 5 | W kontekście czasu przeszłego należy dokonać wyboru między „per” i „da”. | Gdy czynność trwa do dziś, wybierz *da*. Gdy się skończyła, wybierz *per*. |
| 6 | Czy użyłeś przyimka „di”? | Sprawdź, czy po *parlare* stoi *di*. |
| 7 | Przetłumacz: „Myślę o tobie”. | Powiedz komuś, że często o nim myślisz. (*pensare / spesso / te*) |
| 8 | Stato in luogo: a + città. | Gdzie jestem? W mieście → *a*: *sono a Milano*. |
