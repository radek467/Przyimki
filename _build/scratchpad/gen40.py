# -*- coding: utf-8 -*-
import json
B = "C:/Radek/Języki/Włoski/Przyimki/_build/banks/"
AR = ["a", "al", "allo", "alla", "all'", "ai", "agli", "alle", "ad"]
DA = ["da", "dal", "dallo", "dalla", "dall'", "dai", "dagli", "dalle"]
COP = {"s": ["è", "sono", "sei", "era"], "p": ["sono", "siamo", "siete", "erano"]}


def gn(stem, plural_i="i", plural_e="e"):
    return [(stem + "o", "s"), (stem + "a", "s"), (stem + plural_i, "p"), (stem + plural_e, "p")]


def forms(adjs, preps):
    out = []
    for adj, n in adjs:
        for p in preps:
            out.append(f"{adj} {p}")
            for c in COP[n]:
                out.append(f"{c} {adj} {p}")
    return list(dict.fromkeys(out))


def vset(adjs, rest):
    out = []
    for adj, n in adjs:
        out.append(f"{adj} {rest}")
        for c in COP[n]:
            out.append(f"{c} {adj} {rest}")
    return out


INT = gn("interessat")
ABI = gn("abituat")
SIM = [("simile", "s"), ("simili", "p")]
DIV = gn("divers")
CON = [("contrario", "s"), ("contraria", "s"), ("contrari", "p"), ("contrarie", "p")]
ALL = [("allergico", "s"), ("allergica", "s"), ("allergici", "p"), ("allergiche", "p")]
ARR = gn("arrabbiat")
BRA = gn("brav")
PRO = gn("pront")

items = []


def add(**k):
    d = {"variants": [], "options": None, "ok": None, "expl": "", "hint": "", "l1_contrast": "", "gloss": {}, "unlock": "ic", "tr": ""}
    d.update(k)
    t = d["type"]
    d["mode"] = "none" if t == "IC" else ("comp" if t == "PI" else "prod")
    if t == "IC":
        d["unlock"] = ""
        d.pop("tr")
    if t == "FX":
        d["unlock"] = "learned"
    items.append(d)


def IC(target, it, pl, exit_, expl_pl, cong, contrast, fm, cs, theme):
    add(type="IC", target=target, prompt=it, answer=it, confusion_set=cs, theme=theme, it=it, pl=pl,
        ex={"it": exit_, "pl": expl_pl}, congruent=cong, contrast=contrast, forms=fm)


# ---------- interessato
T = "adj.interessato"; cs = ["a"]
IC(T, "interessato a qualcosa", "zainteresowany czymś", "Marta è molto interessata all'archeologia.",
   "Marta jest bardzo zainteresowana archeologią.", "n",
   "Po polsku „zainteresowany historią” stoi w narzędniku, bez przyimka; po włosku dochodzi *a*: *interessato alla storia*. Nie mów *con*.",
   forms(INT, AR), cs, "kultura")
add(type="PI", target=T, prompt="Il direttore ___ nostra proposta e vuole un incontro già la settimana prossima.", answer="è interessato alla",
    options=["è interessato alla", "è contrario alla", "rinuncia alla"],
    expl="Chce spotkania, więc propozycja go interesuje: <b>è interessato alla</b> *nostra proposta*.",
    hint="Druga część zdania mówi, co dyrektor chce zrobić.", confusion_set=cs, theme="praca",
    tr="Dyrektor jest zainteresowany naszą propozycją i chce się spotkać już w przyszłym tygodniu.")
add(type="PC", target=T, prompt="zainteresowany (muzyką)", answer="interessato alla musica",
    variants=vset(INT, "alla musica"),
    expl="Zainteresowany czymś → *interessato a*; *a* + *la* → <b>interessato alla</b> *musica*.",
    confusion_set=cs, theme="kultura", tr="zainteresowany muzyką")
add(type="GF", target=T, prompt="Giulia è molto interessata ___ fotografia e passa i weekend nei musei e nelle mostre.", answer="alla",
    expl="Po *interessato* stoi *a*, a przed *la fotografia* łączy się w <b>alla</b>.",
    hint="Rodzajnik przy słowie *fotografia* wchodzi do luki.", confusion_set=cs, theme="czas wolny",
    tr="Giulia bardzo interesuje się fotografią i spędza weekendy w muzeach i na wystawach.")
add(type="GF", target=T, prompt="I ragazzi ___ corso di cucina: hanno già letto il programma e chiesto il prezzo.", answer="sono interessati al",
    expl="Zainteresowani kursem → *interessato a*; *a* + *il* → <b>sono interessati al</b> *corso*.",
    hint="Po luce stoi samo *corso*, bez innych słów.", confusion_set=cs, theme="szkoła",
    tr="Chłopcy są zainteresowani kursem gotowania: przeczytali już program i zapytali o cenę.")
