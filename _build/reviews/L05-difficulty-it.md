# L05 (con): Italian review after the difficulty rewrite

Reviewer: Italian reviewer agent (not the author), 2026-11-20.
Files: `banks/grammar/L05.jsonl`, `banks/rules/L05.json`, `banks/explain/L05.json`.

Items checked: 60 (+ rule card, 5 explain sections, all examples). Changed: 10 (16.7 %). DIFF: 2 (3.3 %: L05-003, L05-049).

GT rows checked: con.comp, con.pron, con.instr (variant a penna), con.manner, con.food (variants al/col), con.circ,
con.quant, con.help, con.art (col/coi everywhere), q.con, in.vehicle (variants con il/col treno), in.month,
da.pers.* (name, pron, family, at), v.pagare (pagare qlco.; X euro per qlco.), loc.grazie.a, q.di.chi, per.rec.

## Batch 1 (L05-001 – L05-030)

| id | before | after | reason |
|---|---|---|---|
| L05-002 | `Stasera vado ___ Marco: mi ha invitato a cena a casa sua.` → da | `Sabato c'è una festa ___ Marco: ha invitato tutti i colleghi.` → da (hint, expl, l1, tr updated) | uniqueness (author doubt): *vado con Marco* is grammatical ("I'm going with Marco"), the colon clause does not exclude it. *Una festa con Marco* is not natural, *da* is the only fit |
| L05-003 | options con / a / di | con / da / di | DIFF (Q3): *a Luca* is a filler nobody picks; *z* → *da* is the real Polish calque |
| L05-004 | `Ieri ho scritto ___ Giulia una lunga mail sul viaggio.` | `Ieri ho scritto ___ Giulia per chiederle il numero di Marco.` (tr updated) | uniqueness: *ho scritto con Giulia una lunga mail* (wrote it together) is correct Italian; *chiederle* now excludes *con* |
| L05-008 | variant `Di giugno mia cugina ha sposato un italiano.` | removed | *di giugno* is habitual/generic ("w czerwcu zwykle"), unnatural for a one-off past event; would be shown as accepted |
| L05-011 | options per / con / a | per / con / da | uniqueness: *comprare qualcosa a qualcuno* is standard (*ho comprato questa sciarpa a te* is correct, stressed dative); *da te* (bought from you) is wrong here and a real *z/od* calque |
| L05-019 | hint "Czym była krojona torta?" | "Czym pokrojono tort?" | Italian word *torta* inside a Polish hint (wrong Polish noun) |
| L05-026 | variants `[]` | `["col \| con"]` | line 1 gap is before bare *treno*: *col treno* is a correct gap answer (GT in.vehicle, con.art) |

No change, checked: 001, 005–007, 009, 010, 012–018, 020–025, 027–030.
- L05-016 (author doubt): line 1 *la cena è ___ me* admits only *da*; line 2 *Abbiamo un tavolo in pizzeria* excludes *da me*. Unique. Kept.
- L05-024 (author doubt): variants in treno / con il treno / col treno in both word orders are complete. Kept.
- L05-018 MC `___ treno`: *col* is not among the options, harmless.
- L05-006 ok=true: the *con … da loro* pair is a real Q4 judgement. Kept.

## Batch 2 (L05-031 – L05-060)

| id | before | after | reason |
|---|---|---|---|
| L05-046 | variants: only *con* | + `Per cinque euro compro due caffè.`, `Per cinque euro posso comprare due caffè.`; expl rewritten | uniqueness (author doubt): *per cinque euro* (price reading) is correct Italian and the Polish „za" invites it; the old expl ("nie płacisz za coś konkretnego") was false, two coffees are concrete |
| L05-049 | options con / per / di; hint "Spójrz na *l'aiuto di*: to wyrażenie z karty." | options con / da / di; hint "Po polsku „z pomocą". Czy coś tu skądś przychodzi?" | DIFF (Q2+Q3): hint pointed straight at the card phrase = answer; *per* is a filler, *da* (z-calque) is the real competitor |
| L05-052 | variant `Ho finito il progetto con l'aiuto di Giulia, grazie a lei.` | removed | redundant, unnatural as a model answer |

No change, checked: 031–045, 047, 048, 050, 051, 053–060.
- L05-039/040 (author doubt *con questo tempo*): *con* is the only natural option; *in questo tempo* = "in this period" (card says so). Kept.
- L05-043/044 (author doubt *pagare per*): GT v.pagare: *pagare qlco.* transitive, *X euro per qlco.* for price. *Ho pagato per il conto* is not natural (you pay the bill), so 044 has exactly one error. Kept.
- L05-032: both lines start *Mangio sempre*, which reads slightly contradictory as a pair, but keeps the Q7 frame. Kept.
- L05-055 *Da chi vai stasera? – A casa di Paolo*: answer line decides; *Con chi vai* is grammatical but excluded by the reply. Kept.
- L05-056 *– Un coltello* (without *con*) in the reply: colloquial, acceptable.

## Other checks
- Q6b: no articulated form is required (col/coi/al only as accepted variants). Non-*con* answers: *da* + person/pronoun (card, explain), *in* treno (card, L04), *a* mano, *in/di* fretta, *grazie a*, *di* after *aiuto*/container, Ø after *sposare*/*pagare* (all on card/explain), *per* price (card contrast), *per te*, *scrivere a*, *Di chi* (A2 / L01-L02).
- Rule card and explain: Italian correct; examples natural. No change.
- `tr`: all 60 match the Italian in meaning (gendered Polish forms left to the Polish editor).

## Open doubts (not changed)
- L05-046: accepting *per cinque euro* is the honest choice, but it weakens the item; if the author wants *con* only, the situation needs a budget that cannot be a price (e.g. several unrelated purchases).
- L05-033 `una tazza ___ tè caldo` → *di*; *da tè* (teacup) is excluded by *caldo*. Fine, noted only.
- L05-015 variant `Sabato cena da me?` is elliptical (noun reading); acceptable in speech.

Checkers: check_bank 0 errors; check_style (3 files) 0 hits; check_lexicon 0 errors; check_difficulty 0 errors (most frequent GF/MC answer con 6/20).
