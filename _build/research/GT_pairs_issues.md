# GT_pairs: issues (2026-11-19)

Input: `inventory/lexical_pairs.tsv` (172 rows). Output: `research/GT_pairs.tsv`.
Status counts: **confirmed 136, variant 36, regional 0, disputed 0, wrong 0**.
No row teaches wrong Italian. The risk is in **answer keys**: 36 rows have equally standard alternatives, and the banks must accept them (BUILD_PLAN §10.3).

Method: each row was checked against the Treccani Vocabolario entry. I read cached entries (`s1dl/cache`) through targeted excerpts. Entries missing from the cache were fetched (sopra, sotto, dietro, davanti, dentro, fuori, dopo, vicino, entro, esempio, volta1, prima1, fino2, verso2, intorno1, presso1, accanto, lontano, orario2, realta, possibilita and others). Where a construction is standard usage but does not appear in the entry text I read, the note says so (n.occasione `per`, loc.invece.di `invece che`, adj.arrabbiato `con`).

## 1. Variant rows: accepted answers the banks must include

| id | variants to accept | source evidence |
|---|---|---|
| v.ringraziare | ringraziare **di** / **per** (noun and infinitive) | Treccani: "ti ringrazio del (o per il) tuo regalo; di (o per) essere venuto" |
| v.assomigliare | somigliare a; assomigliarsi (reciprocal) | Treccani intr. "a. al padre" |
| v.giocare | giocare **al** calcio (with article) | Treccani: "alla tombola (o a tombola)" |
| v.servire | servire **per** + inf. | Treccani: "introdotto da per o a" |
| v.ricordarsi | ricordare qlco. (tr.); ricordarsene | Treccani: ricordarsi di "con gli stessi sign." |
| v.dimenticarsi | dimenticare qlco.; dimenticarsi qlco. (tr.) | Treccani: "mi son dimenticato il libro" |
| v.preoccuparsi | preoccuparsi **per** | Treccani: "si preoccupa per un nonnulla" |
| v.vivere.di | vivere **con** + amount/income | standard usage ("vivere con 1000 euro") |
| v.guarire | guarire **di** (rarer) | Treccani: "g. da (o di) una pleurite" |
| v.parlare.con | parlare **a** qlcu. | standard |
| v.entrare.in | entrare **a** with a-nouns (a scuola, al cinema, al bar) | Treccani: "e. in casa, e. a scuola" |
| v.uscire.da | uscire **di** casa | Treccani: "u. di casa" |
| v.salire.su | salire **in** (in macchina, in treno) | Treccani: "s. in macchina; s. sul treno" |
| v.passare.da | passare **per** (transit) | standard |
| v.dimenticare.di | dimenticarsi di + inf. | Treccani |
| v.rifiutarsi | rifiutare di + inf. | Treccani: "rifiutò di partire" |
| adj.bravo | bravo **a** (a scuola, a + inf.) | Treccani: "b. a scuola; b. a cucinare" |
| n.motivo | motivo **per** | Treccani: "un m. sufficiente per offendermi" |
| n.occasione | occasione **per** + inf. | usage (not in the entry text read) |
| n.soluzione | soluzione **di** (primary in Treccani) / per | Treccani: "s. di un problema" |
| n.differenza | tra = fra | Treccani |
| fix.di.solito | per solito (rarer) | Treccani: "di s., per s." |
| fix.per.esempio | **ad esempio** | Treccani: "ad esempio, anche com." |
| fix.a.volte | alle volte; delle volte | Treccani volta1 |
| loc.invece.di | invece **che** | usage (not in the entry text read) |
| loc.in.seguito.a | a seguito di | Treccani: "(meno com. a seguito di)" |
| loc.sopra | sopra **a**; sopra **di** + pronoun | Treccani |
| loc.sotto | sotto **a**; sotto **di** + pronoun | Treccani |
| loc.dietro | dietro **a**; dietro **di** + pronoun | Treccani |
| loc.dentro | dentro **a**; dentro **di** + pronoun (obligatory) | Treccani |
| loc.fuori | fuori **di** / **da**; bare only in fixed phrases (fuori casa) | Treccani |
| loc.dopo | dopo **di** + pronoun (obligatory) | Treccani |
| loc.verso | verso **di** + pronoun | Treccani |
| loc.intorno.a | attorno a | Treccani |
| loc.a.destra.di / loc.a.sinistra.di | alla destra di / alla sinistra di | standard |

Not accepted (non-standard, regional or rare): *capace a* (regional), bare *davanti l'edicola* (Treccani: "raro"), *vicino casa* (not in the entry), *vicino di* (ant.), *continuare di*, *provare di*, *diverso di*, *riguardo* + noun with no *a*, *partire a/in* + destination, *sposarsi a*.

## 2. Polish glosses to fix

| id | current | issue / suggested |
|---|---|---|
| v.stare.per | "właśnie mieć zamiar, lada chwila" | stare per = imminence, not intention: **"zaraz (coś zrobić), być bliskim (zrobienia)"**; government "zaraz + czasownik" |
| loc.a.proposito.di | "à propos, w sprawie" | "w sprawie" fits riguardo a / in merito a. Use **"à propos, skoro mowa o, co do"** |
| v.lasciare | "pozwolić, zostawić" | "zostawić" belongs to transitive lasciare, not to lasciare + inf.: **"pozwolić, dać (coś zrobić)"** |
| v.continuare | "nadal, kontynuować" | "kontynuować + bezokolicznik" is not good Polish: **"dalej (coś robić), nadal"** |
| fix.in.tempo | "na czas, zdążyć" | "zdążyć" = *fare in tempo (a)*; gloss "na czas" and teach *fare in tempo* separately |
| adj.stanco | "zmęczony czymś" | *stanco di* mostly means **"mający dość czegoś"**; add it |
| n.idea | "pomysł na, myśl o" | for *l'idea di + inf.*: **"pomysł, żeby…; myśl o"** |
| loc.in.mezzo.a | gloss "pośrodku, w środku" vs government "pośród" | make them agree ("pośrodku/pośród + dopełniacz") |
| v.assistere | "być obecnym na, oglądać" | acceptable; "być świadkiem" is closer for *assistere a un incidente* |