add(type="PF", target=T, prompt="Koleżanka pyta, co słychać u Anny. Powiedz, że Anna jest zainteresowana kursem hiszpańskiego.",
    answer="Anna è interessata al corso di spagnolo.",
    variants=["Anna è interessata a un corso di spagnolo.", "Anna è interessata ad un corso di spagnolo.", "Anna è interessata al corso di lingua spagnola.",
              "Anna è molto interessata al corso di spagnolo.", "Anna è interessata a un corso di lingua spagnola.", "È interessata al corso di spagnolo.",
              "Anna è interessata allo spagnolo.", "Anna è interessata al corso."],
    expl="Zainteresowana czymś → *interessato a*: <b>è interessata al</b> *corso*.", confusion_set=cs, theme="szkoła",
    tr="Anna jest zainteresowana kursem hiszpańskiego.")
add(type="FX", target=T, prompt="Pamiętaj: interessato a qualcosa.\nIl figlio di Paola è interessato con la storia romana.",
    answer="Il figlio di Paola è interessato alla storia romana.",
    expl="Zainteresowany czymś → *interessato a*: <b>interessato alla</b> *storia*, nie *con*.",
    hint="Sprawdź przyimek po *interessato*.", confusion_set=cs, theme="szkoła",
    l1_contrast="Polski narzędnik („zainteresowany historią”) nie ma przyimka, więc kusi *con*.",
    tr="Syn Pauli interesuje się historią Rzymu.")

# ---------- abituato
T = "adj.abituato"
IC(T, "abituato a qualcosa / a + infinito", "przyzwyczajony do", "La nonna di Chiara è abituata ad alzarsi alle cinque.",
   "Babcia Chiary jest przyzwyczajona do wstawania o piątej.", "y", "", forms(ABI, AR), cs, "rodzina")
add(type="PI", target=T, prompt="Dopo dieci anni in Norvegia, Luca ___ inverni lunghi e bui.", answer="è abituato agli",
    options=["è abituato agli", "è contrario agli", "è interessato agli"],
    expl="Dziesięć lat w Norwegii → przywykł: <b>è abituato agli</b> *inverni*.",
    hint="Słowa *dopo dieci anni* mówią o czasie spędzonym na miejscu.", confusion_set=cs, theme="podróże",
    tr="Po dziesięciu latach w Norwegii Luca jest przyzwyczajony do długich, ciemnych zim.")
add(type="PC", target=T, prompt="przyzwyczajony do (hałasu)", answer="abituato al rumore", variants=vset(ABI, "al rumore"),
    expl="Przyzwyczajony do czegoś → *abituato a*; <b>abituato al</b> *rumore*.", confusion_set=cs, theme="miasto",
    tr="przyzwyczajony do hałasu")
add(type="GF", target=T, prompt="Luca non è abituato ___ camminare tanto: dopo due ore ha già mal di piedi.", answer="a",
    expl="Przed bezokolicznikiem po *abituato* stoi <b>a</b>: *abituato a camminare*.",
    hint="Po luce stoi bezokolicznik *camminare*.", confusion_set=cs, theme="zdrowie",
    tr="Luca nie jest przyzwyczajony do dużego chodzenia: po dwóch godzinach bolą go już stopy.")
add(type="GF", target=T, prompt="Dopo l'estate in Sicilia le due sorelle non sono più abituate ___ freddo della loro città.", answer="al",
    expl="Przyzwyczajone do czegoś → *abituato a*; <b>al</b> *freddo*, bo *freddo* jest rodzaju męskiego.",
    hint="Rodzajnik przy słowie *freddo* wchodzi do luki.", confusion_set=cs, theme="pogoda",
    tr="Po lecie na Sycylii siostry nie są już przyzwyczajone do zimna w swoim mieście.")
add(type="PF", target=T, prompt="Kolega dziwi się, że Paolo wstaje tak wcześnie. Powiedz, że Paolo jest przyzwyczajony do wstawania o piątej.",
    answer="Paolo è abituato ad alzarsi alle cinque.",
    variants=["Paolo è abituato a svegliarsi alle cinque.", "Paolo è abituato a alzarsi alle cinque.", "È abituato ad alzarsi alle cinque.",
              "È abituato a svegliarsi alle cinque.", "Paolo è abituato ad alzarsi alle 5.", "Paolo è abituato a svegliarsi alle 5.",
              "Paolo è abituato a svegliarsi presto."],
    expl="Przyzwyczajony do robienia czegoś → *abituato a* + bezokolicznik: <b>è abituato ad</b> *alzarsi*.",
    confusion_set=cs, theme="dom", tr="Paolo jest przyzwyczajony do wstawania o piątej.")

