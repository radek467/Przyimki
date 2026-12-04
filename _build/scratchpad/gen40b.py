# -*- coding: utf-8 -*-
import json
B = "C:/Radek/Języki/Włoski/Przyimki/_build/banks/"
# ---- rules
rules = {"part": "L40", "title": "Przymiotniki + a, da, con, in",
 "rule": ["Przymiotnik łączy się z jednym przyimkiem i uczysz się go razem z nim: *interessato*, *abituato*, *simile*, *contrario*, *allergico* i *pronto* biorą <b>a</b>.",
          "*Diverso* bierze <b>da</b>, a *arrabbiato* bierze *con*, bo wskazujesz osobę.",
          "Granice: *bravo* bierze *in* przed nazwą przedmiotu i *a* przed bezokolicznikiem, a *pronto* przed rzeczownikiem bierze <b>per</b>."],
 "examples": [
  {"it": "Mario è molto interessato all'arte moderna.", "pl": "Mario jest bardzo zainteresowany sztuką nowoczesną."},
  {"it": "Le sue idee sono diverse dalle mie.", "pl": "Jego pomysły są inne niż moje."},
  {"it": "Ilaria è brava in geografia.", "pl": "Ilaria jest dobra z geografii."},
  {"it": "Il capo è contrario agli straordinari.", "pl": "Szef jest przeciwny nadgodzinom."}],
 "contrast": "Po polsku „zainteresowany czymś” i „przeciwny czemuś” nie mają przyimka, „uczulony na” i „zły na” mają „na”, a „inny niż” ma „niż”. Po włosku każdy przymiotnik ma własny przyimek: *a*, *con*, *da*, *in*. Ani *su*, ani *che*, ani *di*.",
 "induction": None}
