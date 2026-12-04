# L13 s3b: Polish editor pass

Checked: 83 `tr`, 83 prompts/situations, 83 `expl`, all hints, l1_contrast, rule card (3 sentences + contrast), explanation (5 sections). `tr`, `expl`, prompts and the Polish typography were clean (natural Polish, no gender-marked address, no banned words).
Changed: 28 strings (21 hints, 4 l1_contrast, 1 rule contrast, 2 explanation sentences); 25 of 83 items touched (30 %).
Checks: check_bank 0 errors, check_style 0 hits, check_difficulty 0 errors / 0 warnings (before the fix: 2 D-HINT3 warnings on 002, 056 caused by my first wording; fixed).

| id | what | before | after |
|---|---|---|---|
| L13-003 | Q2 yes/no hint | Czy *nel sud del paese* należy do nazwy kraju? | Spójrz na to, co stoi po przecinku. |
| L13-004 | Q2 yes/no hint | Czy przy *Svizzera* stoi coś, co ją zawęża? | Spójrz na słowa po *Svizzera*. |
| L13-005 | Q2 yes/no hint | …Czy przy nazwie jest tu określenie? | Spójrz na słowa po *Portogallo*. |
| L13-008 | Q2 yes/no hint | Czy po zmianie rodzajnik jest potrzebny? | Porównaj *Stati Uniti* i *Francia*. |
| L13-009 | calque "Sam mówisz" | Sam mówisz *il Messico*. … | Mówi się *il Messico*. … |
| L13-014 | two-question hint | Jaki rodzajnik mają *Emirati*? Od jakiej litery się zaczynają? | Spójrz na początek słowa *Emirati*. |
| L13-015, 017 | repeated formula "Jaki rodzajnik mają *Stati Uniti*?" (011, 015, 017, 019 identical) | Jaki rodzajnik mają *Stati Uniti*? | Spójrz na nazwę po luce: *Stati Uniti*. / Spójrz na samą nazwę *Stati Uniti*. |
| L13-023, 030 (also 024, 031, 035, 059, 063, 067, 069) | repeated formula "Spójrz na rzeczownik po *mia/mio*." / "Jaki rodzajnik ma X?" in ~15 hints | Spójrz na rzeczownik po *mio*. | varied: Spójrz na słowo po *mio*. / Co mówi słowo *amica*? / Spójrz na rzeczownik *meccanico*. / Spójrz na początek słowa *avvocato*. etc. |
| L13-002 | Q2 / D-HINT3 hint names the trap (*in*, *nella*) | Po polsku „w szkole” kusi *in* albo *nella*. | Spójrz na rzeczownik po luce: *scuola*. |
| L13-056 | D-HINT3 hint names the trap (*a*) | Po polsku „do Marka” kusi *a*. | Spójrz na imię po luce. |
| L13-054 | "z podpowiedzi" ambiguous (the hint is a hint) | …*spagnolo* z podpowiedzi. | …*spagnolo* w nawiasie. |
| L13-082 | Q2 hint states "od … do" = *dal … al* | Od której daty do której? | Spójrz na liczby w nawiasie: *3* i *14*. |
| L13-011, 012 | l1_contrast: "nie ma rodzajnika" is trivial for Polish (no articles at all) | Po polsku „w Stanach Zjednoczonych” nie ma rodzajnika, po włosku jest… | Po polsku „w Stanach Zjednoczonych” brzmi jak każda inna nazwa, po włosku nazwa mnoga wymaga rodzajnika… |
| L13-022, 023 | same, and "po włosku też nie" confusing | Po polsku „do mojej mamy” nie ma rodzajnika, po włosku też nie: … | Po włosku *a mia madre* stoi bez rodzajnika, ale „do mojej koleżanki” to *alla mia amica*. |
| rules/L13 contrast | "gołym przyimkiem" unclear, wrong in the *da … a* case | …„do” i „od” kuszą gołym przyimkiem… | …polskie „do” i „od … do” kuszą złym przyimkiem… |
| explain / Pułapki 1 | odd "samo mówisz" | choć samo mówisz *il Portogallo* | choć samo słowo ma rodzajnik: *il Portogallo* |
| explain / Pułapki 3 | clumsy | *A mia madre* jest poprawne, ale nie *a mia amica*, tylko *alla mia amica*. | *A mia madre* jest poprawne, ale *alla mia amica*, nie *a mia amica*. (explanation limit 350 words) |

## Italian issues for the Italian reviewer
None found. (Notes only: 046 *Rispondo in italiano alla mail* is marked word order, already accepted by the Italian review; 073 *è di giugno* marginal, already logged.)