# ---------- simile
T = "adj.simile"
IC(T, "simile a qualcosa / qualcuno", "podobny do", "Il tuo cellulare è simile al mio.", "Twój telefon jest podobny do mojego.", "y", "",
   forms(SIM, AR), cs, "technologia")
add(type="PI", target=T, prompt="Io e Anna abbiamo gli stessi gusti: il mio parere è quasi sempre ___ suo.", answer="simile al",
    options=["simile al", "diverso dal", "contrario al"],
    expl="Te same gusta → opinie są podobne: <b>simile al</b> *suo*.", hint="Słowo *stessi* opisuje gusta obojga.",
    confusion_set=cs, theme="rodzina",
    tr="Ja i Anna mamy te same gusta: moja opinia jest prawie zawsze podobna do jej opinii.")
add(type="PC", target=T, prompt="podobny do (Marii)", answer="simile a Maria",
    variants=["è simile a Maria", "sono simile a Maria", "sei simile a Maria", "era simile a Maria", "simili a Maria", "sono simili a Maria", "siamo simili a Maria"],
    expl="Podobny do kogoś → *simile a*: <b>simile a</b> *Maria*, bez rodzajnika przy imieniu.", confusion_set=cs, theme="rodzina",
    tr="podobny do Marii")
add(type="GF", target=T, prompt="Il nuovo ristorante è molto simile ___ vecchio: stesso menù, stessi camerieri.", answer="al",
    expl="Podobny do czegoś → *simile a*; <b>al</b> *vecchio*, bo to *il vecchio*.",
    hint="Po luce stoi przymiotnik *vecchio* użyty jak rzeczownik.", confusion_set=cs, theme="jedzenie",
    tr="Nowa restauracja jest bardzo podobna do starej: to samo menu, ci sami kelnerzy.")
add(type="GF", target=T, prompt="Con le sue piazze larghe, questa città è simile ___ Torino.", answer="a",
    expl="Podobny do miasta → *simile a*: <b>simile a</b> *Torino*, bez rodzajnika.",
    hint="Nazwa miasta po luce nie ma rodzajnika.", confusion_set=cs, theme="podróże",
    tr="Ze swoimi szerokimi placami to miasto jest podobne do Turynu.")
add(type="PF", target=T, prompt="Znajomy pyta o styl Marka. Powiedz, że jest podobny do stylu jego ojca.",
    answer="Lo stile di Marco è simile a quello di suo padre.",
    variants=["Lo stile di Marco è simile a quello di suo papà.", "Marco ha uno stile simile a quello di suo padre.", "Lo stile di Marco è simile a quello del padre.",
              "Il suo stile è simile a quello di suo padre.", "Lo stile di Marco è simile a quello del suo papà.", "Marco ha uno stile simile a quello del padre."],
    expl="Podobny do czegoś → *simile a*: <b>simile a</b> *quello di suo padre*.", confusion_set=cs, theme="rodzina",
    tr="Styl Marka jest podobny do stylu jego ojca.")

# ---------- diverso
T = "adj.diverso"; cs = ["da"]
IC(T, "diverso da qualcosa / qualcuno", "inny niż, różny od", "Questa strada è diversa dalle altre.", "Ta ulica jest inna niż pozostałe.", "p",
   "Po polsku „inny niż” ma „niż”, które kusi, żeby powiedzieć *che* albo *di*; po włosku *diverso da*: *diverso da me*.",
   forms(DIV, DA), cs, "miasto")
add(type="PI", target=T, prompt="Il film doveva essere una commedia, ma è molto ___ quello che dicevano.", answer="diverso da",
    options=["diverso da", "simile a", "contrario a"],
    expl="Film okazał się inny, niż mówiono: <b>diverso da</b> *quello che*.", hint="Słowo *ma* odwraca to, co było przed nim.",
    confusion_set=cs, theme="kultura", tr="Film miał być komedią, ale jest bardzo inny niż to, co mówiono.")
add(type="PC", target=T, prompt="inny niż (inni)", answer="diverso dagli altri", variants=vset(DIV, "dagli altri"),
    expl="Inny niż ktoś → *diverso da*; *da* + *gli* → <b>diverso dagli</b> *altri*.", confusion_set=cs, theme="praca",
    tr="inny niż inni")
add(type="GF", target=T, prompt="Il mio carattere è molto diverso ___ quello di mio fratello.", answer="da",
    expl="Inny niż coś → *diverso da*; przed zaimkiem *quello* nie ma rodzajnika: <b>da</b> *quello*.",
    hint="Po luce stoi *quello*, a nie rzeczownik.", confusion_set=cs, theme="rodzina",
    tr="Mój charakter jest bardzo inny niż charakter mojego brata.")
