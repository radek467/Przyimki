# L02 (a): Italian review (revised bank), 2026-11-20

Files: banks/grammar/L02.jsonl, banks/rules/L02.json, banks/explain/L02.json. Reviewer: Italian reviewer (not the author).

## Log (id | before | after | reason)

| id | before | after | reason |
|---|---|---|---|
| L02-014 | variants contained the canonical answer | duplicate removed | generator glitch |
| L02-018 | hint "*Casa* to jedno z trzech miejsc bez rodzajnika." | hint points to evidence only | DIFF (Q2: hint names the case) |
| L02-031 | SI "Kto jest na zdjęciu?" → Luca | "Kto dostał zdjęcie?" → Sara; neutral hint | *la foto di Luca* is ambiguous (photo of Luca / Luca's photo, DIFFICULTY Q6), so "Luca" was not certain; the item also tested *di*, not *a*. Old hint named the answer (DIFF Q2) |
| L02-054 | SF "alla colazione" (kept) | variant with *per colazione* added | *alla colazione* kept: a vs alle/alla is a Q1.4 form trap that A2 learners do make (overgeneralising *alle* + hour, articled nouns). *per colazione* is also standard Italian, so the correction must accept it. "in colazione" not used: no GT row says it is the typical error, and it is less likely than the article trap |

## Items checked without change (author doubts)

- **L02-039** *alle una e dieci* → *all'una e dieci*: correct as a planted form error; *all'una* is the standard form, *alle una* is non-standard; card and explanation teach *all'una*. Kept.
- **L02-053** (cena MC, the old "L02-005" doubt): *a cena* unique; *alla cena* would need a specific dinner (*alla cena di Natale*), *in cena* is wrong. Kept.
- **L02-046** CT age frames: *si è sposata a vent'anni* / *un uomo di cinquant'anni* both correct and unique (GT a.age, age.di). Kept.
- **L02-022** CT *a letto* / *in banca*: unique (GT place.a.pattern, place.in.pattern); *alla banca* is not the standard idiom. Kept.
- **Rule card** "osoba, do której idziesz, *da*" / *vado da Marco* in the contrast: correct Italian (GT da.pers.family), used only as a boundary note; no item needs *da* as an answer. Kept.
- Q6b: answers other than *a* are *in* (country, *banca*, *ufficio*), *di* (origin, age as trait, *di chi*), Ø (*chiamare*, *ringraziare*, *vedere*, weekdays, *che ore sono*), *all'/alle* + hour, *A* capitalised; all on the card or explanation. No answer needs *da* or another articulated form. GT rows checked: a.city, a.stay, a.fixed (variant *in casa*), a.io, a.hour, a.age, age.di, a.ed (variant *a Alberto*), a.meal, q.a, di.org, place.in.pattern, pl.w.
- Variants scanned for generator glitches: one duplicate (L02-014). L02-029 accepts *Oggi le mando le foto.* (clitic, no *a*): correct Italian, kept. L02-047 accepts *a andare* beside *ad andare*: both accepted in current usage, kept.

## Summary

- Items checked: 67 (plus rule card, explanation).
- Items changed: 4 (L02-014, L02-018, L02-031, L02-054) = 6.0 %.
- DIFF findings: 2 (L02-018, L02-031) = 3.0 % (< 10 %).
- Checkers: check_bank 0 errors; check_style 0 hits (3 files); check_lexicon 0 errors (1 pre-existing warning: *lubi* in L02-030 l1_contrast, Polish word); check_difficulty 0 errors (most frequent answer *a* 9/20).

## Open doubts

- L02-054: if the course owner prefers a Polish calque error over the article trap, the only clean option is a sentence where *per* is wrong; *per colazione* itself is correct Italian, so it cannot be the planted error.
- L02-063 *Di che ora…*: calque *o → di* per DIFFICULTY Q1; plausible but less common than omitting *a* (L02-064 already tests that).
