# L20 S3b: Italian review (second agent, not the author)

Files: banks/grammar/L20.jsonl, banks/rules/L20.json, banks/explain/L20.json, banks/drip/loc.prima.di.jsonl


| id | finding | before | after |
|---|---|---|---|
| L20-004 | DIFF Q2: hint points to a word not in the sentence (*notte*), i.e. to the distractor's logic | „Porównaj *mezzanotte* i *notte*.” | „Co dokładnie oznacza *mezzanotte*?” |
| L20-008 | ITA variants | 8 variants | + *A Pasqua vado al mare con i miei.*, *Vado al mare con la mia famiglia per Pasqua.* |
| L20-016 | DIFF Q2: „Pamiętaj o formie przyimka przed liczbą” says the slot needs an articulated form | that hint | „Pomyśl, co stoi przed *1999*.” |
| L20-018 | ITA uniqueness: *Ogni mattina prendo sempre…* is a correct fill (cf. 026 accepts *oggi/questo*) | V: La, Alla | + Ogni |
| L20-020 | ITA uniqueness: *ogni notte dormo bene* | V: la | + ogni |
| L20-025 | DIFF Q2: „po włosku przed *sera* coś stoi” answers the Ø question | that hint | „Porównaj polskie „wieczorem” z włoskim *sera*.” |
| L20-028 | ITA/GT: *di pomeriggio* is an accepted GT variant of in.part (Treccani; „Di pomeriggio ho una lezione.”), so *il medico passa di pomeriggio* is not wrong; MC had two defensible answers | nel / di / in | nel / a / in (*a* = overgeneralised *a mezzogiorno*) |
| L20-030 | ITA variants | | + *visita medica* forms (3) |
| L20-031 | ITA variants: *lavorare da casa* is the usual phrase for remote work | 3 variants | + 4 *da casa* variants |
| L20-038 | DIFF Q2: „Jak wygląda przyimek przed *sei*?” presupposes a changed form | that hint | „Spójrz na liczbę *sei* w nawiasie.” |
| L20-043 | DIFF Q3: *di mese di agosto* is filler | nel / in / di | nel / in / a |
| L20-050 | ITA uniqueness: bare *nella primavera* is attested (literary/marked, cf. Treccani *nell'inverno*), so not a safe wrong option; Ø is the real Polish calque (*wiosną*) | In / Nella / Alla | In / Ø / Alla |
| L20-051 | ITA uniqueness (*Nell'estate* attested) + DIFF Q2: hint „Porównaj z *nel 1990*” refers to a word outside the sentence and tells the learner the article form is not the one | In / Nell' / Alla; hint as before | In / Nel / Alla (form trap: overgeneralised *nel*, no elision); hint „Co następuje po luce: *estate*?”; expl adjusted |
| L20-052 | ITA: SF marked bare *Nell'inverno* as an error; Treccani lists *d'inverno, in inverno, nell'inverno*, so the "error" is defensible Italian (the author's doubt confirmed) | `Nell'inverno le giornate sono corte e fredde.` (ok=false) | `Nel inverno le giornate sono corte e fredde.` → *In inverno* (var. *D'inverno*, *Nell'inverno*); same real error (overgeneralised *nel 1990*) but unambiguously wrong |
| L20-054 | DIFF Q2: same "coś stoi" formula as 025 (answers Ø); ITA variants | hint as 025 | „Spójrz na *estate* w nawiasie.”; + 3 word-order variants |
| L20-055 | ITA uniqueness: *questo giovedì va dal dentista* | V: [] | + questo |
| L20-058 | DIFF Q2: repeated formula „Które słowo mówi, jak często?” (= 031) | that hint | „Spójrz na *mangiamo sempre*.” |
| L20-060 | DIFF Q3: *a giovedì* is filler (the author's doubt); Ø is this lesson's real competitor and wrong here (*ogni settimana*) | il / in / a | il / in / Ø |
| rules/L20 rule[0] | ITA clarity: *nel mese di maggio* was listed as an example of "rok i wiek" | „rok i wiek *nel* (*nel 1990*, *nel mese di maggio*)” | „rok, wiek i *mese di* dostają *nel* (…)” |
| rules/L20 rule[1] | ITA/Q6b: card said *nel pomeriggio* = today only, but SF 045 (ok=true) has *l'8 marzo nel pomeriggio*; the learner would read 045 as wrong. GT note: *nel* = a determined afternoon | „dzisiejsze popołudnie to *nel pomeriggio*” | „konkretne popołudnie (dziś, 8 marca) to *nel pomeriggio*” |
| explain/L20 Pułapki 2 | ITA: „*Nell'inverno* powiesz tylko z określeniem” is too strong (attested bare); now supports new 052 | „in inverno, nie nell'inverno. Nell'inverno powiesz tylko z określeniem…” | „…*nell'inverno* spotkasz głównie z określeniem… Nigdy *nel inverno*: przed samogłoską jest *nell'*.” |
| explain/L20 Pułapki 3 | ITA/Q6b: same as rule[1] | „mówi o dzisiejszym popołudniu” | „mówi o konkretnym popołudniu, najczęściej dzisiejszym” |

Checked without change (Italian, uniqueness, competitor, tr): 001–003, 005–007, 009–015, 017, 019, 021–024, 026, 027, 029, 032–037, 039–042, 044–049, 053, 056, 057, 059, 061–071. Every `tr` matches the Italian.

## Drip loc.prima.di
Checked 10 (IC + 9 scored): no changes. PI 002–004 have one fitting option each (*prima del pranzo di Natale*, *prima della riunione del lunedì*); PC 005 accepts *prima di / del pranzo*; GF 007/008 need *di* vs *della*; PF 009 variants complete; FX 010 single error. All `tr` correct.

## Summary
- L20 grammar: 71 checked, 18 changed (25 %): 004, 008, 016, 018, 020, 025, 028, 030, 031, 038, 043, 050, 051, 052, 054, 055, 058, 060. Rule card 2 lines, explanation 2 traps.
- DIFF: 9 of 71 (12.7 %): 004, 016, 025, 038, 054, 058 (hints), 043, 060 (filler distractors), 051 (hint + option). Above 10 %, but all are hint/distractor polish on a pass that was otherwise strong; no answer-key errors in the author's new items.
- ITA (content): 028 (*di pomeriggio* is a GT variant, MC had two correct answers), 050/051 (*nella primavera / nell'estate* attested, not safe wrong options), 052 (SF marked attested *nell'inverno* as wrong → now *nel inverno*), card/explanation said *nel pomeriggio* = today only, contradicting ok=true 045 (*l'8 marzo nel pomeriggio*); variants 008, 018, 020, 030, 031, 054, 055.
- Drip: 0 of 10 changed.
- Checks (4 files): check_bank 0, check_style 0, check_lexicon 0/0, check_difficulty 0/0.

## Author doubts answered
- 002/033 *mezzanotte e mezza / mezzogiorno e mezzo*: correct and natural; the card's bare *a mezzogiorno* covers it.
- 052: confirmed as a problem, fixed (see table).
- 050: *a primavera / di primavera* correct; now not offered (options In / Ø / Alla).
- 060: *a* was filler, replaced by Ø.
- 026/027: *il pomeriggio* not accepted; context (*oggi*, *è rotta*) signals today, as the GT note asks. See open doubt.

## Open doubts
- 026/027 GF: in speech a native might also say *il pomeriggio* for today after *oggi*; GT lists it as a variant of in.part. Kept unaccepted because the item's purpose is the today/habit contrast; if the learner reports it, add *il* as a variant.
- 057 *___ venerdì sera siamo andati*: in a narrative sequence *il venerdì sera* can mean "that Friday"; in this isolated sentence Ø is the natural reading.
- 005 *Capodanno* translated as „Sylwester”: the dinner *a Capodanno … fino a tardi* is the 31 December dinner in common usage; acceptable.