add(type="GF", target=T, prompt="Questo formaggio ha un sapore diverso ___ formaggi che compro di solito.", answer="dai",
    expl="Inny niż coś → *diverso da*; *da* + *i* → <b>dai</b> *formaggi*.",
    hint="Liczba mnoga rzeczownika *formaggi* decyduje o formie.", confusion_set=cs, theme="jedzenie",
    tr="Ten ser ma inny smak niż sery, które zwykle kupuję.")
add(type="PF", target=T, prompt="Kolega pyta, czy nowe biuro Eleny przypomina stare. Powiedz, że jest zupełnie inne niż stare.",
    answer="È completamente diverso dal vecchio.",
    variants=["È molto diverso dal vecchio.", "È del tutto diverso dal vecchio.", "Il nuovo ufficio è completamente diverso dal vecchio.",
              "Il nuovo ufficio è molto diverso dal vecchio.", "È diverso dal vecchio.", "È totalmente diverso dal vecchio.",
              "È completamente diverso dal vecchio ufficio.", "Il nuovo ufficio è completamente diverso dal vecchio ufficio.",
              "Il nuovo è completamente diverso dal vecchio.", "Il nuovo è molto diverso dal vecchio.", "È molto diverso dal vecchio ufficio.",
              "È totalmente diverso dal vecchio ufficio."],
    expl="Inny niż coś → *diverso da*; <b>diverso dal</b> *vecchio*.", confusion_set=cs, theme="biuro",
    tr="Jest zupełnie inne niż stare.")
add(type="FX", target=T, prompt="Pamiętaj: diverso da qualcosa.\nQuesto telefono è molto diverso che il mio.", answer="Questo telefono è molto diverso dal mio.",
    expl="Inny niż coś → *diverso da*: <b>diverso dal</b> *mio*, nie *che*.", hint="Sprawdź słowo, które łączy dwa telefony.",
    confusion_set=cs, theme="technologia", l1_contrast="Polskie „niż” kusi, żeby zbudować zdanie jak porównanie z *che*.",
    tr="Ten telefon jest bardzo inny niż mój.")

# ---------- contrario
T = "adj.contrario"; cs = ["a"]
IC(T, "contrario a qualcosa", "przeciwny czemuś", "Molti genitori sono contrari alle lezioni di sabato.",
   "Wielu rodziców jest przeciwnych lekcjom w soboty.", "y", "", forms(CON, AR), cs, "wiadomości")
add(type="PI", target=T, prompt="Molti abitanti protestano in piazza: sono ___ nuovo parcheggio vicino al parco.", answer="contrari al",
    options=["contrari al", "interessati al", "abituati al"],
    expl="Protestują, więc są przeciw: <b>contrari al</b> *nuovo parcheggio*.",
    hint="Słowo *protestano* mówi, po której stronie stoją mieszkańcy.", confusion_set=cs, theme="miasto",
    tr="Wielu mieszkańców protestuje na placu: są przeciwni nowemu parkingowi przy parku.")
add(type="PC", target=T, prompt="przeciwny (nowemu prawu)", answer="contrario alla nuova legge", variants=vset(CON, "alla nuova legge"),
    expl="Przeciwny czemuś → *contrario a*; <b>contrario alla</b> *nuova legge*.", confusion_set=cs, theme="wiadomości",
    tr="przeciwny nowemu prawu")
add(type="GF", target=T, prompt="Il sindaco è contrario ___ costruzione di un nuovo centro commerciale in periferia.", answer="alla", gloss={"sindaco": "burmistrz"},
    expl="Przeciwny czemuś → *contrario a*; <b>alla</b> *costruzione*, bo to rodzaj żeński.",
    hint="Rodzaj słowa *costruzione* wchodzi do luki.", confusion_set=cs, theme="wiadomości",
    tr="Burmistrz jest przeciwny budowie nowego centrum handlowego na peryferiach.")
add(type="GF", target=T, prompt="Il padre di Elena è contrario ___ viaggiare di notte: dice che è troppo pericoloso.", answer="a",
    expl="Przed bezokolicznikiem po *contrario* stoi <b>a</b>: *contrario a viaggiare*.", hint="Po luce stoi bezokolicznik.",
    confusion_set=cs, theme="podróże", tr="Ojciec Eleny jest przeciwny podróżowaniu nocą: mówi, że to zbyt niebezpieczne.")
add(type="PF", target=T, prompt="Szef pyta, co sądzi Luca o zmianie godzin pracy. Powiedz, że Luca jest przeciwny tej zmianie.",
    answer="Luca è contrario al cambio dell'orario di lavoro.",
    variants=["Luca è contrario al cambiamento dell'orario di lavoro.", "Luca è contrario al cambio degli orari di lavoro.",
              "Luca è contrario a cambiare l'orario di lavoro.", "Luca è contrario al cambio di orario.", "È contrario al cambio dell'orario.",
              "Luca è contrario al cambio di orario di lavoro.", "Luca è contrario alla modifica dell'orario di lavoro.",
              "Luca è contrario al cambio dell'orario.", "È contrario al cambio dell'orario di lavoro.", "Luca è contrario al cambiamento.",
              "Luca è contrario al cambiamento degli orari.", "Luca è contrario alla modifica degli orari.", "Luca è contrario a cambiare gli orari."],
    expl="Przeciwny czemuś → *contrario a*: <b>è contrario al</b> *cambio*.", confusion_set=cs, theme="praca",
    tr="Luca jest przeciwny zmianie godzin pracy.")

