# L08 difficulty + Italian review (in progress)

Reviewer: Italian reviewer (not the author). Files: banks/grammar/L08.jsonl (58 items), banks/rules/L08.json, banks/explain/L08.json.
GT rows used: tra.pos, tra.fut, tra.group, tra.range, tra.pron, tra.choice, q.fra, q.per, q.da, in.within, per.dur, da.pers.pron, a.hour, loc.dopo.
Batch 1 (001–058 read in one pass; fixes applied in one script, see table below).

## Summary
- Items checked: 58 (+ rule card, 4 card examples, explanation with 6 examples). Card and explanation: no change needed (tra/fra, *me* after preposition, *da noi*, *chi di/tra voi*, *dopo*, *in* + time taken, *per la camera* all correct).
- Items changed: 14 / 58 = 24 %. DIFF findings: 5 / 58 = 8.6 % (under the 10 % threshold).
- Checkers: check_bank 0, check_style 0 (3 files), check_lexicon 0 errors (warnings = Polish SI options, false positives), check_difficulty 0.

## Changes
| id | before | after | reason |
|---|---|---|---|
| 009 | SI *Ho finito il progetto in due settimane* (opt. "będzie gotowy za dwa tygodnie") | *Da qui si arriva al mare in mezz'ora.* / "to długość drogi nad morze" vs "ktoś będzie nad morzem za pół godziny" | DIFF Q2/SI: the past tense alone ruled out the future option (hint even said "look at the tense"); now only *in* vs *tra* decides |
| 010 | SI *Il corso finisce fra un mese* / "nie, skończył się miesiąc temu" | *Mia sorella va in Spagna fra un mese.* / "zacznie się dopiero za miesiąc" vs "potrwa miesiąc" | DIFF Q3: present tense killed the past distractor; now a real *fra/per* (za/na) contrast |
| 020 | variants: dopo / due giorni dopo | + *siamo arrivati a Bari in due giorni* | uniqueness: *in due giorni* (journey length) is also a correct fix; expl updated |
| 022 | PS variants present only | + *Finirò…* future variants | uniqueness |
| 026 | CT line 2 *Parto ___ una settimana: poi torno a casa e ricomincio a lavorare.* | *…: ho solo sette giorni di ferie.* | uniqueness: old line 2 also allowed *tra* (leave in a week, then come home) |
| 030 | SF *Questa cosa resta tra di noi, va bene?* | *In ufficio tra di noi ci diamo tutti del tu.* | frame *resta tra noi* used 3× + card; new sentence is the most natural *tra di noi* context |
| 031 | *Chi da voi parla tedesco?…* | *Ragazzi, chi da voi parla tedesco?…* | without the vocative, *chi, da voi, parla tedesco?* ("who at your place") is marginally grammatical; vocative makes *da* clearly wrong. Variants tra/fra/di kept |
| 033 | variants | + *Nessuno dei miei colleghi parla il tedesco / sa parlare tedesco* | uniqueness |
| 035 | GF *Il negozio è chiuso ___ l'una e le quattro* | *In ufficio pranziamo sempre ___ l'una e le due.* | DIFF: verbatim copy of an explanation example (answer from memory, not decision) |
| 039 | SF *tra le sei a le sette* | *tra le sei alle sette*; variants + *dalle sei alle sette* | three SF items had the same bare *a* calque (004, 039, 044); this one now tests the realistic merger with *dalle… alle…* |
| 048 | hint "Czy powtórzone brzmienie to błąd gramatyczny?" | "Sprawdź przyimek przed *tre anni*." | DIFF Q2: hint revealed the answer (ok=true, euphony only) |
| 049 | PS daughter finishes school in 3 years | brother marries in 3 months (*fra tre mesi*) | DIFF: near-copy of SF 048 right before it (same subject, verb, *tre anni*) |
| 051 | *___ quanto tempo vivi in questa città? Ti piace?* | *…? Parli già benissimo l'italiano!* | uniqueness: *Per quanto tempo vivi…?* (how much longer) was also possible |
| 057 | variants | + *Da quanto vivi / Da quando abiti / Da quando vivi a Milano?* | uniqueness (*da quando* is L03) |

## Author doubts (resolved)
- 020 *fra due giorni* in past narrative → *dopo*: correct; added *in due giorni* as a valid fix.
- 019 *Il pacco arriva in due giorni*: natural (delivery time), ok=true kept; *in* + time taken is on the explanation (*il pacco arriva in due giorni*).
- 031 *Chi tra/di voi*: both standard; *di* is the most frequent, both in answer/variants. Fixed ambiguity (above).
- 033 *Nessuno dei miei colleghi*: correct, in variants.
- 030 *tra di noi*: Treccani "meno bene" but correct (GT tra.group); ok=true kept, sentence replaced.
- 013 *entro venti minuti*: correct Italian, harmless as variant; kept.
- 036 *verso mezzogiorno*: correct, kept as variant.
- 026 CT tra/per: fixed (above).
- 053/058 *Per quanto tempo* / Ø: both standard (GT per.dur variant without *per*); Ø kept in CT 058 variants; MC 053 does not offer Ø, so no issue.
- SF calque 004/039/044: varied 039 (above); 004 (places) and 044 (persons) keep the bare *a*, which is the core Polish trap named on the card.

## Open doubts
- 029 MC *esco ___ i miei amici* (con/tra/da): *tra* is a weak distractor (Q3); *da* (calque *z*) carries it. Kept.
- 014 *Il treno parte in cinque minuti*: some speakers say it colloquially (anglicism); standard is *tra*. Not added as variant; MC expl treats *in* as wrong. Low risk.
- 038 SF ok=true (*tra le dieci e mezzogiorno*) and 055 (*Da quanto tempo aspetti*) are close to free points; acceptable given 8/8 SF balance.
