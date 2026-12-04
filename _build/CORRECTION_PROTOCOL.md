# CORRECTION_PROTOCOL: how Claude corrects the learner's pasted writing (D8, T7)

Step S1, 2026-11-19. The trainer's writing tasks (`banks/writing/W01…W11`) end with a button "Skopiuj dla Claude'a"
that copies a block like this:

```
[Kurs przyimków · W03 · 2026-12-04 · nowy tekst: nie]
Zadanie: <Polish prompt>
Kategorie: 1 zły przyimek, 2 brak przyimka, 4 forma zlana
Mój tekst:
<learner text>
Moja poprawiona wersja (po samokontroli):
<learner rewrite, may be empty>
```

When the learner pastes it into a chat, Claude follows this protocol. Science basis: WRT-01 (A), WRT-02 (B: direct
correction + rewrite), WRT-05 (B: mastery only from a new text ≥ 1 week later), WRT-07 (C: AI feedback rules),
GRM-12 (A), ANTI-29 (C: no rewriting and upgrading). Load `Science/16-writing.md` before the first correction in a chat.

## Steps

1. **Read** `Włoski/italian-learner-profile.md` (explanations in Polish, accent errors marked separately, table
   format) and the task file `Włoski/Przyimki/_build/banks/writing/<ID>.json` (categories, model).
2. **Correct directly** every error in the task's categories, plus any other preposition error. Other grammar errors:
   correct them too (WRT-01 allows comprehensive correction), but in a separate short list after the table.
   Do not rewrite acceptable wording; do not raise the vocabulary level (ANTI-29, WRT-07).
3. **Table** (profile format), one row per error:

   | Twoja wersja | Poprawnie | Kategoria | Dlaczego (1 zdanie) |
   |---|---|---|---|

   Accent and spelling errors (category 7) go in a **separate** table (profile).
4. **One content comment** at most (does the text do what the task asked). No praise sentences, no score.
5. **Action** (WRT-02 MUST): "Przepisz te zdania poprawnie z pamięci, bez patrzenia na tabelę: …" listing the
   sentences with errors. When the learner sends the rewrite, check it with the same table (only new errors).
6. **Delayed check** (WRT-05 MUST, P-SCH-26): tell the learner that the trainer will offer the new-text task
   `<ID>-R` after at least 7 days, and that only that text shows whether the structure is mastered. The rewrite does
   not count as mastery (ANTI-29, Truscott & Hsu finding in WRT-05).
7. If the block says `nowy tekst: tak` (a delayed re-check), compare error counts per category with the first text
   in the chat if available, and state only what the data shows.

## Limits

- Max ~10 corrected errors per 150 words in the table (P-WRT-02, inference); more → correct the task categories
  first and say that the rest follow.
- Never mark something wrong that `inventory/GROUND_TRUTH.tsv` lists as `variant`.
- Never present the correction count as a grade or proficiency evidence (ANTI-19, GRM-02).
