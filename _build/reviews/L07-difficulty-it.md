# L07 (per): Italian review + difficulty check

Reviewer: Italian reviewer (did not write the files), 2026-11-21. Files: `banks/grammar/L07.jsonl` (69 items),
`banks/rules/L07.json`, `banks/explain/L07.json`. GT rows: per.dest, per.rec, per.dur (var. Ø), per.thank (var. di),
per.opin, per.chan (var. via email), per.cent, q.per; plus da.org, da.pers.pron, in.vehicle, su.ratio, a.city,
pl.dla.map, pl.za.map.

## Summary

- Items checked: 69 (plus rule card and explanation).
- Items changed: 13/69 = 19 % (prompt/answer rewritten: 10; hint/expl/variants only: 3).
- DIFF findings: 6/69 = 8.7 % (below 10 %): 012, 056, 061, 062, 063, 065.
- Uniqueness fixes (a second preposition was correct): 003, 008, 009, 018. Q6b fix: 010.
- Checkers: check_bank 0, check_style 0, check_lexicon 0 errors (warnings only: *email*, *sessant'*), check_difficulty 0.

## Author doubts, answered

| id | doubt | verdict |
|---|---|---|
| 008 | *il treno per/da Roma* | Real problem. Line 2 (*mia sorella scende adesso*) also fits *per Roma*: she can get off a train to Rome at an intermediate stop. Line 1 also allowed *da* (boarding in Rome). Rewritten so that the direction is fixed by the context (*vado da lei* / *viene da me*, sister lives in Rome). |
| 044 | *Per me* / *A me* | No problem. *A me questo caffè è troppo forte* is not standard without a verb like *sembra*; *Secondo* is already a variant. Line 2 *vieni con me?* is odd after *ho fatto il caffè*. Kept. |
| 011 | *regalato a / per Paolo* | No problem. *Regalare qlco. a qlcu.*; *ho regalato una sciarpa per Paolo* is not standard. Kept. |
| 012 | weak distractor *con te* | Agreed (DIFF Q3). Note: adding *a* to the old frame is impossible, because *ho comprato questo libro a te* is grammatical (dative of advantage). Rewritten as *Tieni, questo libro è ___ te*, options per / di / a (*di* = the L01 owner overgeneralisation; *è a te* is wrong). |
| 032 | *Grazie per / di tutto* | MC options are per / a / con, so *di* is not on offer: unique. *Con* is a weak distractor (minor Q3), left as is; *a* is the real competitor (*grazie a*). |

## Changes

| id | before | after | reason |
|---|---|---|---|
| 003 | MC `Ho comprato due biglietti ___ Venezia: partiamo sabato mattina.` | `Ho prenotato online due biglietti ___ Venezia: partiamo da Bologna sabato mattina.` | Uniqueness: *ho comprato due biglietti a Venezia* (= bought in Venice) was grammatical, and *a* is an option. |
| 008 | CT `Questo è il treno ___ Roma: salgo e parto subito. / … mia sorella scende adesso.` | `Mia sorella abita a Roma: domani vado da lei, il treno ___ Roma parte alle nove. / … domani viene da me, il treno ___ Roma arriva alle nove.` | Uniqueness (see above). |
| 009 | CT `Domani parto ___ Torino con il primo treno. / Domani vado ___ Torino …` | `Domani parto ___ Torino: ho un colloquio lì alle undici. / Domani vado ___ Torino: …` | Uniqueness: *parto da Torino con il primo treno* was correct. *Lì* fixes Turin as destination. |
| 010 | GF `… ho dato le chiavi di casa ___ mia vicina.` → a | `… ___ mia sorella.` → a | Italian: *vicina* is not a family noun, so standard Italian needs *alla mia vicina* (articulated form, Q6b). |
| 012 | MC `Ho comprato questo libro ___ te …` (per / con / da) | `Tieni, questo libro è ___ te: so che ti piacciono i gialli.` (per / di / a) | DIFF Q3 (see above). |
| 018 | CT line 1 `Ho un regalo ___ Anna: è nella mia borsa.` | `Ho un regalo ___ Anna: glielo do stasera.` | Uniqueness: *un regalo da Anna* (= from Anna) was possible. |
| 053 | variants [] | `via | in`; expl mentions *via posta* | GT per.chan variant (*via*). |
| 055 | expl "*Per* stoi tylko w *per cento*." | "*Per* stoi w procencie, tuż po liczbie → *il trenta per cento*." | The old wording taught "cento → per", which 056 now contradicts. |
| 056 | MC `… il biglietto costa il trenta ___ cento in meno.` → per (per / su / di) | `Novanta studenti ___ cento hanno superato l'esame di inglese.` → su (su / per / di) | DIFF one test: *___ cento* is answerable from the title. New boundary item: noun between number and *cento* → *su*; *per* (cued by *cento*) is the real trap. Explanation traps now name *novanta su cento*. |
| 061 | hint "Porównaj słowa po lukach: *cento* i *dieci*." | "W którym zdaniu podajesz procent, a w którym liczysz pytania z testu?" | DIFF Q2: hint mapped word → answer, and the mapping is false (*tre domande su cento*). |
| 062 | GF `___ quanto tempo abiti a Milano? – Da due anni, …` | `___ quanto tempo abiti a Milano? Conosci già tutte le strade!` | DIFF Q2: the reply printed the answer (*Da*). Tense of *abiti* now decides. |
| 063 | MC `___ chi scrivi? – A mia sorella, …` | `___ chi telefoni così tardi? È già mezzanotte.` (A / Da / Per) | DIFF Q2: reply printed *A*. Without the reply, *Per chi scrivi?* (for which paper) would be correct, so the verb changed to *telefonare*. |
| 065 | MC `___ chi sono questi fiori? – Per mia madre, …` | `___ chi sono questi fiori? – Oggi mia madre compie sessant'anni.` | DIFF Q2: reply printed *Per*. The birthday reply rules out *Di chi*. |

Checked and kept without change: 001–002, 004–007, 011, 013–017, 019–052, 054, 057–060, 064, 066–069; rule card and
explanation correct (one explanation sentence on *un biglietto per Firenze* dropped to stay within 350 words; the card
still has it). Q6b: every non-*per* answer is on the card/explanation (*a* after andare/arrivare/dare/telefonare,
*da* ongoing / *da me* / *treno da*, *in* completion / vehicle, *grazie a*, *di* after *per cento*, *su* ratio) or in
L01–L06. Q11 mix OK per check_difficulty (most frequent answer *per* 10/26 GF+MC).

## Doubts

- 032: *con* is filler as a distractor; harmless but weak.
- 039 `Stasera dormi ___ me? Il divano è comodo.` *con me* is grammatical; the sofa makes it unlikely. Kept.
- 066 (SF) keeps the reply `– Da tre anni`: in SF the mismatch is the evidence, not a giveaway. Editor may disagree.
- 014 / TR: *nipote* rendered as „bratankowi” (could be grandson); fine for the meaning check.
