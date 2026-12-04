# L11 s3b: Italian review (after difficulty + translation pass)

Reviewer: Italian reviewer (did not write the batch). Date 2026-11-23.
Files: banks/grammar/L11.jsonl (69 items), banks/rules/L11.json, banks/explain/L11.json.

## Findings (in progress)

### Batch 1: L11-001 … L11-035

| id | before | after | reason |
|---|---|---|---|
| L11-002 | `La lettera arriva ___ studio del notaio.` (same sentence as the explanation example) | `La lettera arriva ___ zio di Marta, che vive in Canada.` → *dallo* | DIFF (one test: the answer is printed verbatim in the explanation); new frame uses *da* + person (L03) and *lo zio*; gloss *notaio* dropped |
| L11-008 | TF `Zamień „un cinema” na „il cinema”: Esco da un cinema.`; hint `Zlej da z rodzajnikiem il.` | `Zamień rodzajnik nieokreślony na określony: Torniamo da uno spettacolo.` → `Torniamo dallo spettacolo.` | DIFF (Q2: prompt + hint gave *da + il*; no decision). Learner now picks *lo* before *z* |
| L11-010 | hint `…Czy przed nazwą kraju po *da* stoi rodzajnik?` | `Spójrz na czasownik *vengo*: skąd czy gdzie? Czy nazwa kraju ma tu rodzajnik?` | DIFF (Q2: hint named the preposition) |
| L11-013 | `Gli studenti escono ___ università alle cinque.` (explanation example) | `Ogni giorno Elena torna ___ università in autobus.` | DIFF (answer printed verbatim in the explanation) |
| L11-018 | TF `Zamień „una festa” na „la festa”: Torno da una festa.`; hint gave *da + la* | `Zamień rodzajnik nieokreślony na określony: Torno da un'amica di Paola.` → `Torno dall'amica di Paola.` | DIFF (Q2 as 008); now elision *dall'* + *da* + person (L03) |
| L11-019 | variants | + `Mia sorella torna a casa dalla biblioteca.`, `Mia sorella sta tornando a casa dalla biblioteca.` | uniqueness (natural answers for "w drodze do domu") |
| L11-020 | variants `["con i"]` | `["con i","coi"]` | variant completeness (*coi* is standard); *con i* kept: correct Italian, typed as two words is fine for a single slot (author doubt resolved: keep) |
| L11-022 | variants `["da delle","con le"]` | unchanged | author doubt resolved: both correct; *da delle* (partitive, "some friends") is acceptable |
| L11-027 | `Zamień na plural: …` | `Zamień na plural całe zdanie (także *aula*): …` | uniqueness: "plural" alone allowed `Gli studenti escono dall'aula.`, which would have been marked wrong |
| L11-029 | `Il latte è ___ frigorifero della cucina.` | `Il latte è ___ frigorifero nuovo, non in quello vecchio.` | naturalness: one kitchen has one fridge; unmodified *in frigorifero* (no article) is the usual phrase, so the modifier must justify *nel* |
| L11-033 | answer `nello` (expl says *nel sacchetto*) | answer `nel` | **wrong answer key**: *il sacchetto* → *nel*. Gloss *sacchetto* = torebka is right (not in Profilo, so the gloss is needed) |

No change, checked: 001, 003–007, 009, 011, 012, 014–017, 021, 023–026, 028, 030–032, 034, 035. Notes: 011 *tornare dalla spesa* is colloquial but natural; 004 *dell'* (z→di calque) is a real competitor.

Batch 1 addendum: TF prompts 008/018 use the form `Zamień „uno” → „il / lo / l'”: …` (the Polish words *nieokreślony/określony* tripped check_lexicon, which scans the whole TF prompt line). 027 prompt: `Zamień na plural, także *aula*: …`.

### Batch 2: L11-036 … L11-069