json.dump(rules, open(B + "rules/L40.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
# ---- explain
ex = {"part": "L40", "sections": [
 {"h": "O co chodzi", "p": [
  "Ta lekcja uczy przymiotników, które łączą się z jednym przyimkiem: *interessato a*, *abituato a*, *simile a*, *contrario a*, *allergico a*, *pronto a*, *diverso da*, *arrabbiato con* i *bravo in*. Przyimek należy do przymiotnika tak samo jak jego znaczenie, więc uczysz się ich razem.",
  "Przykład: *Il vicino di Paolo è molto interessato alla politica locale.*"]},
 {"h": "Jak to jest po polsku", "p": [
  "Polski nie podpowiada tu przyimka. „Zainteresowany polityką” i „przeciwny nowemu prawu” nie mają przyimka, a po włosku zawsze stoi *a*. „Uczulony na” i „zły na” mają „na”, które kusi, żeby powiedzieć *su*; po włosku to *a* i *con*.",
  "„Inny niż” kusi, żeby użyć *che* albo *di*; po włosku stoi *da*. „Gotowy do” i „gotowy na” rozdzielają się na *a* i *per*."]},
 {"h": "Zasada", "p": [
  "Przyimek zostaje ten sam przy każdym rodzaju i liczbie: *interessato*, *interessata*, *interessati* i *interessate* biorą *a*. Zmienia się tylko forma zlana z rodzajnikiem: *a* + *il* to *al*, *a* + *la* to *alla*, *da* + *i* to *dai*.",
  "*Pronto a* stoi przed bezokolicznikiem, a *pronto per* przed rzeczownikiem. *Bravo in* stoi przed nazwą przedmiotu (*bravo in fisica*), a *bravo a* przed bezokolicznikiem (*bravo a nuotare*)."]},
 {"h": "Pułapki", "p": [
  "*Interessato da* znaczy co innego: „dotknięty czymś”. „Zainteresowany czymś” to zawsze *interessato a*.",
  "*Arrabbiato con* wprowadza osobę. Przyczynę wprowadza *per*: *arrabbiato per il rumore*.",
  "Przed *a* i samogłoską możesz usłyszeć *ad*: *abituato ad andare*.",
  "Przy *bravo* przed nazwą przedmiotu usłyszysz też *a* (*brava a matematica*), a przy *pronto* przed bezokolicznikiem też *per*. Zapamiętaj *in* i *a*, bo są częstsze."]},
 {"h": "Przykłady", "p": [
  "I turisti non sono abituati al caldo di agosto. – Turyści nie są przyzwyczajeni do sierpniowego upału.",
  "Il nuovo modello è simile a quello dell'anno scorso. – Nowy model jest podobny do zeszłorocznego.",
  "Le due versioni sono diverse dalle precedenti. – Obie wersje są inne niż poprzednie.",
  "Il cuoco è arrabbiato con il fornitore. – Kucharz jest zły na dostawcę.",
  "Gli studenti sono pronti per la gita. – Uczniowie są gotowi na wycieczkę.",
  "Il vicino è allergico alla polvere. – Sąsiad jest uczulony na kurz."]}]}
json.dump(ex, open(B + "explain/L40.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# ---- drip
T = "loc.di.fronte.a"; cs = ["TS-SPACE"]
items = []


def add(**k):
    d = {"variants": [], "options": None, "ok": None, "expl": "", "hint": "", "l1_contrast": "", "gloss": {}, "unlock": "ic", "tr": ""}
    d.update(k); t = d["type"]
    d["mode"] = "none" if t == "IC" else ("comp" if t == "PI" else "prod")
    if t == "IC":
        d["unlock"] = ""; d.pop("tr")
    if t == "FX":
        d["unlock"] = "learned"
    d.update(target=T, confusion_set=cs)
    items.append(d)


add(type="IC", prompt="di fronte a", answer="di fronte a", theme="miasto", it="di fronte a", pl="naprzeciw, wobec",
    ex={"it": "La banca è di fronte al municipio.", "pl": "Bank jest naprzeciw ratusza."}, congruent="n",
    contrast="Po polsku „naprzeciw ratusza” (dopełniacz, *kogo? czego?*) nie ma przyimka po „naprzeciw”; po włosku po *di fronte* dochodzi *a*: *di fronte al municipio*. To samo wyrażenie znaczy też „wobec”: *di fronte a un problema*.",
    forms=["di fronte a", "di fronte al", "di fronte allo", "di fronte alla", "di fronte all'", "di fronte ai", "di fronte agli", "di fronte alle"])
add(type="PI", prompt="Le due case si guardano da una parte all'altra della strada: la casa gialla è ___ casa rossa.", answer="di fronte alla",
    options=["di fronte alla", "lontano dalla", "accanto alla"],
    expl="Domy się widzą po dwóch stronach ulicy: <b>di fronte alla</b> *casa rossa*.", hint="Słowa *si guardano* mówią, jak stoją domy.",
    theme="dom", tr="Dwa domy patrzą na siebie po dwóch stronach ulicy: żółty dom stoi naprzeciw czerwonego.")
add(type="PI", prompt="Quando il capo si trova ___ un problema così grande, chiede un'idea a tutti.", answer="di fronte a",
    options=["di fronte a", "accanto a", "lontano da"],
    expl="Stanąć wobec problemu → <b>di fronte a</b> *un problema*, bo *un* nie łączy się z *a*.", hint="Słowo *problema* nie jest miejscem na mapie.",
    theme="praca", tr="Gdy szef staje wobec tak wielkiego problemu, prosi wszystkich o pomysł.")
add(type="PC", prompt="naprzeciw (banku)", answer="di fronte alla banca", variants=["di fronte a una banca"],
    expl="Naprzeciw czegoś → *di fronte a*; <b>di fronte alla</b> *banca*.", theme="miasto", tr="naprzeciw banku")
add(type="PC", prompt="naprzeciw (mnie)", answer="di fronte a me", variants=["davanti a me"],
    expl="Naprzeciw kogoś → *di fronte a*; przed zaimkiem bez rodzajnika: <b>di fronte a</b> *me*.", theme="rodzina", tr="naprzeciw mnie")
add(type="GF", prompt="Siamo seduti uno ___ altro, così parliamo senza alzare la voce.", answer="di fronte all'", variants=["davanti all'"],
    expl="Siedzicie twarzą w twarz: <b>di fronte all'</b> *altro*, bo *l'* łączy się z *a*.", hint="Przed *altro* rodzajnik traci samogłoskę.",
    theme="czas wolny", tr="Siedzimy naprzeciwko siebie, więc rozmawiamy bez podnoszenia głosu.")
add(type="GF", prompt="Il museo si trova ___ teatro, sull'altro lato della piazza.", answer="di fronte al", variants=["davanti al"],
    expl="Po drugiej stronie placu → <b>di fronte al</b> *teatro*.", hint="Rodzaj słowa *teatro* wchodzi do luki.",
    theme="kultura", tr="Muzeum stoi naprzeciw teatru, po drugiej stronie placu.")
add(type="GF", prompt="___ un problema così, nessuno in ufficio sa bene cosa dire.", answer="Di fronte a", variants=["Davanti a"],
    expl="Wobec problemu → <b>di fronte a</b> *un problema*; na początku zdania wielka litera.", hint="Wyraz przed przecinkiem otwiera zdanie.",
    theme="biuro", tr="Wobec takiego problemu nikt w biurze nie wie, co powiedzieć.")
add(type="PF", prompt="Kolega pyta, gdzie mieszkasz. Powiedz, że twój dom stoi naprzeciw parku.", answer="La mia casa è di fronte al parco.",
    variants=["Casa mia è di fronte al parco.", "Abito di fronte al parco.", "La casa è di fronte al parco.", "La mia casa è davanti al parco.",
              "Abito davanti al parco.", "Casa mia è davanti al parco.", "Abito in una casa di fronte al parco.", "Ho casa di fronte al parco.",
              "Vivo di fronte al parco.", "La mia casa è proprio di fronte al parco."],
    expl="Naprzeciw czegoś → *di fronte a*: <b>di fronte al</b> *parco*.", theme="dom", tr="Mój dom stoi naprzeciw parku.")
add(type="FX", prompt="Pamiętaj: di fronte a qualcuno / qualcosa.\nLa scuola è di fronte la farmacia.", answer="La scuola è di fronte alla farmacia.",
    expl="Po *di fronte* potrzebny jest przyimek *a*, złączony z rodzajnikiem: <b>di fronte alla</b> *farmacia*.", hint="Błąd stoi tuż po *fronte*.",
    theme="miasto", l1_contrast="Po polsku „naprzeciw apteki” ma jeden wyraz, po włosku po *di fronte* dochodzi jeszcze *a*.",
    tr="Szkoła jest naprzeciw apteki.")
for n, it in enumerate(items, 1):
    it["id"] = f"D-{T}-{n:03d}"
ORDER = ["id", "type", "target", "prompt", "answer", "variants", "options", "ok", "expl", "hint", "mode", "confusion_set", "l1_contrast", "theme", "gloss", "unlock", "tr"]
with open(B + f"drip/{T}.jsonl", "w", encoding="utf-8") as f:
    for it in items:
        d = {k: it[k] for k in ORDER if k in it}
        for k in it:
            d.setdefault(k, it[k])
        d["variants"] = [v for v in dict.fromkeys(d["variants"]) if v != d["answer"]]
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
