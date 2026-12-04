# L01 Italian review (difficulty rewrite), 2026-11-20

Files: `banks/grammar/L01.jsonl` (61 items), `banks/rules/L01.json`, `banks/explain/L01.json`.
Checked against DIFFICULTY.md, FORMATS §0–§2, GROUND_TRUTH rows di.* (2–10), a.city, a.age, q.a, da.org, da.adv,
in.country, in.lang, in.season / in.season.rev, con.comp, q.con, su.topic, per.rec, purpose.per, mat.di, cont.di,
purpose.da, pattern.a, cont.vs.purpose, quality.con, q.place.mix, v.telefonare, v.dare, v.scrivere, pl.o.map,
pl.z.map, pl.dla.map.

- Items checked: 61 (plus the rule card with its induction and the explanation).
- Items changed: 11 / 61 = **18 %**.
- DIFF findings: 4 / 61 = **6.6 %** (below the 10 % return threshold).
- Checkers after the fixes: check_bank 0, check_style 0, check_lexicon 0, check_difficulty 0 errors
  (5 D-HINT warnings left, see "Open doubts").

## Items

| id | before | after | reason |
|---|---|---|---|
| L01-006 | 6 variants | + *Domani chiamo Sara, sorella di Paolo.* | PS variants complete (8) |
| L01-007 | variants `[]` | `["della"]` | *la chiave della casa* is also correct (uniqueness, 2) |
| L01-017 | MC *Ho fatto una foto ___ lui mentre dormiva sul divano.* di / con / a | *Sul telefono ho una foto ___ lui che dorme sul divano.* di / con / a; expl and hint adapted | Italian: *fare una foto a qualcuno* = photograph someone, so *a lui* was also correct (two right options). Without *fare*, *a* is wrong and stays as a tempting form |
| L01-020 | 6 variants | + *Io ho una sua foto.*, *Ho una sua foto, guarda.* | PS variants complete (8) |
| L01-021 | hint "…Spójrz na czasownik: ruch czy pochodzenie?" | "…Spójrz na czasownik przed luką." | DIFF (Q2): hint named the category that maps to *di* |
| L01-027 | 6 variants | + 3 (*vivo … adesso / ora*, *Io sono … vivo*) | PS variants complete (8) |
| L01-034 | hint "Pytasz o pochodzenie, a czasownik to *essere*." | "Spójrz na czasownik w nawiasie: ruch czy *essere*?" | DIFF (Q2): hint stated the answer category and the deciding verb at once |
| L01-040 | hint "Czy materiał zawsze wymaga *di*?" | "Spójrz na przyimek przed *legno*: z czego jest stół?" | DIFF (Q2/Q4): the hint told the learner the sentence is correct |
| L01-041 | hint "…Który przyimek podaje materiał?" | "…Sweter jest razem z wełną czy z niej zrobiony?" | DIFF (Q2): hint named the category; now points to the *con*-calque decision |
| L01-050 | variants `["D'"]`; expl *in estate* albo *d'estate* | variants `["D'", "Di"]`; expl adds full *di estate* | Uniqueness: the lesson teaches "full *di* is also correct" before a vowel; a learner who applies it must not be marked wrong. See doubt 1 |
| L01-061 | 3 variants | + *Scusate, di chi è la chiave?*, *Di chi è questa chiave qui?* | PS variants complete (8) |

## Check A (CORE-16, non-*di* answers presented before testing)

