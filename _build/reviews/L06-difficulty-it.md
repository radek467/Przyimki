# L06 (su): Italian review after the difficulty rewrite

Reviewer: Italian reviewer (not the author). Files: `banks/grammar/L06.jsonl`, `banks/rules/L06.json`,
`banks/explain/L06.json`. GT rows used: su.surface, su.topic, su.media, su.ratio, su.place, su.road, su.vehicle,
q.su, v.salire.su, v.scendere.da, v.parlare.di, v.essere.accordo, in.vehicle, place.street, geo.island.small/big,
a.meal, q.a.


## Summary

- Items checked: 60 (plus rule card and explanation).
- Items changed: 19/60 = 32 % (prompt/answer rewritten: 6; hint/expl/variants only: 13).
- DIFF findings: 11/60 = 18 % (above the 10 % threshold): 003, 029, 036, 038, 039, 041 (uniqueness), 046, 047,
  048, 049, 050. Most are hints that named the decisive feature ("no *un* before the noun" maps one-to-one to *in*
  in this lesson, Q2).
- Checkers: check_bank 0, check_style 0, check_lexicon 0 (jsonl), check_difficulty 0.

## Changes

| id | before | after | reason |
|---|---|---|---|
| 003 | SF `Tengo sempre le medicine su un cassetto in bagno.` (ok=false) | SF `Ho lasciato il telefono in una sedia in cucina, vicino alla finestra.` → *su una sedia* | DIFF Q3/Q4: no Pole writes *su* for "w szufladzie"; free point. New error is the L04 overgeneralisation (*na Sycylii* → *in*), with a correct *in cucina* next to it. |
| 016 | MC `Cerco ... ___ Google` (su / in / da) | MC `Hai visto il nuovo video ___ Marco su YouTube? L'ha girato lui a Napoli.` → di (di / su / da) | Correctness doubt: *cercare in Google* is rare but not clearly wrong, so *in* is not a safe distractor. New item: lesson preposition is the wrong answer (author vs topic, GT di.poss / su.topic note). gloss *video*. |
| 017 | SF `Ho letto questa notizia in Facebook` (ok=false) | SF `Non ho ancora risposto Marco su Facebook, lo faccio stasera.` → *a Marco* | *in Facebook* is non-standard but I am not certain it counts as an error for every native; replaced with a certain error (Polish dative → Ø; GT v.rispondere, L02 card *a* + recipient). *su Facebook* stays as a correct choice in the sentence. |
| 018 | hint "Czy włoski też potrzebuje tu przez?" | neutral hint; expl adds *per WhatsApp* is also used | *mandare per WhatsApp* is standard Italian; the hint implied it was wrong. |
| 012 | variants | + `Mia sorella sta scrivendo la sua tesi su Caravaggio.` | completeness |
| 020 | variants | + `I libri li compro solo in internet.` | GT su.media variant *in internet* |
| 029 | hint "Przed spiaggia nie ma una ani questa." | "Chodzi o konkretną plażę czy o plażę jako miejsce…" | DIFF Q2 (hint = rule-to-answer) |
| 036 | hint "Przed balcone nie ma un ani questo." | neutral; expl adds *sul balcone* also correct | DIFF Q2; GT su.place note |
| 038 | hint "W podpowiedzi spiaggia stoi bez una." | neutral | DIFF Q2 |
| 039 | CT line 2 `Lavoro ___ un'isola molto piccola da tre anni.` → su | `Lavoro ___ una nave da tre anni.` → su | Uniqueness: *in un'isola* is also used by natives, so *in \| in* would be correct. *su una nave* (on board) is safe. DIFF (hint named "una"). |
| 041 | MC `c'è olio ___ questa strada` (su / in / a) | `Rallenta: c'è olio ___ questo ponte, è pericoloso.` | Uniqueness: *in questa strada* (= in this street) is not clearly wrong; *in questo ponte* is. Also removed the *quella curva / questa strada* clash. |
| 046 | hint "Przed autobus nie ma un ani questo." | "jakim środkiem transportu, a nie: w którym autobusie" | DIFF Q2 |
| 047 | MC `Domani vado a Torino ___ treno o in macchina?` hint "Spójrz na … in macchina" | `Domani andiamo a Torino ___ treno o con la macchina di Luca?` | DIFF Q2: the parallel *in macchina* and the hint gave the answer; *con la macchina* now makes *con* a live competitor. Also "vado … o …?" as self-question was odd. |
| 048 | hint "Przed treno nie ma un ani questo." | "sposób podróży, nie konkretny pociąg" | DIFF Q2 |
| 049 | hint "Przed autobus stoi un." | "Chodzi o jeden, nieokreślony autobus." | DIFF Q2 (milder) |
| 050 | variants incl. `Già sono in treno.`, `Sono in treno già.`; hint about missing *un* | variants: `Sono già sul treno.` only; neutral hint | unnatural word orders removed; DIFF Q2 |
| 051 | prompt "wsiadasz przez pomyłkę" (present) vs past answer | "Wyjaśnij, co poszło nie tak: zły autobus." | Polish prompt tense did not match answer; no gender marking |
| explain | "Duża wyspa to in…, mała to a Capri" | "zwykle" added | GT geo.island.small note: size is not an absolute rule |
| explain | "Wsiadasz su" | "Wsiadasz su albo in" | GT v.salire.su: *salire in* is standard |