All other glosses are acceptable.

## 3. Congruency tag changes (rule applied literally to the `pl_government` column)

| id | old → new | reason |
|---|---|---|
| v.chiedere.qc | n → **y** | prosić **o** coś → o = (none) → *chiedere qlco.*, correct |
| v.ringraziare | y → **n** | dziękować **komuś** → dative = a → **ringraziare a qlcu.*, a classic calque (only the za→per part is congruent) |
| v.ricordarsi | n → **p** | pamiętać o / + biernik → none → *ricordare qlco.*, correct (one of the two readings) |
| v.dimenticarsi | n → **p** | zapomnieć o → none → *dimenticare/dimenticarsi qlco.*, correct per Treccani |
| v.vivere.di | n → **p** | z → con gives *vivere con (poco, la pensione)*, correct; da is wrong |
| v.fare.caus | n → **y** | kazać + bezokolicznik → *fare + inf.*, correct (kazać komuś → *a qlcu.* also correct) |
| v.invitare | p → **y** | zaprosić **do** → a → *invitare a*, correct |
| v.lasciare | p → **y** | pozwolić + bezokolicznik → *lasciare + inf.*, correct |
| v.credere.a | p → **y** | government column = wierzyć + celownik → a, correct. Keep p only if "uwierzyć w" is counted as a second reading |
| loc.entro | p → **n** | do + dopełniacz → a → **a venerdì* (as a deadline), wrong. Keep p only if "w ciągu" is added to the government column |
| loc.verso | p → **y** | około + dopełniacz → none → *verso le cinque*, correct |

Total: **11 tag changes**. Rows checked and kept despite §16: adj.diverso stays **p** (its government column lists "inny niż / różny od", two readings, one correct). With "różny od" alone it would be y, like loc.lontano.da. Borderline rows kept as they are: v.entrare.in n (do→a correct only with a-nouns), v.pagare n (*pagare per* correct only with a price), v.aiutare n (gloss "pomóc w" → *aiutare in* is correct, but the government column has only the infinitive).

## 4. Usage notes the banks must respect

- **pensare a / pensare di**: *pensare di qlcu./qlco.* = have an opinion ("Che ne pensi di lui?"). Items must not treat *di* + noun as wrong in that sense.
- **credere a / credere in**: with *fantasmi, oroscopo, Babbo Natale* both are used, so gap items with such nouns must accept both or be rewritten.
- **si tratta di** is impersonal only: **il libro si tratta di…* is wrong (correct *il libro parla di / tratta di*).
- **contento di / contento per**: "sono contento per te" (happy for someone) is correct in that sense.
- **soffrire di / soffrire per**, **ridere di / ridere con**, **finire di / finire per**, **cominciare a / cominciare con**, **decidere di / decidersi a**: the second form has another meaning. Context must rule it out, or it must be accepted.
- **pagare per**: correct with an amount ("ho pagato 10 euro per il libro").
- **Pronouns**: *dietro/dentro/dopo/sotto/sopra/verso* + tonic pronoun need **di** (dentro di me, dopo di te). Bare *dentro me* is not accepted.
- **riguardo a**: Treccani marks it as mainly bureaucratic/commercial. Fine for B1, flag the register.
- **per via di**: colloquial, while *a causa di* is neutral.
- **presso**: formal/administrative.

## 5. Important B1 pairs that are missing

Verbs + preposition: *andare d'accordo con*, *interessarsi a/di*, *iscriversi a*, *prepararsi a/per*, *lamentarsi di*, *vergognarsi di*, *pentirsi di*, *rendersi conto di*, *approfittare di*, *mancare a qlcu.* (high-frequency calque risk: "mi manchi"), *dispiacere a*, *succedere a*, *riflettere su*, *insistere su/per*, *puntare su*, *basarsi su*, *convincere qlcu. a*, *costringere/obbligare qlcu. a*, *insegnare a qlcu. a + inf.*, *abitare a/in* (also the transitive *abitare una casa*), *laurearsi in*, *specializzarsi in*, *avere fiducia in*, *chiedere scusa a*, *spiegare qlco. a qlcu.*, *fare a meno di*.
Verbs + infinitive: *sognare di*, *sforzarsi di*, *tornare a + inf.* (= do again), *stare a + inf.*, *finire per + inf.*, *essere sul punto di*, *avere il tempo di*, *essere in grado di*, *venire a + inf.*, *tentare di*, *evitare di*, *ricordare a qlcu. di*, *dire a qlcu. di + inf.* (reported command, a very common Polish-speaker error), *consigliare a qlcu. di*, *proibire/vietare a qlcu. di*.
Adjectives: *pronto a/per*, *disposto a*, *felice di*, *soddisfatto di*, *deluso da/di*, *responsabile di*, *preoccupato per/di*, *innamorato di*, *sposato con*, *utile a/per*, *nato a/in*, *fatto di/in* (material).
Fixed phrases: *a piedi / in macchina / in treno* (means of transport), *a casa / in casa*, *in vacanza*, *in fretta*, *di corsa*, *a memoria*, *per forza*, *a poco a poco*, *d'ora in poi*, *in ogni caso*, *a mano*.
