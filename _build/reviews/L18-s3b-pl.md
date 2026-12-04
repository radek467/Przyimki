# L18 s3b Polish editor log

Checked: 66 grammar items (hint, expl, tr, l1_contrast, prompts), 8 drip items, rule card, explanation. Strings checked about 330.

| id | what | before | after |
|---|---|---|---|
| L18-002 | hint | Spójrz na *classe*: o jakie miejsce w szkole chodzi? | Co karta mówi o słowie *classe*? |
| L18-003 | hint | Przyjrzyj się słowu *bar* i temu, co stoi zaraz po luce. | Co karta mówi o słowie *bar*? |
| L18-003 | expl | Miejsce, w którym spędzasz czas → *a* + rodzajnik: *al bar*. | *Bar* ma rodzajnik, jak *cinema*: *al bar*. |
| L18-006 | hint | Przyjrzyj się słowom *resto ___ casa*. | Zajrzyj do karty: jak tam stoi *casa*? |
| L18-007 | expl | Miejsce, w którym spędzasz czas → *a* + rodzajnik: *al cinema*. | *Cinema* ma rodzajnik, jak *bar*: *al cinema*. |
| L18-010 | hint | Kto tu jest w łóżku i dlaczego? Porównaj z *il libro è sul letto*. | Zobacz, co mówi zdanie o dziecku: *ha la febbre*. Przypomnij sobie *letto* z karty. |
| L18-010 | expl | Stałe wyrażenie → *a*: *a letto*. | Chory leży w łóżku, nie na nim → stałe *a letto*; *sul letto* to „na łóżku”. |
| L18-011 | hint | Przyjrzyj się fragmentowi *sono già in scuola*. | Porównaj *in scuola* z wyrażeniami z karty. |
| L18-013 | hint | Przyjrzyj się fragmentowi *a classe*. | Sprawdź na karcie, jak stoi *classe*. |
| L18-018 | hint | Przyjrzyj się słowu *bar*: jak stoi na karcie? | Jak karta zapisuje *bar*? |
| L18-018 | expl | Miejsce, w którym spędzasz czas → *a* + rodzajnik: *al bar*. | *Bar* ma rodzajnik: *al bar*. |
| L18-019 | hint | Przyjrzyj się nazwie po luce: *Madrid*. | Zastanów się nad nazwą *Madrid* po luce. |
| L18-021 | hint | Przyjrzyj się nazwie *Svizzera*. | Co wiesz o przyimku przed *Svizzera*? |
| L18-022 | hint | Przyjrzyj się słowu po luce: *Grecia*. | Spójrz na *Grecia* po luce. |
| L18-023 | hint | Pomyśl o wielkości wyspy *Capri*. | Przypomnij sobie, co karta mówi o wyspach, i porównaj *Capri* z *Sicilia*. |
| L18-024 | hint | Spójrz na końcówki w *Stati Uniti*. Co to zmienia przed nazwą kraju? | Przeczytaj w całości nazwę po luce: *Stati Uniti*. |
| L18-024 | tr | Moi wujostwo co lato jeżdżą do Stanów Zjednoczonych. | Moje wujostwo co lato jeździ do Stanów Zjednoczonych. |
| L18-025 | hint | Spójrz, czym jest *Praga*. | Porównaj *Praga* z *Roma* i *Firenze* z karty. |
| L18-028 | hint | Przyjrzyj się fragmentowi *vado in Roma*. | Zatrzymaj się na *vado in Roma*. |
| L18-030 | hint | Przyjrzyj się przyimkowi przed *Francia*. | Czytaj uważnie: *a Francia*. |
| L18-034 | hint | Przyjrzyj się nazwie *Vienna*. | Zastanów się nad nazwą *Vienna*. |
| L18-044 | hint | Przyjrzyj się fragmentowi *arrivo in Torino*. | Czytaj uważnie: *in Torino*. |
| L18-049 | hint | Przyjrzyj się nazwie *Palermo*. | Zwróć uwagę na nazwę *Palermo*. |
| L18-055 | hint | Przyjrzyj się czasownikowi *viene*. | Zwróć uwagę na czasownik *viene*. |
| L18-057 | hint | Przyjrzyj się nazwie *Bologna*. | Zwróć uwagę na *Bologna* po luce. |
| L18-058 | expl | Stałe wyrażenie → *a*: *a casa di Marta*. | Do domu kogoś: *a casa di* + osoba → *a casa di Marta*. |
| D-loc.in.cima.a-008 | hint | Pomyśl o przykładzie z karty ze schroniskiem. | Co karta mówi o tym, co stoi po *in cima*? |
| explain/L18 | Zasada | …: *dove lavori?*. | …(*dove lavori?*). |
| rules/L18 | rule[0] | i przy pobycie, i przy ruchu | tak samo przy pobycie i przy ruchu |

## Not changed, reasons
- l1_contrast: nothing trivial (no 'no articles' lines); the three formulas are real contrasts and repeat only where the contrast applies.
- Gender: no gender-marked address in Polish strings. No spouse/child of the learner is fixed (064 asks about a colleague's wife). 
- Hints left as they were name a word of the sentence or the card without mapping onto options.

## Italian issues (not changed)
- L18-030: `Sono andata a Francia...` fixes the narrator as female (gender-marked learner); tr is already neutral-ish in Polish only by luck ('pojechałam'). Use a neutral subject (e.g. `Mia sorella è andata...`) or a mixed-gender pattern.
- L18-010: with *ha la febbre*, `è sul letto` is conceivable (lying on top of it); *a letto* is standard, but uniqueness rests on 'da ieri' = bedridden. Reviewer may want a clearer frame.
- L18-022, 014, 002: `con i bambini` can read as the learner's own children; neutral enough, but a reviewer may prefer `con dei bambini`/`con i nipoti`.
- L18-055: `Di dove viene questo vino?` heard colloquially, kept as wrong option (already noted by the Italian reviewer).