# ---------- allergico
T = "adj.allergico"
IC(T, "allergico a qualcosa", "uczulony na", "Il piccolo Dario è allergico al cioccolato.", "Mały Dario jest uczulony na czekoladę.", "n",
   "Po polsku „uczulony na” (biernik, *kogo? co?*) ma „na”; po włosku to *a*, nie *su*: *allergico alle fragole*.",
   forms(ALL, AR), cs, "zdrowie")
add(type="PI", target=T, prompt="Marta non mangia mai la frutta secca: ___ noci e sta subito male.", answer="è allergica alle",
    options=["è allergica alle", "è contraria alle", "è abituata alle"],
    expl="Od razu źle się czuje, więc jest uczulona: <b>è allergica alle</b> *noci*.",
    hint="Słowa *sta subito male* mówią o ciele, nie o poglądach.", gloss={"noci": "orzechy"}, confusion_set=cs, theme="zdrowie",
    tr="Marta nigdy nie je bakalii: jest uczulona na orzechy i od razu źle się czuje.")
add(type="PC", target=T, prompt="uczulony na (kota)", answer="allergico al gatto",
    variants=vset(ALL, "al gatto") + vset(ALL, "ai gatti"),
    expl="Uczulony na coś → *allergico a*; <b>allergico al</b> *gatto*.", confusion_set=cs, theme="zdrowie",
    tr="uczulony na kota")
add(type="GF", target=T, prompt="Il bambino è allergico ___ latte, quindi a colazione prende solo il tè.", answer="al",
    expl="Uczulony na coś → *allergico a*; <b>al</b> *latte*.", hint="Słowo *latte* jest rodzaju męskiego.",
    confusion_set=cs, theme="jedzenie", tr="Dziecko jest uczulone na mleko, więc na śniadanie pije tylko herbatę.")
add(type="GF", target=T, prompt="Luisa starnutisce appena entra da Sandra, perché è allergica ___ peli del suo gatto.", answer="ai",
    expl="Uczulona na coś → *allergico a*; *a* + *i* → <b>ai</b> *peli*.", hint="Liczba mnoga słowa *peli* decyduje o formie.",
    confusion_set=cs, theme="dom", tr="Luisa kicha, gdy tylko wejdzie do Sandry, bo jest uczulona na sierść jej kota.")
add(type="PF", target=T, prompt="Koleżanka częstuje ciastem z orzechami. Powiedz, że Giorgio ich nie je, bo jest na nie uczulony.",
    answer="Giorgio non le mangia perché è allergico alle noci.",
    variants=["Giorgio non le mangia perché è allergico.", "Giorgio non mangia le noci perché è allergico.", "Giorgio non mangia le noci, è allergico.",
              "Giorgio è allergico alle noci.", "Non le mangia perché è allergico alle noci.", "Giorgio non mangia la torta perché è allergico alle noci.",
              "Giorgio non la mangia perché è allergico alle noci.", "Giorgio non ne mangia perché è allergico alle noci.",
              "Giorgio non mangia le noci perché è allergico alle noci.", "Giorgio non mangia il dolce perché è allergico alle noci."],
    expl="Uczulony na coś → *allergico a*: <b>è allergico alle</b> *noci*.", gloss={"noci": "orzechy"}, confusion_set=cs, theme="jedzenie",
    tr="Giorgio ich nie je, bo jest uczulony na orzechy.")
add(type="FX", target=T, prompt="Pamiętaj: allergico a qualcosa.\nLa figlia di Anna è allergica sulle fragole.",
    answer="La figlia di Anna è allergica alle fragole.",
    expl="Uczulony na coś → *allergico a*: <b>allergica alle</b> *fragole*, nie *su*.", hint="Sprawdź słowo przed *fragole*.",
    confusion_set=cs, theme="jedzenie", l1_contrast="Polskie „uczulona na truskawki” kusi, żeby powiedzieć *su*.",
    tr="Córka Anny jest uczulona na truskawki.")

# ---------- arrabbiato
T = "adj.arrabbiato"; cs = ["con"]
IC(T, "arrabbiato con qualcuno", "zły na kogoś", "Sara è arrabbiata con suo fratello da ieri.", "Sara jest zła na brata od wczoraj.", "n",
   "Po polsku „zły na” (biernik, *kogo? co?*) ma „na”; po włosku to *con*, nie *su*: *arrabbiato con Luca*. Przyczynę wprowadza *per*: *arrabbiato per il ritardo*.",
   forms(ARR, ["con", "per"]), cs, "rodzina")