| id | before | after | reason |
|---|---|---|---|
| L11-037 | TF `Zamień „un negozio” na „il negozio”…`; hint `Zlej *in* z rodzajnikiem *il*.` | `Zamień „un” → „il / lo / l'”: Sono in un negozio.`; hint `Jaki rodzajnik określony ma *negozio*?` | DIFF (Q2: prompt and hint gave *in + il*) |
| L11-038 | variants | + `Sono nello zaino di mio fratello.` | uniqueness (natural short reply) |
| L11-042 | hint `Czy przed nazwą kraju po *in* stoi rodzajnik?` | `Spójrz na czasownik *vive*: gdzie czy skąd? Czy nazwa kraju ma tu rodzajnik?` | DIFF (hint contained the full answer *in*) |
| L11-044 | hint `Czy przyimek i rodzajnik mogą tu stać osobno?` | `Spójrz na czasownik *lavora*: gdzie czy skąd?` | DIFF (hint eliminated the *in la* distractor). Author doubt: *in la* kept, it is a real unmerged-form error (Q1 source 4, form trap) and the lesson's SF items test the same error; *della* stays as the z/w→*di* overgeneralisation |
| L11-047 | TF `Zamień „una scatola” na „la scatola”…`; hint gave *in + la* | `Zamień „una” → „la / l'”: Il gatto dorme in una scatola.`; hint `Jaki rodzajnik określony ma *scatola*?` | DIFF (as 037) |
| L11-048 | variants | + `È nella tasca della mia giacca.`, `È nella tasca della giacca.` | uniqueness |
| L11-056 | `Zamień na plural: Il gatto dorme nell'armadio.` | `Zamień na plural, także *armadio*: …` | uniqueness (`I gatti dormono nell'armadio.` was a valid reading) |
| L11-057 | variants | + `Sono nelle scatole.` | uniqueness |
| L11-058 | `Mia madre è nata ___ 1965.` (identical to the rule-card example) | `Mia nonna è nata ___ 1948 a Napoli.` | DIFF (answer printed verbatim on the rule card) |
| L11-068 | `Il pacco è partito ___ ufficio di Marco ieri. / Il pacco è ancora ___ ufficio di Marco.` | `Ieri il pacco è partito ___ ufficio di Marco. / Oggi il pacco è già ___ ufficio di Anna.` | the pair read as a contradiction (left yesterday, still there); *ieri* at the end is awkward; tr updated |

No change, checked: 036, 039–041, 043, 045, 046, 049–055, 059–067, 069. Notes: 040 (*nella cucina di mia nonna* vs *in cucina*) and 042 (*in Francia*) are valid boundary items, both shown in the card/explanation (Q6b ok). 066 *al* is from L10 (Q6b ok). 069 *delle* (di + article, L10) ok.

### Rule card and explanation

| where | before | after | reason |
|---|---|---|---|
| rule[2] | `…przed nazwą kraju po *in* rodzajnika nie ma (*vivo in Polonia*)…` | + `Wyjątek: kraj w liczbie mnogiej (*negli Stati Uniti*).` | the card's new rule contradicted its own induction example *Viviamo negli Stati Uniti* and items 021/067 |
| explain, Pułapki 5 | same rule | + `Kraj w liczbie mnogiej ma rodzajnik: *negli Stati Uniti*.` | same |
| explain, intro + "Jak to jest po polsku" | longer wording | shortened | the file was at 359 words (check_bank limit 350) after the addition |
| explain, Przykłady | `Il pacco arriva dal negozio.`, `Il telefono è nello zaino.`, `Le foto sono negli album.` | `Esco dal cinema alle undici.`, `Il libro è nello studio di Paolo.`, `Lavoro negli uffici del Comune.` | DIFF-adjacent: near-copies of items 005, 030, 052 (answer readable from the example) |

Induction Q2 (*in + lo zaino → nello*, by analogy with *allo/dello*) checked: needs inference (Q8), correct.

## Summary