## Checked and kept (author doubts)

- 001/003(old)/006 *in un cassetto*: correct (*nel cassetto* more frequent, but *in un cassetto* is fine).
- 011 *un film di guerra* (ok=true): standard genre phrase; GT su.topic note.
- 035 *su quest'isola* (ok=true): standard. Correct sentence, so the *in* alternative does not matter for an SF.
- 036 *in balcone* (ok=true): GT su.place note.
- 040/042/045 *in strada* + *per strada*: GT place.street and su.road note; variants present.
- 051/052 *salire in*: accepted as variant (GT v.salire.su).
- 054 `___ quale argomento fai la presentazione` → Su: *fare una presentazione su* is the standard frame; kept without *Di*.

## Open doubts

- 049 `Ho dimenticato l'ombrello su un autobus.`: correct, but *sull'autobus* is what people say; *in un autobus*
  would also be correct (no issue for an ok=true SF).
- 037 `Ti aspetto su una panchina`: grammatical but a little bare; variants with *seduto/seduta* accepted.
- 016: *il video di Marco* with "l'ha girato lui" is author by context; a self-made video *su Marco* is
  theoretically possible but the context makes *di* the only natural reading (same logic as CT 014).
- Rule card text claims *su* only before *un/questo*; that is a teaching simplification until L10 (articulated forms),
  not a full rule of Italian.

## Second look (2026-11-21, second Italian reviewer)

Scope: only the items the first reviewer changed (table above): 003, 012, 016, 017, 018, 020, 029, 036, 038, 039,
041, 046, 047, 048, 049, 050, 051 (17 items), on the six points (GT preposition, uniqueness, Q6b, Italian, DIFF, `tr`).

- Changed: 2/17 = 12 % (variants only). DIFF findings: 0.

| id | before | after | reason |
|---|---|---|---|
| 029 | GF `… passo tutte le domeniche ___ spiaggia …` → in, variants [] | variants `sulla` | Uniqueness: *sulla spiaggia* is correct (GT su.place); the learner must not be marked wrong for it. Not required by Q6b, only accepted. |
| 046 | GF `Ogni mattina vado in ufficio ___ autobus` → in, variants [] | variants `con l'` | Uniqueness: *vado in ufficio con l'autobus* is standard colloquial Italian (same logic as the *con il treno* variants of 048). |

Confirmed without change: 003 (*su una sedia*; *in cucina* correct), 012, 016 (*di* = author by context; *su* /
*da* real competitors), 017 (one error, *rispondere a*; *su Facebook* correct), 018 (*su WhatsApp* correct, *per* also
fine), 020, 036, 038, 039 (*lavorare su una nave* standard; *in una nave* not), 041 (*su questo ponte* unique),
047, 048, 049 (*su un autobus* correct though less frequent than *sull'autobus*/*in autobus*), 050, 051.
All `tr` match the Italian.

Checkers after the change: check_bank 0, check_style 0, check_lexicon 0, check_difficulty 0.