add(type="PI", target=T, prompt="Da due giorni Luca non risponde ai messaggi di Marta: ___ lei perché ha dimenticato il suo compleanno.",
    answer="è arrabbiato con", options=["è arrabbiato con", "è d'accordo con", "parla con"],
    expl="Nie odpisuje, bo jest obrażony: <b>è arrabbiato con</b> *lei*.", hint="Słowa *non risponde* mówią o relacji Luki z Martą.",
    confusion_set=cs, theme="rodzina",
    tr="Od dwóch dni Luca nie odpisuje na wiadomości Marty: jest na nią zły, bo zapomniała o jego urodzinach.")
add(type="PC", target=T, prompt="zły na (Annę)", answer="arrabbiato con Anna", variants=vset(ARR, "con Anna"),
    expl="Zły na kogoś → *arrabbiato con*: <b>arrabbiato con</b> *Anna*.", confusion_set=cs, theme="rodzina", tr="zły na Annę")
add(type="GF", target=T, prompt="Il capo è arrabbiato ___ tutti i colleghi perché il progetto è ancora in ritardo.", answer="con",
    expl="Zły na osoby → *arrabbiato con*: <b>con</b> *tutti i colleghi*.", hint="Po luce stoją ludzie, nie rzecz.",
    confusion_set=cs, theme="praca", tr="Szef jest zły na wszystkich kolegów, bo projekt nadal jest opóźniony.")
add(type="GF", target=T, prompt="Marco non parla più a Elena: è ancora ___ lei dopo la lite di sabato.", answer="arrabbiato con",
    expl="Zły na kogoś → *arrabbiato con*: <b>arrabbiato con</b> *lei*.",
    hint="Zdanie przed dwukropkiem mówi, jak wygląda ich kontakt.", confusion_set=cs, theme="rodzina",
    tr="Marco nie rozmawia już z Eleną: wciąż jest na nią zły po kłótni w sobotę.")
add(type="PF", target=T, prompt="Znajoma pyta, dlaczego Anna nie przyszła. Powiedz, że jest zła na kolegę, bo spóźnił się na spotkanie.",
    answer="Anna è arrabbiata con il collega perché è arrivato in ritardo.",
    variants=["Anna è arrabbiata con un collega perché è arrivato in ritardo.", "Anna è arrabbiata con il collega perché è arrivato tardi.",
              "Anna è arrabbiata col collega perché è arrivato in ritardo.", "È arrabbiata con il collega perché è arrivato in ritardo.",
              "Anna è arrabbiata con il collega perché è arrivato in ritardo all'appuntamento.",
              "Anna è arrabbiata con il collega perché è arrivato in ritardo alla riunione.",
              "Anna è arrabbiata con il suo collega perché è arrivato in ritardo.", "Anna è arrabbiata con il collega perché è in ritardo.",
              "Anna è arrabbiata con il collega perché è arrivato tardi alla riunione.",
              "Anna è arrabbiata con il collega perché è arrivato tardi all'appuntamento.", "Anna è arrabbiata col collega perché è arrivato tardi.",
              "Anna è arrabbiata con il collega perché è arrivato in ritardo all'incontro."],
    expl="Zły na kogoś → *arrabbiato con*: <b>è arrabbiata con</b> *il collega*.", confusion_set=cs, theme="biuro",
    tr="Anna jest zła na kolegę, bo spóźnił się na spotkanie.")
add(type="FX", target=T, prompt="Pamiętaj: arrabbiato con qualcuno.\nIl professore è arrabbiato su due studenti che hanno copiato il compito.",
    answer="Il professore è arrabbiato con due studenti che hanno copiato il compito.",
    expl="Zły na kogoś → *arrabbiato con*: <b>arrabbiato con</b> *due studenti*, nie *su*.",
    hint="Sprawdź przyimek tuż po *arrabbiato*.", confusion_set=cs, theme="szkoła",
    l1_contrast="Polskie „zły na uczniów” kusi, żeby powiedzieć *su*.", tr="Profesor jest zły na dwóch uczniów, którzy przepisali zadanie.")

# ---------- bravo
T = "adj.bravo"; cs = ["in"]
IC(T, "bravo in qualcosa / a + infinito", "dobry w (dziedzinie), dobry w robieniu", "Chiara è bravissima in storia dell'arte.",
   "Chiara jest świetna z historii sztuki.", "y", "", forms(BRA, ["in", "a", "ad"]), cs, "szkoła")