- Items checked: 69 of 69, plus rule card (rule, examples, contrast, induction) and explanation.
- Items changed: 20 of 69 (29 %): 002, 008, 010, 013, 018, 019, 020, 027, 029, 033, 037, 038, 042, 044, 047, 048, 056, 057, 058, 068.
- Errors: 1 wrong answer key (033 `nello` for *il sacchetto* → *nel*); 1 rule-card contradiction (in + country, plural countries).
- **DIFF: 10 of 69 (14.5 %)**: 002, 008, 010, 013, 018, 037, 042, 044, 047, 058. Over the 10 % threshold: per DIFFICULTY.md the batch goes back to its author. Most were missed by the s3b pass (TF prompts/hints giving *prep + article*; items identical to card/explanation examples; hints containing the answer).
- Checks: check_bank 0 errors, check_style 0 hits, check_lexicon 0 errors / 0 warnings, check_difficulty 0 errors / 0 warnings.

## Open doubts
- Author's own note stands: most GF/MC items fix the preposition by the verb (*esce/torna* → *da*, *è* → *in*); the decision is the article form. Allowed by Q1 ("or need a form choice"), but the lesson has only 3 items where the lesson's form is wrong (042 *in*, 066 *al*, 069 *delle*) plus the *in* vs *nel* year traps. More cross-lesson competitors (*a/al*, *di/del*) would help in a later pass.
- 068 second line: *all'ufficio di Marco/Anna* for location is sometimes heard; not added as a variant (non-standard for stato in luogo with a possessor).
- 041 *in aula di storia* (no article) is marginal colloquial usage; not added.
- 044 gloss *clinica* is redundant (word is in the Profilo list); left as is.

## Second look (2026-11-24, second Italian reviewer)

Scope: 20 items changed by the first reviewer (002, 008, 010, 013, 018, 019, 020, 027, 029, 033, 037, 038, 042, 044, 047, 048, 056, 057, 058, 068), rule sentence 3, explanation trap 5.

| id | before | after | reason |
|---|---|---|---|
| L11-020 | hint `U kogo jesz obiad? Jaki rodzajnik ma *nonni*?` (Polish „u kogo” maps 1:1 to *da*) | `Jaki rodzajnik ma *nonni*?` | DIFF Q2 |

Slice 002–033: checked; 002, 008, 010, 013, 018, 019, 027, 029, 033 OK (033 key *nel* correct; 020 variants *con i / coi* are correct Italian with another meaning, kept).
| L11-019 | PS hint `Skąd wraca siostra?` („skąd” maps 1:1 to *da* in this lesson) | `Jaki rodzajnik ma *biblioteca*?` | DIFF Q2 |
| L11-058 | hint `Co po włosku stoi przed liczbą roku?` (names the category; card: "przed rokiem stoi *nel*") | `Po polsku „w 1948 roku”. Czy po włosku przed samą liczbą stoi rodzajnik?` | DIFF Q2 |
| L11-068 | CT hint `Skąd, a gdzie?` (skąd → *da*, gdzie → *in*, 1:1) | `Spójrz na czasowniki: *è partito* i *è già*.` | DIFF Q2 |

Slice 037–068: checked; 037, 038, 042, 044, 047, 048, 056, 057 OK; first reviewer's fixes to them are correct.
Rule sentence 3 (*in* + country Ø, *dalla Polonia*, plural countries *negli Stati Uniti*) and explanation trap 5: correct and consistent with each other and with items 010, 021, 042, 067. Simplification noted, not changed: masculine/modified countries also take the article (*nel Regno Unito*, *nell'Italia del Sud*); fine for A2.

### Second-look summary
- Checked: 20 items + rule sentence 3 + explanation trap 5.
- Changed: 4 of 20 (20 %): 019, 020, 058, 068, all hint-only. DIFF: 4 of 20 (20 %), all Q2 hints that name the Polish question word / category mapped 1:1 to the answer. No Italian errors, no wrong keys, all tr match.
- Checks: check_bank 0, check_style 0, check_lexicon 0/0, check_difficulty 0/0.
- Doubt: 002 hint `Od kogo jest list?` kept (Polish *od* is the trap toward *di*, not the answer), borderline.
