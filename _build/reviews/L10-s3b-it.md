# L10 s3b: Italian review (reviewer, not author)

Date 2026-11-21. Files: banks/grammar/L10.jsonl (63 items), banks/rules/L10.json, banks/explain/L10.json.
Review log of the s3b difficulty+tr pass (reviews/L10-s3b.md).

## Findings

| id | before | after | reason |
|---|---|---|---|
| 008 | 4 variants | + *Sto cercando lo zaino del mio collega.* | uniqueness: missing natural variant |
| 015 | variants without *mail* | + *Mando una mail al direttore.*, *Sto mandando una mail al direttore.* | uniqueness: *una mail* is the most common spoken form |
| 027 | GF *Stasera siamo invitati ___ Marco e Giulia.* → da | GF *Stasera andiamo ___ Marco e Giulia: ci hanno invitati a cena.* → da; expl/tr adjusted | *invitati da X* reads first as passive agent ("zaproszeni przez"), so the item taught *da* + person through an ambiguous frame; *andare da* + person is GT `da.pers` (L03) and the Polish „do” still tempts *a/ai* |
| 049 | MC options dell' / della / dello / del | dell' / della / *di l'* / del | DIFF (Q3): *dello* before a vowel is a distractor nobody picks; *di l'* (no merger) is the lesson's trap 1 |
| explain trap 5 | *siamo invitati da Marco* | *stasera andiamo da Marco* | same ambiguity as 027 |
| explain examples | *Racconto una storia ai bambini. – Opowiadam bajkę dzieciom.* | *… – Opowiadam dzieciom historię.* | *storia* ≠ *bajka* (that would be *favola*) |

Items 001–063 batch-checked (001–032, then 033–063). No preposition/article errors against GT (art.choice, a.art.*, di.art.*, da.pers, a.fixed/v.tornare.a, v.chiedere.a, v.parlare.di).

## Summary
- Items checked: 63 of 63 (focus on the 46 changed in s3b), plus rule card, induction and explanation.
- Items changed by this review: 4 of 63 (6 %): 008, 015 (variants), 027 (rewrite), 049 (distractor). Plus 2 explanation edits.
- DIFF findings: 1 (049) = 1.6 % (under the 10 % threshold).
- `tr`: all 63 checked against the Italian; no meaning errors. Minor note: *zii* (032, 034, 060) is rendered „wujkowie”; in Italian it often means uncle+aunt („wujostwo”); left as is (not wrong).
- Q6b: every boundary answer is taught: bare *a/di* before names and *a casa* (rule card s.3, trap 5), *da* + person (L03 + trap 5), *chiedere a* (053, L02), *parlare di* (060, trap 4).
- Checkers: check_bank 0 errors (3 files); check_style 0 hits (3 files); check_lexicon 0 errors / 4 warnings on the jsonl (two are Polish words *mówi*, *rodzaj* read as Italian; *voti* A2); check_lexicon crashes on the .json rule/explain files (it parses only JSONL; not a content error); check_difficulty 0 errors / 0 warnings.

## Author doubts, resolved
- 027: kept as a boundary item under `a.art.pl` (the competitor is *a/ai* from the Polish „do”), but the frame is now *andare da*, not the passive-looking *invitati da*.
- 060: *parlare su* is not acceptable here (GT note: only lectures/topics); ok=true is safe. No variant needed.
- 049: fixed (see table).

## Open doubts
- 048: *le chiavi di casa (di Sara)* is also natural Italian; MC is safe only because bare *di* is not among the options. Do not convert 048 to GF.
- 021 hint („Chodzi o jakiś konkretny dom czy po prostu o powrót do siebie?”) comes close to naming the category (Q2); left as is, since the hint is only shown on request and points to meaning, not to the form.
- 024 *Mando una lettera alla sorella*: natural Italian prefers *a mia sorella* (accepted as a variant); the model answer is acceptable in context.