add(type="PI", target=T, prompt="Elena è la prima della classe: ___ matematica e storia.", answer="è brava in",
    options=["è brava in", "ha paura di", "parla di"],
    expl="Pierwsza w klasie → jest dobra w przedmiocie: <b>è brava in</b> *matematica*.",
    hint="Słowa *la prima della classe* mówią, jak Elena wypada na tle innych.", confusion_set=cs, theme="szkoła",
    tr="Elena jest najlepsza w klasie: jest dobra z matematyki i historii.")
add(type="PI", target=T, prompt="Luca ___ cucinare: i suoi risotti sono famosi in tutto il quartiere.", answer="è bravo a",
    options=["è bravo a", "è contrario a", "è pronto a"],
    expl="Znane risotta → dobry w gotowaniu: <b>è bravo a</b> *cucinare*.", hint="Słowo *famosi* mówi, jak wypadają dania Luki.",
    confusion_set=cs, theme="jedzenie", tr="Luca jest dobry w gotowaniu: jego risotta są znane w całej dzielnicy.")
add(type="PC", target=T, prompt="dobry w (historii)", answer="bravo in storia",
    variants=vset(BRA, "in storia") + vset(BRA, "a storia"),
    expl="Dobry w przedmiocie → *bravo in*: <b>bravo in</b> *storia*.", confusion_set=cs, theme="szkoła", tr="dobry z historii")
add(type="GF", target=T, prompt="Sara è bravissima ___ inglese, ma ha ancora qualche problema con il tedesco.", answer="in", variants=["a"], gloss={"bravissima": "bardzo dobra"},
    expl="Dobra w przedmiocie → *bravo in*: <b>bravissima in</b> *inglese*.", hint="Słowo *inglese* nazywa przedmiot nauki.",
    confusion_set=cs, theme="szkoła", tr="Sara jest świetna z angielskiego, ale ma jeszcze kłopoty z niemieckim.")
add(type="GF", target=T, prompt="Giulio è molto bravo ___ disegnare: ha fatto il ritratto di tutta la classe.", answer="a", gloss={"ritratto": "portret"},
    expl="Przed bezokolicznikiem po *bravo* stoi <b>a</b>: *bravo a disegnare*.", hint="Po luce stoi bezokolicznik.",
    confusion_set=cs, theme="kultura", tr="Giulio jest bardzo dobry w rysowaniu: narysował portret całej klasy.")
add(type="PF", target=T, prompt="Nauczyciel pyta, kto pomoże z chemią. Powiedz, że Marta jest bardzo dobra z chemii.",
    answer="Marta è molto brava in chimica.",
    variants=["Marta è bravissima in chimica.", "Marta è brava in chimica.", "È molto brava in chimica.", "È bravissima in chimica.",
              "Marta è molto brava a chimica.", "Marta è bravissima a chimica.", "Marta è brava a chimica.", "È brava in chimica.",
              "È molto brava a chimica."],
    expl="Dobra w przedmiocie → *bravo in*: <b>è brava in</b> *chimica*.", confusion_set=cs, theme="szkoła",
    tr="Marta jest bardzo dobra z chemii.")

# ---------- pronto
T = "adj.pronto"; cs = ["a"]
IC(T, "pronto a + infinito / pronto per qualcosa", "gotowy do, gotowy na", "Le valigie sono chiuse e siamo pronti a partire.",
   "Walizki są zamknięte i jesteśmy gotowi do wyjazdu.", "p",
   "Po polsku „gotowy do” i „gotowy na” brzmią podobnie; po włosku przed bezokolicznikiem stoi *a* (*pronto a uscire*), a przed rzeczownikiem *per* (*pronto per la festa*).",
   forms(PRO, ["a", "ad", "per"]), cs, "podróże")
add(type="PI", target=T, prompt="I biglietti sono già in tasca e le valigie sono chiuse: la squadra è ___ partire.", answer="pronta a",
    options=["pronta a", "contraria a", "abituata a"],
    expl="Bilety i walizki gotowe → drużyna jest gotowa: <b>pronta a</b> *partire*.",
    hint="Słowa *biglietti* i *valigie* mówią, na jakim etapie jest drużyna.", confusion_set=cs, theme="podróże",
    tr="Bilety są już w kieszeni, a walizki zamknięte: drużyna jest gotowa do wyjazdu.")
add(type="PC", target=T, prompt="gotowy na (egzamin)", answer="pronto per l'esame",
    variants=vset(PRO, "per l'esame") + ["pronto all'esame", "pronta all'esame", "pronti all'esame", "pronte all'esame"],
    expl="Gotowy na coś → *pronto per* + rzeczownik: <b>pronto per</b> *l'esame*.", confusion_set=cs, theme="szkoła",
    tr="gotowy na egzamin")
