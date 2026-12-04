# L21 s3b: Italian review (second agent)

Reviewer: Italian reviewer (did not write these items). Started 2026-11-27.
Files: banks/grammar/L21.jsonl (67 items), banks/rules/L21.json, banks/explain/L21.json.

## Findings and fixes

| id | finding | before | after |
|---|---|---|---|
| L21-009 | tr gendered the speaker female (*chodziłyśmy*, from *siamo andate*); hint half-explained the meaning | `… siamo andate a scuola insieme.`; hint „Znajomość zaczęła się w szkole. Spójrz na *conosco*.” | `… abbiamo fatto le elementari insieme.`; hint „Spójrz na czasownik *conosco*.”; tr neutral plural |
| L21-053 | DIFF-free but tr did not match the Italian (*ho imparato a guidare a diciotto anni* → „jeżdżę od osiemnastki”) and was gender-marked | `– Ormai tanti anni: ho imparato a guidare a diciotto anni.` | `– Ormai tanti anni: la mia patente è quasi scaduta.`; tr matched |
| L21-056 | DIFF Q2: the reply *Due giorni fa* printed *fa*, so it pointed at the option *Quanto tempo fa* | `– Due giorni fa.` | `– Due giorni, forse tre.`; tr and expl adjusted (decision now rests on single past event *ha chiamato*) |
| L21-010 | uniqueness: *Sono in questa azienda da cinque anni* is natural for „jesteś w tej firmie” | 4 variants | + `Sono in questa azienda da cinque anni.` |
| L21-036 | uniqueness: future *Sarò a casa fra un'ora*, inverted order | 5 variants | + `Sarò a casa fra/tra un'ora.`, `Fra un'ora arrivo a casa.` |
| L21-045, 046, 047 | uniqueness: bare duration is standard Italian (*restano da noi tre notti*, *ha chiuso la piazza due giorni*, as GT per.dur.rev) | no variant | variant `Ø` |
| L21-052 | uniqueness | 2 variants | + `Vorrei prenotare una camera per quattro notti, per favore.` |
| L21-061 | uniqueness (colloquial) | 4 variants | + `Da quanto abiti qui?` |
| rules/L21 rule[2] | Polish claim wrong: „przez dwa lata” and „od dwóch lat” differ in preposition and case, not „tylko przyimkiem” | „różnią się tylko przyimkiem” | „brzmią podobnie, a znaczą co innego” |
| rules/L21 induction q1 | Q3: option *Ti aspetto un'ora fa* is filler nobody picks | da / per (past) / *un'ora fa* | da / *Ti ho aspettato per un'ora* / *Ti aspetto per un'ora* (Polish „przez”) |
| explain/L21 Pułapki 3 | too strong: with negation *da* + passato prossimo is the most common form (*non l'ho visto da un anno*) | present only | + one sentence on passato prossimo with negation (trimmed to stay at 450 words) |

## Checked and confirmed (no change)
- All 67 items: answers and variants agree with GT (da.dur.rev, per.dur.rev incl. Ø, in.dur.rev, fra.fut.rev incl. *tra*, fa.ago, per.plan, q.time.mix). Articles, accents, agreement (*è partita*, *siamo arrivati*, *ho giocato*), apostrophes (*un'ora*, *mezz'ora*, *ottant'anni*, *quarto d'ora*) correct. Every ok=true SF is correct Italian; every ok=false has one error. All `tr` match the Italian meaning (053 and 056 fixed).
- Second look: L20-028, 050, 051, 052 (in.part / in.season.rev) and L17-037 (attraverso) do not touch L21 content: no overlap of items, rule card or explanation with them; L21 does not teach *nel pomeriggio*, seasons or *attraverso*. No change.

## Summary
- Checked: 67 grammar items, rule card (3 lines, 4 examples, induction 2 q + 3 rule_options), explanation (5 sections).
- Items changed: 11 of 67 (16 %): 009, 053, 056 (content), 010, 036, 045, 046, 047, 052, 061 (variants only). Rule card 2 edits, explanation 1.
- DIFF findings: 1 of 67 (056), about 1.5 %; below 10 %, batch does not go back.
- Checks: check_bank 0 errors, check_style 0, check_lexicon 0/0 (jsonl; the script cannot read the rules/explain json files), check_difficulty 0 errors.

## Doubts
- 020, 021 (*in* gap): *dopo mezz'ora / dopo pochi minuti* is grammatical and could be typed by a learner; not added as variant (meaning shifts to „after”), the sentences rely on *ci hanno messo poco* and *ha riparato*.
- 064 line 1: *ha letto il libro per due giorni* is possible but marked; *in* is the intended telic reading.
- Induction q2 *Arrivo in due giorni* (as „within two days”) is used loosely in speech (*ti chiamo in un'ora*); *fra* remains the correct answer for „za dwa dni”.
- 006 *dal tre anni* is an article-merger error rather than a Polish calque; kept as a form trap (Q1.4).
- 032 *comincia in dieci minuti* is regionally heard; kept as a distractor.
