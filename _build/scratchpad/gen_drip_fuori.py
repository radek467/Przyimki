# -*- coding: utf-8 -*-
import json
T = "loc.fuori"
CS = ["TS-SPACE"]
items = []
def add(type_, prompt, answer, mode, theme, tr="", variants=None, options=None, expl="", hint="", unlock="ic", **extra):
    d = dict(id="", type=type_, target=T, prompt=prompt, answer=answer, variants=variants or [], options=options, ok=None,
             expl=expl, hint=hint, mode=mode, confusion_set=CS, l1_contrast="", theme=theme, gloss={}, unlock=unlock)
    if type_ != "IC":
        d["tr"] = tr
    d.update(extra)
    items.append(d)

add("IC", "fuori", "fuori", "none", "miasto", unlock="", it="fuori", pl="na zewnątrz, poza",
    ex={"it": "I bambini giocano fuori, in giardino.", "pl": "Dzieci bawią się na dworze, w ogrodzie."},
    congruent="y", contrast="", forms=["fuori", "fuori di", "fuori da", "fuori dal", "fuori dalla", "fuori dai"])
add("PI", "Il bar è pieno, quindi aspettiamo ___ finché si libera un tavolo.", "fuori", "comp", "miasto",
    tr="Bar jest pełny, więc czekamy na zewnątrz, aż zwolni się stolik.", options=["fuori", "dentro", "dietro"],
    expl="Brak miejsca w środku → czekamy na zewnątrz: *fuori*.", hint="Co dzieje się w barze?")
add("PI", "Piove forte e il vento è freddo: restiamo ___ finché smette.", "dentro", "comp", "pogoda",
    tr="Leje i wieje zimny wiatr: zostajemy w środku, aż przestanie.", options=["dentro", "fuori", "sopra"],
    expl="Ochrona przed deszczem → zostajemy w środku: *dentro*.", hint="Jak jest na dworze?")
add("PC", "poza (miastem)", "fuori città", "prod", "miasto",
    tr="poza miastem", variants=["fuori dalla città", "fuori della città", "fuori di città", "fuori da città"],
    expl="Poza miastem → *fuori città* albo *fuori dalla città*.", hint="")
add("GF", "Il treno è fermo ___ stazione e non sappiamo quando riparte.", "fuori dalla", "prod", "podróże",
    tr="Pociąg stoi poza dworcem i nie wiemy, kiedy ruszy.", variants=["fuori della"],
    expl="*Fuori* + rodzajnik → *da* + *la* = *dalla*: *fuori dalla stazione*.", hint="Jaki rodzaj ma słowo *stazione*?")
add("GF", "Gli ospiti aspettano ___ cancelli del parco, ma l'ingresso apre alle nove.", "fuori dai", "prod", "kultura",
    tr="Goście czekają przed bramami parku, ale wejście otwiera się o dziewiątej.", variants=["fuori dei"],
    expl="*Fuori* + rodzajnik mnogi → *da* + *i* = *dai*: *fuori dai cancelli*.", hint="Jakiej liczby jest słowo *cancelli*?")
add("GF", "Giulia lavora spesso ___ casa: in treno, nei bar e nei parchi.", "fuori", "prod", "praca",
    tr="Giulia często pracuje poza domem: w pociągu, w barach i w parkach.", variants=["fuori di", "fuori da"],
    expl="Stałe wyrażenie → *fuori casa*, także *fuori di casa*.", hint="Co wyliczają słowa po dwukropku?")
add("GF", "Il museo è bellissimo, ma si trova ___ centro, vicino alla tangenziale.", "fuori dal", "prod", "miasto",
    tr="Muzeum jest piękne, ale leży poza centrum, przy obwodnicy.", variants=["fuori del"],
    expl="*Fuori* + *il* → *dal*: *fuori dal centro*.", hint="Gdzie przebiega obwodnica?")
add("PF", "Kolega pyta, gdzie czekasz. Odpowiedz, że stoisz na zewnątrz kina.", "Sono fuori dal cinema.", "prod", "kultura",
    tr="Jestem na zewnątrz kina.", variants=["Aspetto fuori dal cinema.", "Sono fuori del cinema.", "Sto fuori dal cinema.", "Aspetto fuori del cinema.", "Sono qui fuori dal cinema.", "Sono qui fuori del cinema."],
    expl="Na zewnątrz budynku → *fuori dal*: *fuori dal cinema*.")
for n, i in enumerate(items, 1):
    i["id"] = "D-%s-%03d" % (T, n)
with open(r"C:\Radek\Języki\Włoski\Przyimki\_build\banks\drip\loc.fuori.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for i in items:
        f.write(json.dumps(i, ensure_ascii=False) + "\n")
print(len(items))
