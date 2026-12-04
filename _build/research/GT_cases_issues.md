# GT_cases: issues (checked 2026-11-19)

Source of record: `GT_cases.tsv` (230 rows: 162 confirmed, 67 variant, 1 disputed, 0 wrong, 0 regional).
Main sources: the Treccani Vocabolario entries for the prepositions (a2, di1, da, in1, con2, su, per, tra, fra1), plus the lemma entries and the Treccani Enciclopedia page "preposizioni" cited in each row.

## 1. Disputed

- **pl.za.map** (polskie za → per, fra, dopo, dietro). The map is missing the most frequent case. *Zapłacić za kawę* is *pagare il caffè*: a direct object with no preposition (Treccani *pagare*: *p. il conto*). *Pagare per* is used only when the price or the beneficiary is stated (*ho pagato 5 euro per il libro*). A learner who follows the label will produce *pagare per il caffè*. Add the zero-preposition case.

## 2. Variant rows: the learner must not be marked wrong

Every row below needs its `accepted_variants` in the banks. The highest-risk ones come first.

| case | alternatives to accept |
|---|---|
| con.food | *al pesto* (the most common form), *col pesto* |
| in.month / pl.w | *a maggio*, *di maggio*, *nel mese di maggio* |
| in.season, in.season.rev | *d'estate* |
| di.parts | *la sera*, *alla sera* |
| in.part | *oggi pomeriggio* / *il pomeriggio* / *di pomeriggio* (the meaning differs: today or habitually) |
| a.pass.time | *per Natale* |
| su.place | *in spiaggia*, *al mare* (and *in balcone*) |
| su.vehicle, art.mix | *in autobus*, *in treno* |
| in.vehicle, manner.in.mezzo | *con il treno / col treno*, *con l'aereo* |
| per.pass | *passa da Firenze* |
| per.dur, per.dur.rev, pl.przez | no preposition (*studio tre ore*) |
| per.thank | *grazie dell'aiuto* |
| per.chan | *via email*, *per e-mail* |
| manner.a.voce | *a bassa voce*, *sottovoce* (and *ad alta voce*) |
| manner.in.fretta | *di fretta* |
| cause.di / cause.da / cause.vs | *piangere dalla gioia*, *tremare di freddo*, *a causa di* |
| di.mat / mat.di / mat.in | *in pelle*, *in legno*, *di cotone* |
| measure.di | *da due chili* |
| price.a, speed.a, freq.a | *tre euro il chilo*, *a cento l'ora*, *a settimana / la settimana / per settimana* |
| a.fixed | *in casa* |
| a.ed | *a Alberto*: *ad* is the written norm, but *a Alberto* is not an error |
| di.cont, di.elis | *di acqua*: elision is optional |
| di.q | *Di dov'è* |
| con.instr | *a penna* |
| su.surface | *sopra il tavolo* |
| su.media | *in internet* |
| geo.region | *al Nord* |
| dal.al | *da lunedì a venerdì* |
| pl.do | *entro venerdì* (deadline sense) |
| quality.da | *con i capelli biondi* |
| all tra/fra rows | the other form (*tra* ↔ *fra*) |
| cui.* | *il/la quale* forms; *dove* for *in cui*; *cui* with no *a* for the indirect object |
| con.art | *col*, *coi* |
| attraverso | *per il parco*, or the verb *attraversare* |
| dopo.inf | *dopo avere* |
| pl.wedlug / pl.mimo | *per me*; *malgrado* |

## 3. Wrong or misleading Polish labels and examples

1. **geo.region**: the label "w + Wschód/Północ" is odd Polish and wrong. Polish says *na północy*, and Italian *nel Nord* or *al Nord*. Suggested label: "in + region; nel/al Nord (na północy)".
2. **con.art**: "col, coi: rzadko" is misleading. Treccani Enc. says *col* and *coi* are "molto attestate" in both colloquial and written use. Only *collo, colla, cogli, colle* are rare or literary.
3. **per.opin**: the example *Per me è facile* means "dla mnie to łatwe", not "moim zdaniem". Use an opinion sentence such as *Per me ha ragione Marco.*
4. **ne.vs.ci**: *Ci penso io* is an idiom meaning "zajmę się tym". It is a bad model of *ci* = *a* + something. Use *Ci penso spesso.*
5. **di.pron**: "di + zaimek (di me, di lui)" sits in a possession set. Possession with a pronoun is normally *la sua macchina*, and *la macchina di lui* is only emphatic. Make the label say that this is about "zdjęcie jego (przedstawiające go)", or move it.
6. **geo.island.small**: "a + mała wyspa (a Capri, a Cuba)". Cuba is not small. The choice between *a* and *in* for islands follows usage and familiarity, not only size. Phrase it as a tendency and list the exceptions.
7. **da.since.date**: *Lavoro da lunedì* is ambiguous: "od poniedziałku" (in the past) or "od przyszłego poniedziałku". Add *scorso* or *prossimo* in the items.
8. **in.part**: *nel pomeriggio* means today or one specific afternoon. The label does not mention the contrast with habitual *il pomeriggio / di pomeriggio*.
9. **quale.vs.cui**: the label says *a cui = al quale*, but the example uses *per cui / per la quale*. Align them.
10. **su.road**: correct for surfaces. For people or things in the street Italian uses *in strada / per strada*; add a note so the learner does not over-extend *sulla strada*.
11. **manner.per**: the example *Ti chiamo per telefono* is correct but redundant. *Ti telefono* is more natural.
12. Minor points: in **agent.da**, *è stato scritto da Eco* is more natural than *è scritto da*. In **ne.da**, locative *ne* (*ne è uscito*) is formal. In **con.quant**, the content is odd (bread for 10 euro). In **quality.con**, bare *dalla barba* must not be accepted as an equivalent.

## 4. Rules that look missing for B1

- Compound and improper prepositions of place: *sopra/sotto, davanti a, dietro (a), accanto a, vicino a, lontano da, di fronte a, dentro, fuori (da/di), intorno a, in mezzo a, oltre*. These appear only indirectly (*dietro* in pl.za.map).
- **verso** (*verso le otto*, *verso casa*), **contro**, **entro** and **fino a** as rules in their own right. They currently appear only in the Polish maps.
- Streets and squares: *abito in via Roma*, *in piazza*. BUILD_PLAN §16 itself corrected *su questa strada*, but no case covers it.
- *andare/venire a + infinitive* (*vado a dormire*), *stare per + infinitive*, *cominciare a / finire di / smettere di / decidere di + infinitive*. Check that `lexical_pairs` covers these; there is no case row for them.
- *giocare a + sport/game* (*giocare a calcio*, Treccani a 4b) versus *suonare* + article.
- *su di + pronoun* (*su di me*). It is mentioned only inside ci.su.
- Months and days with no preposition (*lunedì* versus *il lunedì*) as a case of its own. It is now only a note in pl.w.

## 5. Sourcing notes

- A few variants are usage-based: *a maggio*, *in internet*, *via email*, *da due chili*, *da lunedì a venerdì*, *a penna*, *al Nord*. None of the Treccani entries I opened contains them. The `note` field marks each one as such. All are standard contemporary Italian.
- The Crusca consulenza on islands (Caffarelli 2017) could not be opened (HTTP 403), so it is not cited as a source.