| item | form | where it is now presented |
|---|---|---|
| 002, 005, 056, 060 | *telefonare a*, *dare a*, *A chi?* | card (*telefono a Giulia*); explanation trap 4 now adds *do le chiavi a Marta*, *a chi scrivi?* |
| 003, 016, 018 | *per* + recipient | explanation trap 3 (*un regalo per te*); also A2 (*per te*) |
| 008, 043, 047 | *occhiali da sole*, *tazza da tè/caffè* | card (example + rule 3) and trap 2 |
| 009 | *in italiano* | A2 |
| 010 | *a ventidue anni* | **added** to trap 3 (*si è sposata a vent'anni*) |
| 011 | *un libro su Napoli* | **added** to trap 3 |
| 015, 019 | *una foto con lui* | card example and trap 3 |
| 022, 023 | *a* + city, *in* + country | card rule 2, explanation Zasada |
| 024, 030 | *da* after a motion verb | card rule 2 + contrast, explanation Zasada |
| 029 | Ø *dove sei?* | trap 4 |
| 035, 038, 039, 040, 041 | *in* + material | **added** to trap 1 (*un tavolo in legno*); before, only the item variants mentioned it, so SF L01-040 (ok) could not be judged |
| 036 | *camicie a righe* | **added** to trap 1 |
| 037 | *con la barba* | card rule 3, induction, trap 1 |
| 050 | *in estate / d'estate* | **added** to trap 5 |
| 057 | *Con chi?* | A2 (*con* + person) |

To keep the explanation within 350 words (now 349), I cut the examples out of the first paragraph of "O co chodzi",
shortened "Jak to jest po polsku", and swapped two "Przykłady" lines (*Chi è quel signore…* and the long Cracow
sentence, both already on the card) for *Sono di Cracovia.* Still 4 lines and 5 traps.

## Check B (uniqueness), items left unchanged

- L01-003 *Ho comprato un regalo ___ Luca*: *a Luca* is also correct Italian (dative), but it is not among the MC
  options (di / per / da). Among the options only *per* fits, so the item stays.
- L01-016 *Il pacco … è ___ te*: only *per* (no *di te*, *a te*, *da te* with *essere* here). OK.
- L01-030 *___ dove vieni a quest'ora?*: only *Da*. Literary/Tuscan *di dove vieni* (= *da dove*) is not standard and
  is not accepted, which agrees with GT q.place.mix.
- L01-028 / 031 / 058: context (accent, left jacket) excludes the other options.

## Check C/D

- Italian is correct and natural in all 61 items, in the card and in the explanation (articles, *d'* before vowels,
  accents, agreement *si è sposata*, *l'ha portato*, *l'ho trovato*).
- Blocked-phase GF/MC: 15/35 answers are *di* (43 %); boundary items are far above 1 in 5; every SF error is a
  calque or a form trap (Q3/Q4).

## Open doubts

1. L01-050 *Di estate*: accepted as a variant (unelided form; the lesson teaches that full *di* is correct before a
   vowel), but GT in.season lists only *d'estate*. *Di estate* is attested and grammatical but much rarer than
   *d'estate*. If the GT owner rejects it, delete the variant and add one line saying that *d'estate* is the fixed form.
2. Remaining D-HINT warnings (029, 033, 037, 039, 060) are binary/ternary "X czy Y?" hints that name both readings, in
   the style DIFFICULTY.md allows ("ruch czy pobyt?"). I left them.
3. L01-017 option *a* is a weaker competitor now (it is right only with *fare una foto a*). It stays as a form a learner
   who has heard *fare una foto a* may choose; L02 can pick it up.
4. L01-025 contains the correct *da due anni* (not taught until L03). It is correct, so the SF still has one error,
   but a learner may suspect it.

## Second pass 2026-11-20: converted items (GF → SF/PS) and `tr` check

Reviewer: Italian reviewer (not the author). Checked the 11 converted items (L01-001, 007, 009, 018, 025, 030, 031, 037,
039, 044, 051) on all six points, and `tr` of all 55 items for meaning. Changed 5 of 11 converted items (45 %), plus
1 `tr` elsewhere. DIFF: 3 of 11 (025, 031, 044), all fixed here.

| id | before | after | reason |
|---|---|---|---|
| L01-025 | SF ok *Da dove vieni a quest'ora? Sei tutto bagnato.* | SF ok *Da dove arrivi così tardi? La cena è già fredda.* | DIFF (Q4): the sentence was word for word the explanation example (*Da dove vieni a quest'ora?*) and the same frame as L03-037: a free point by recall. New verb (*arrivare*) needs the rule "motion verb → *da*" (shown in the explanation, Q6b). |
| L01-030 | tr "Zimno jest: włóż wełniany szalik od babci." | "Zimno jest: załóż wełniany szalik, który dała ci babcia." | meaning of *che ti ha regalato la nonna* kept; error *con lana* kept (see below). |
| L01-031 | hint "Polskie „w” nie zawsze daje *in*. Czy paski to tu miejsce?" | "Sprawdź oba przyimki w zdaniu. Który z nich naprawdę mówi o miejscu?" | DIFF (Q2): the hint said that *in* is the wrong one, i.e. located the error. Now it points at the contrast with the correct *in ufficio*. |
| L01-044 | hint "Na jaką literę zaczyna się *oro*?" | "Sprawdź przyimek i słowo, które stoi zaraz po nim." | DIFF (Q2): named the elision rule one-to-one, answering the judgement. |
| L01-051 | PS *Con chi vai al cinema stasera?* (cue *cinema*) | PS *Con chi vai a Roma domani?* (cue *Roma*) | Q6b: the model answer needed the articulated *al cinema* in lesson 1 (articles + mergers not taught yet). *a* + city is certain A2. Hint adapted. |
| L01-041 | tr "Poproszę szklankę wody." | "Przyniesie mi pan szklankę wody?" | *Mi porti…?* is a question to someone (waiter, Lei); same wording as the explanation example. |

### Specific questions

- **030 *sciarpa con lana***: a real Polish error. *Z* → *con* is the first equivalent a Pole learns (*caffè con latte*,
  *con la barba*), and the card itself contrasts *con la barba* / *di lana*. The other realistic calque, *z* → *da*
  (*borsa da pelle*), is already the error in L01-034, so *con* keeps the SF errors varied. Kept; variant *in lana* correct.
- **031 *camicie in righe***: a real Polish error (*w paski* → *in*); *a righe* is shown in the explanation traps
  (Q6b ok). Kept; only the hint changed.
- **044 hint**: yes, too revealing; replaced (see table).
- 001, 007, 009, 018, 037, 039: preposition, uniqueness/variants, Italian and `tr` correct. 009 (*a ventidue anni*) and
  018 (*a Milano*) rest on the explanation (*si è sposata a vent'anni*) and on certain A2 (*a* + city).
- `tr` of the other 49 items: meaning matches the Italian. (020 *viene* → "przyszła" is free but correct in context.)

### Open doubt

- L01-051 hint ("Ktoś pojedzie razem z kolegą czy coś do kogoś należy?") is a binary "X czy Y" hint in the allowed
  style, but the Polish editor may want to smooth it.
- Remaining D-HINT warnings (024, 028, 032, 034, 054) are on non-converted items and were left as in the first pass.