add(type="GF", target=T, prompt="Il treno parte tra un minuto e i ragazzi non sono ancora pronti ___ salire.", answer="a", variants=["per"],
    expl="Gotowy do zrobienia czegoś → *pronto a* + bezokolicznik: <b>pronti a</b> *salire*.",
    hint="Po luce stoi bezokolicznik *salire*.", confusion_set=cs, theme="podróże",
    tr="Pociąg odjeżdża za minutę, a chłopcy nie są jeszcze gotowi, żeby wsiąść.")
add(type="GF", target=T, prompt="Il medico è ___ ricevere i pazienti già alle otto, se qualcuno ha un'urgenza.", answer="pronto a", variants=["pronto per"], gloss={"urgenza": "pilny przypadek"},
    expl="Gotowy do zrobienia czegoś → *pronto a* + bezokolicznik: <b>pronto a</b> *ricevere*.",
    hint="Zdanie warunkowe po przecinku pokazuje, od czego zależy lekarz.", confusion_set=cs, theme="zdrowie",
    tr="Lekarz jest gotowy przyjmować pacjentów już o ósmej, jeśli ktoś ma pilny przypadek.")
add(type="PF", target=T, prompt="Trener pyta, jak wygląda sytuacja. Powiedz, że jesteście gotowi zacząć trening.",
    answer="Siamo pronti a cominciare l'allenamento.",
    variants=["Siamo pronti a iniziare l'allenamento.", "Siamo pronti per cominciare l'allenamento.", "Siamo pronti per iniziare l'allenamento.",
              "Siamo pronti a cominciare.", "Siamo pronti a iniziare.", "Siamo pronti per l'allenamento.", "Siamo pronti ad iniziare l'allenamento.",
              "Siamo pronti ad iniziare.", "Siamo pronte a cominciare l'allenamento.", "Siamo pronte a iniziare l'allenamento.",
              "Siamo pronti per cominciare.", "Siamo pronti per iniziare.", "Siamo pronte per cominciare l'allenamento.",
              "Siamo pronte per iniziare l'allenamento.", "Siamo pronti all'allenamento."],
    expl="Gotowi do zrobienia czegoś → *pronto a* + bezokolicznik: <b>siamo pronti a</b> *cominciare*.", confusion_set=cs, theme="czas wolny",
    tr="Jesteśmy gotowi zacząć trening.")
add(type="FX", target=T, prompt="Pamiętaj: pronto a + infinito.\nLa squadra è pronta di partire domani mattina.",
    answer="La squadra è pronta a partire domani mattina.", variants=["La squadra è pronta per partire domani mattina."],
    expl="Gotowy do zrobienia czegoś → *pronto a* + bezokolicznik: <b>pronta a</b> *partire*, nie *di*.",
    hint="Sprawdź słowo między *pronta* a *partire*.", confusion_set=cs, theme="podróże",
    l1_contrast="Polskie „gotowy do” kusi, żeby wybrać *da* albo *di*.", tr="Drużyna jest gotowa wyjechać jutro rano.")

for n, it in enumerate(items, 1):
    it["id"] = f"L40-{n:03d}"

HINTS = {"L40-007": "Błąd siedzi w słowie tuż po *interessato*.", "L40-011": "Po luce zaczyna się czynność: *camminare*.",
 "L40-012": "Rodzaj słowa *freddo* wchodzi do luki.", "L40-026": "Dwa telefony łączy słowo tuż po *diverso*.",
 "L40-030": "Końcówka *-zione* wskazuje rodzaj.", "L40-031": "Słowo *viaggiare* nie jest rzeczownikiem.",
 "L40-039": "Błąd stoi przed słowem *fragole*.", "L40-043": "Wskazówka siedzi w słowach *tutti i colleghi*.",
 "L40-046": "Błąd siedzi w słowie tuż po *arrabbiato*.", "L40-051": "Pomyśl o słowie tuż po luce: *inglese*.",
 "L40-052": "Po luce idzie *disegnare*, nie rzecz.", "L40-057": "Tuż po luce stoi *salire*.",
 "L40-060": "Błąd tkwi w słowie między *pronta* a *partire*."}
for it in items:
    if it["id"] in HINTS: it["hint"] = HINTS[it["id"]]
ORDER = ["id", "type", "target", "prompt", "answer", "variants", "options", "ok", "expl", "hint", "mode", "confusion_set", "l1_contrast", "theme", "gloss", "unlock", "tr"]


def dump(path, its):
    with open(path, "w", encoding="utf-8") as f:
        for it in its:
            d = {k: it[k] for k in ORDER if k in it}
            for k in it:
                if k not in d:
                    d[k] = it[k]
            seen = []
            for v in d["variants"]:
                if v != d["answer"] and v not in seen:
                    seen.append(v)
            d["variants"] = seen
            f.write(json.dumps(d, ensure_ascii=False) + "\n")


dump(B + "lexical/L40.jsonl", items)
print(len(items))
