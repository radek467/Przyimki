import json
B = 'C:/Radek/Języki/Włoski/Przyimki/_build/banks/'


def base(id, t, target, cs, theme):
    return dict(id=id, type=t, target=target, prompt="", answer="", variants=[], options=None, ok=None, expl="", hint="",
                mode=("none" if t == "IC" else "comp" if t in ("PI", "MC", "SI") else "prod"), confusion_set=cs,
                l1_contrast="", theme=theme, gloss={}, unlock=("" if t == "IC" else "ic"))


L = []


def add(t, target, cs, theme, prompt, answer, expl, hint, tr, variants=None, options=None, unlock=None, l1="", gloss=None):
    d = base(f"L30-{len(L) + 1:03d}", t, target, cs, theme)
    d.update(prompt=prompt, answer=answer, variants=variants or [], options=options, expl=expl, hint=hint,
             l1_contrast=l1, tr=tr, gloss=gloss or {})
    if unlock is not None:
        d["unlock"] = unlock
    if t == "FX":
        d["unlock"] = "learned"
    L.append(d)


def ic(target, cs, theme, it, pl, exit_, expl_pl, cong, contrast, forms):
    d = base(f"L30-{len(L) + 1:03d}", "IC", target, cs, theme)
    d.update(prompt=it, answer=it, it=it, pl=pl, ex={"it": exit_, "pl": expl_pl}, congruent=cong, contrast=contrast,
             forms=forms)
    L.append(d)


# 1 aspettare
T = "v.aspettare"; C = ["Ø#attention"]
ic(T, C, "podróże", "aspettare qualcuno / qualcosa", "czekać na kogoś / coś", "Aspetto il tram da dieci minuti.",
   "Czekam na tramwaj od dziesięciu minut.", "n",
   "Po polsku *czekam na autobus*, po włosku bez przyimka: *aspetto l'autobus*.",
   ["aspettare", "aspetto", "aspetta", "aspettiamo", "aspettano"])
add("PI", T, C, "czas wolny", "Ho già i biglietti e ___ Paolo davanti al cinema, ma lui è in ritardo. (czekam na)", "aspetto",
    "Paolo się spóźnia, a ja stoję przed kinem → czekam: *aspetto Paolo*.", "Spójrz na wyrażenie *è in ritardo*.",
    "Mam już bilety i czekam na Paola przed kinem, ale on się spóźnia.", options=["aspetto", "guardo", "ringrazio"])
add("PC", T, C, "podróże", "czekać na (pociąg)", "aspettare il treno", "Bez przyimka: *aspettare il treno*.", "",
    "czekać na pociąg", variants=["aspettare un treno", "aspetto il treno", "aspetta il treno"])
add("GF", T, C, "podróże", "Dopo cena Marta aspetta ___ il taxi davanti al ristorante.", "Ø",
    "Po *aspettare* nie stoi przyimek: *aspetta il taxi*.", "Zwróć uwagę na słowo bezpośrednio po luce.",
    "Po kolacji Marta czeka na taksówkę przed restauracją.")
add("GF", T, C, "zdrowie", "Aspettiamo la risposta del medico ___ due giorni e ancora niente.", "da",
    "Czekanie trwa do dziś → *da*: *aspettiamo da due giorni*.", "Co mówi końcówka zdania: *e ancora niente*?",
    "Czekamy na odpowiedź lekarza od dwóch dni i nadal nic.")
add("PF", T, C, "rodzina", "Koleżanka pyta, co robisz przed kinem. Powiedz, że czekasz na siostrę.", "Aspetto mia sorella.",
    "Czekać na kogoś → *aspettare* bez przyimka: *aspetto mia sorella*.", "", "Czekam na siostrę.",
    variants=["Sto aspettando mia sorella.", "Aspetto la mia sorella.", "Aspetto mia sorella qui.",
              "Sto aspettando la mia sorella."])
add("FX", T, C, "podróże", "Pamiętaj: aspettare qualcuno.\nAspetto per Paolo davanti alla stazione.",
    "Aspetto Paolo davanti alla stazione.", "Po polsku „na”, po włosku bez przyimka: *aspetto Paolo*.",
    "Porównaj miejsce po czasowniku z pierwszą linią.", "Czekam na Paola przed dworcem.",
    variants=["Sto aspettando Paolo davanti alla stazione."])

# 2 guardare
T = "v.guardare"; C = ["Ø#attention"]
ic(T, C, "kultura", "guardare qualcuno / qualcosa", "patrzeć na kogoś / coś, oglądać", "Guardo la partita con mio fratello.",
   "Oglądam mecz z bratem.", "n", "Po polsku *patrzę na ekran*, po włosku bez przyimka: *guardo lo schermo*.",
   ["guardare", "guardo", "guarda", "guardiamo", "guardano"])
add("PI", T, C, "praca", "Prima di firmare, Giulia ___ il contratto con attenzione. (ogląda)", "guarda",
    "Czyta i sprawdza umowę przed podpisem → *guarda il contratto*.", "Zastanów się nad początkiem zdania: *prima di firmare*.",
    "Przed podpisaniem Giulia uważnie ogląda umowę.", options=["guarda", "chiede", "paga"])
add("PC", T, C, "kultura", "oglądać (film)", "guardare un film", "Bez przyimka: *guardare un film*.", "",
    "oglądać film",
    variants=["guardare il film", "guardo un film", "guardo il film", "guarda un film", "guarda il film", "guardare i film"])
add("GF", T, C, "dom", "Le bambine guardano ___ il mare dalla finestra della camera.", "Ø",
    "Po *guardare* nie stoi przyimek: *guardano il mare*.", "Sprawdź, co stoi tuż po czasowniku.",
    "Dziewczynki patrzą na morze z okna pokoju.")
add("GF", T, C, "rodzina", "Paolo parla piano e guarda Marta ___ occhi quando le dice la verità.", "negli",
    "Wyrażenie stałe: *guardare qualcuno negli occhi*, bo *in* + *gli* = *negli*.",
    "Zwróć uwagę na rodzajnik i rzeczownik *occhi*.", "Paolo mówi cicho i patrzy Marcie w oczy, gdy mówi jej prawdę.")
add("PF", T, C, "czas wolny", "Koleżanka pyta, co robisz wieczorem. Powiedz, że oglądasz mecz.", "Guardo la partita.",
    "Oglądać → *guardare* bez przyimka: *guardo la partita*.", "", "Oglądam mecz.",
    variants=["Guardo una partita.", "Guardo la partita in tv.", "La sera guardo la partita.", "Guardo il calcio.",
              "Guardo la partita di calcio.", "Guardo una partita in tv.", "Stasera guardo la partita."])
add("FX", T, C, "rodzina", "Pamiętaj: guardare qualcuno.\nLuca guarda a Marta con un sorriso.",
    "Luca guarda Marta con un sorriso.", "Patrzeć na kogoś → *guardare* bez przyimka: *guarda Marta*.",
    "Przyjrzyj się słowu po *guarda* w obu liniach.", "Luca patrzy na Martę z uśmiechem.",
    variants=["Luca guarda Marta sorridendo."])

# 3 pagare
T = "v.pagare"; C = ["Ø#exchange"]
ic(T, C, "zakupy", "pagare qualcosa", "płacić za coś", "Paghiamo il conto alla cassa.", "Płacimy rachunek przy kasie.", "n",
   "Po polsku *płacę za kawę*, po włosku bez przyimka: *pago il caffè*. Przyimek *per* stoi dopiero przy kwocie: *dieci euro per il biglietto*.",
   ["pagare", "pago", "paga", "paghiamo", "pagano"])
add("PI", T, C, "jedzenie", "Dopo cena Marco ___ il conto con la carta di credito. (płaci)", "paga",
    "Kartą płaci się rachunek → *paga il conto*.", "Spójrz na wyrażenie *con la carta di credito*.",
    "Po kolacji Marco płaci rachunek kartą kredytową.", options=["paga", "chiede", "guarda"])
add("PC", T, C, "zakupy", "płacić za (rachunek)", "pagare il conto", "Bez przyimka: *pagare il conto*.", "",
    "płacić za rachunek", variants=["pagare un conto", "pago il conto", "paga il conto"])
add("GF", T, C, "jedzenie", "Oggi pago ___ la cena: l'altra volta ha pagato Luca.", "Ø",
    "Po *pagare* nie stoi przyimek: *pago la cena*.", "Zwróć uwagę na zdanie po dwukropku.",
    "Dziś ja płacę za kolację, ostatnio płacił Luca.")
add("GF", T, C, "zakupy", "Elena ha pagato quaranta euro ___ questa borsa al mercato.", "per",
    "Kwota przed rzeczą → *per*: *quaranta euro per questa borsa*.", "Co mówi rzeczownik *euro* przed luką?",
    "Elena zapłaciła czterdzieści euro za tę torbę na targu.")
add("PF", T, C, "jedzenie", "Koleżanka pyta, kto płaci za obiad. Powiedz, że ty.", "Pago io il pranzo.",
    "Płacić za coś → *pagare* bez przyimka: *pago il pranzo*.", "", "Za obiad płacę ja.",
    variants=["Il pranzo lo pago io.", "Pago io.", "Io pago il pranzo.", "Pago il pranzo io.", "Pago io il conto.",
              "Pago io la cena."])
add("FX", T, C, "podróże", "Pamiętaj: pagare qualcosa.\nMarta ha pagato per il taxi con la carta.",
    "Marta ha pagato il taxi con la carta.", "Płacić za coś → *pagare* bez przyimka, jeśli nie ma kwoty: *ha pagato il taxi*.",
    "Porównaj, co stoi po *pagato*, z pierwszą linią.", "Marta zapłaciła za taksówkę kartą.",
    variants=["Marta ha pagato un taxi con la carta."])

# 4 chiedere
T = "v.chiedere.qc"; C = ["Ø#exchange"]
ic(T, C, "szkoła", "chiedere qualcosa", "prosić o coś", "Chiedo un consiglio a Marta.", "Proszę Martę o radę.", "y",
   "Po polsku *proszę o kawę*, po włosku bez przyimka: *chiedo un caffè*. Osoba dostaje *a*: *chiedo qualcosa a Marta*.",
   ["chiedere", "chiedo", "chiede", "chiediamo", "chiedono"])
add("PI", T, C, "szkoła", "Non capisco la domanda e ___ una spiegazione all'insegnante. (proszę o)", "chiedo",
    "Nie rozumiem, więc proszę nauczyciela o wyjaśnienie → *chiedo*.", "Zwróć uwagę na zdanie *non capisco la domanda*.",
    "Nie rozumiem pytania i proszę nauczyciela o wyjaśnienie.", options=["chiedo", "aspetto", "pago"])
add("PC", T, C, "podróże", "prosić o (pomoc)", "chiedere aiuto", "Bez przyimka: *chiedere aiuto*.", "", "prosić o pomoc",
    variants=["chiedere un aiuto", "chiedere l'aiuto", "chiedo aiuto", "chiede aiuto"])
add("GF", T, C, "biuro", "Posso chiedere ___ un'informazione a questo signore?", "Ø",
    "Po *chiedere* rzecz stoi bez przyimka: *chiedere un'informazione*.", "Sprawdź, co stoi zaraz po czasowniku.",
    "Czy mogę poprosić tego pana o informację?")
add("GF", T, C, "miasto", "Luca ha chiesto la strada ___ una signora davanti alla stazione.", "a",
    "Osoba, od której coś chcesz → *a*: *chiedere la strada a una signora*.", "Zwróć uwagę na słowo *signora* po luce.",
    "Luca zapytał panią przed dworcem o drogę.", variants=["ad"])
add("PF", T, C, "podróże", "W hotelu recepcjonistka pyta, w czym może pomóc. Powiedz, że prosisz o klucz.",
    "Chiedo la chiave.", "Prosić o coś → *chiedere* bez przyimka: *chiedo la chiave*.", "", "Proszę o klucz.",
    variants=["Chiedo una chiave.", "Vorrei chiedere la chiave.", "Chiedo la chiave della camera.",
              "Chiedo la chiave, per favore.", "Chiedo le chiavi."])

# 5 ringraziare
T = "v.ringraziare"; C = ["Ø#exchange"]
ic(T, C, "rodzina", "ringraziare qualcuno per / di qualcosa", "dziękować komuś za coś", "Ringrazio Luca per il regalo.",
   "Dziękuję Luce za prezent.", "n",
   "Po polsku *dziękuję Luce* (celownik), po włosku bez przyimka przed osobą: *ringrazio Luca*. Za coś: *per* (albo *di*).",
   ["ringraziare", "ringrazio", "ringrazia", "ringraziamo", "ringraziano"])
add("PI", T, C, "rodzina",
    "Alla fine della festa Giulia ___ tutti gli amici e dice: «Grazie, siete stati gentili». (dziękuje)", "ringrazia",
    "Po przyjęciu mówi „dziękuję” gościom → *ringrazia gli amici*.", "Zwróć uwagę na słowo *grazie* w cytacie.",
    "Pod koniec przyjęcia Giulia dziękuje wszystkim przyjaciołom i mówi: „Dziękuję, byliście mili”.",
    options=["ringrazia", "aspetta", "paga"])
add("PC", T, C, "szkoła", "dziękować (nauczycielka)", "ringraziare l'insegnante",
    "Osoba bez przyimka: *ringraziare l'insegnante*.", "", "dziękować nauczycielce",
    variants=["ringraziare la professoressa", "ringraziare la maestra", "ringrazio l'insegnante",
              "ringrazia l'insegnante", "ringraziare un'insegnante"])
add("GF", T, C, "dom", "Domani ringrazio ___ la signora che mi ha prestato l'ombrello.", "Ø",
    "Po *ringraziare* osoba stoi bez przyimka: *ringrazio la signora*.",
    "Zastanów się, co stoi między czasownikiem a rzeczownikiem *signora*.",
    "Jutro podziękuję pani, która pożyczyła mi parasol.")
add("GF", T, C, "praca", "Ringrazio Marta ___ l'aiuto con la presentazione.", "per",
    "Za co dziękuję → *per*: *ringrazio Marta per l'aiuto*.", "Co mówi rzeczownik *aiuto* po luce?",
    "Dziękuję Marcie za pomoc przy prezentacji.")
add("GF", T, C, "biuro", "Ringrazio Elena ___ aver risposto così presto alla mia email.", "di",
    "Przed bezokolicznikiem dziękujesz też przez *di*: *ringrazio Elena di aver risposto*.",
    "Zwróć uwagę na formę *aver risposto*.", "Dziękuję Elenie, że tak szybko odpowiedziała na mojego maila.",
    variants=["per"])
add("PF", T, C, "praca", "Marco pomógł ci przy przeprowadzce. Podziękuj mu za pomoc.", "Ringrazio Marco per l'aiuto.",
    "Dziękować komuś za coś → *ringraziare* bez przyimka przed osobą: *ringrazio Marco per l'aiuto*.", "",
    "Dziękuję Marcowi za pomoc.",
    variants=["Ringrazio Marco dell'aiuto.", "Ho ringraziato Marco per l'aiuto.", "Ringrazio Marco per avermi aiutato.",
              "Ringrazio Marco di avermi aiutato.", "Ringrazio Marco per il suo aiuto.", "Ti ringrazio per l'aiuto, Marco.",
              "Ringrazio Marco per l'aiuto con il trasloco."])
add("FX", T, C, "dom", "Pamiętaj: ringraziare qualcuno.\nRingrazio a Paolo per il regalo.",
    "Ringrazio Paolo per il regalo.", "Po polsku „dziękuję komuś”, po włosku osoba bez przyimka: *ringrazio Paolo*.",
    "Przyjrzyj się słowu przed *Paolo* w obu liniach.", "Dziękuję Paolowi za prezent.",
    variants=["Ringrazio Paolo del regalo."])

# 6 sposare
T = "v.sposare"; C = ["Ø#target"]
ic(T, C, "rodzina", "sposare qualcuno", "ożenić się z kimś, wyjść za kogoś", "Luca sposa Elena a giugno.",
   "Luca żeni się z Eleną w czerwcu.", "n", "Po polsku *żenię się z Eleną*, po włosku bez przyimka: *sposo Elena*.",
   ["sposare", "sposo", "sposa", "sposano"])
add("PI", T, C, "rodzina", "Il prossimo anno Marta ___ Paolo in una chiesa vicino al lago. (wychodzi za)", "sposa",
    "Ślub w kościele → *sposa Paolo*.", "Spójrz na słowa *in una chiesa*.",
    "W przyszłym roku Marta wychodzi za Paola w kościele nad jeziorem.", options=["sposa", "aspetta", "raggiunge"])
add("PC", T, C, "rodzina", "ożenić się z (Elena)", "sposare Elena", "Bez przyimka: *sposare Elena*.", "",
    "ożenić się z Eleną", variants=["sposo Elena", "sposa Elena"])
add("GF", T, C, "rodzina", "Luca sposa ___ Elena a settembre, nella chiesa del paese.", "Ø",
    "Po *sposare* nie stoi przyimek: *sposa Elena*.", "Zwróć uwagę na wyraz po luce.",
    "Luca żeni się z Eleną we wrześniu w kościele w wiosce.")
add("GF", T, C, "rodzina", "Giulia ha sposato Paolo ___ Napoli, davanti a molti amici.", "a",
    "Miasto → *a*: *a Napoli*.", "Zwróć uwagę na nazwę po luce.",
    "Giulia wyszła za Paola w Neapolu, przy wielu przyjaciołach.")
add("PF", T, C, "rodzina", "Koleżanka pyta o Luisę. Powiedz, że Luisa wychodzi za Marca w maju.",
    "Luisa sposa Marco a maggio.", "Wyjść za kogoś → *sposare* bez przyimka: *sposa Marco*.", "",
    "Luisa wychodzi za Marca w maju.",
    variants=["A maggio Luisa sposa Marco.", "Luisa sposa Marco in maggio.", "Luisa si sposa con Marco a maggio.",
              "Luisa sposerà Marco a maggio.", "A maggio Luisa si sposa con Marco."])
add("FX", T, C, "rodzina", "Pamiętaj: sposare qualcuno.\nMarta sposa con Paolo a giugno.", "Marta sposa Paolo a giugno.",
    "Po polsku „z”, po włosku *sposare* bez przyimka: *sposa Paolo*.", "Porównaj słowo po *sposa* w obu liniach.",
    "Marta wychodzi za Paola w czerwcu.",
    variants=["Marta si sposa con Paolo a giugno.", "Marta sposerà Paolo a giugno.", "Marta sposa Paolo in giugno."])

# 7 frequentare
T = "v.frequentare"; C = ["Ø#target"]
ic(T, C, "szkoła", "frequentare la scuola", "uczęszczać do szkoły, na kurs",
   "Il figlio di Anna frequenta la scuola elementare.", "Syn Anny chodzi do szkoły podstawowej.", "n",
   "Po polsku *chodzę do szkoły*, po włosku bez przyimka: *frequento la scuola*. Tak samo kurs i uczelnia: *frequento un corso*.",
   ["frequentare", "frequento", "frequenta", "frequentano"])
add("PI", T, C, "szkoła", "Giulia ___ un corso di inglese due sere alla settimana. (uczęszcza na)", "frequenta",
    "Regularny kurs dwa razy w tygodniu → *frequenta un corso*.", "Spójrz na wyrażenie *due sere alla settimana*.",
    "Giulia chodzi na kurs angielskiego dwa wieczory w tygodniu.", options=["frequenta", "aspetta", "paga"])
add("PC", T, C, "szkoła", "uczęszczać do (liceum)", "frequentare il liceo", "Bez przyimka: *frequentare il liceo*.", "",
    "uczęszczać do liceum",
    variants=["frequentare un liceo", "frequento il liceo", "frequenta il liceo", "frequentare i licei"])
add("GF", T, C, "szkoła", "Dopo le medie Paolo frequenta ___ il liceo scientifico a Torino.", "Ø",
    "Po *frequentare* nie stoi przyimek: *frequenta il liceo*.", "Sprawdź, co stoi zaraz po czasowniku.",
    "Po gimnazjum Paolo chodzi do liceum matematyczno-przyrodniczego w Turynie.")
add("GF", T, C, "kultura", "Marta frequenta un corso ___ pittura il giovedì sera.", "di",
    "Kurs czegoś → *di*: *un corso di pittura*.", "Zwróć uwagę na słowo *pittura* po luce.",
    "Marta chodzi na kurs malarstwa w czwartkowe wieczory.")
add("PF", T, C, "szkoła", "Koleżanka pyta, co robi Luca wieczorem. Powiedz, że chodzi na kurs niemieckiego.",
    "Luca frequenta un corso di tedesco.", "Chodzić na kurs → *frequentare* bez przyimka: *frequenta un corso*.", "",
    "Luca chodzi na kurs niemieckiego.",
    variants=["Luca frequenta il corso di tedesco.", "Frequenta un corso di tedesco.",
              "La sera Luca frequenta un corso di tedesco.", "Luca frequenta un corso di lingua tedesca."])
add("FX", T, C, "szkoła", "Pamiętaj: frequentare la scuola.\nElena frequenta alla scuola serale.",
    "Elena frequenta la scuola serale.", "Po polsku „do”, po włosku bez przyimka: *frequenta la scuola*.",
    "Przyjrzyj się słowom przed *scuola* w obu liniach.", "Elena chodzi do szkoły wieczorowej.",
    variants=["Elena frequenta una scuola serale."])

# 8 raggiungere
T = "v.raggiungere"; C = ["Ø#target"]
ic(T, C, "podróże", "raggiungere un luogo", "dotrzeć do (miejsca)", "Raggiungiamo il rifugio in due ore.",
   "Docieramy do schroniska w dwie godziny.", "n",
   "Po polsku *docieram do schroniska*, po włosku bez przyimka: *raggiungo il rifugio*. Czasownik *arrivare* działa inaczej: *arrivo al rifugio*.",
   ["raggiungere", "raggiungo", "raggiunge", "raggiungiamo", "raggiungono"])
add("PI", T, C, "przyroda", "Con la funivia ___ la cima in venti minuti. (docieramy do)", "raggiungiamo",
    "Kolejka wiezie nas na szczyt w dwadzieścia minut → *raggiungiamo la cima*.", "Spójrz na wyrażenie *con la funivia*.",
    "Kolejką linową docieramy na szczyt w dwadzieścia minut.",
    options=["raggiungiamo", "aspettiamo", "paghiamo", "guardiamo"], gloss={"funivia": "kolejka linowa"})
add("PC", T, C, "miasto", "dotrzeć do (dworzec)", "raggiungere la stazione", "Bez przyimka: *raggiungere la stazione*.", "",
    "dotrzeć do dworca", variants=["raggiungo la stazione", "raggiunge la stazione", "raggiungere una stazione"])
add("GF", T, C, "przyroda", "Se partiamo alle sei, raggiungiamo ___ il lago prima di mezzogiorno.", "Ø",
    "Po *raggiungere* nie stoi przyimek: *raggiungiamo il lago*.", "Zwróć uwagę na rzeczownik po luce.",
    "Jeśli wyruszymy o szóstej, dotrzemy do jeziora przed południem.")
add("GF", T, C, "podróże", "Il treno arriva ___ Bologna alle nove e dieci.", "a",
    "*Arrivare* potrzebuje przyimka: *arriva a Bologna*, a *raggiungere* nie.", "Zwróć uwagę na czasownik *arriva*.",
    "Pociąg przyjeżdża do Bolonii o dziewiątej dziesięć.")
add("PF", T, C, "podróże", "Kolega pyta, o której dotrzecie do hotelu. Powiedz, że o dziewiątej.",
    "Raggiungiamo l'hotel alle nove.", "Dotrzeć do miejsca → *raggiungere* bez przyimka: *raggiungiamo l'hotel*.", "",
    "Docieramy do hotelu o dziewiątej.",
    variants=["Raggiungiamo l'albergo alle nove.", "Alle nove raggiungiamo l'hotel.", "Arriviamo all'hotel alle nove.",
              "Arriviamo all'albergo alle nove.", "Arriviamo in albergo alle nove.", "Arriviamo in hotel alle nove."])
add("FX", T, C, "przyroda", "Pamiętaj: raggiungere un luogo.\nRaggiungiamo al lago verso le due.",
    "Raggiungiamo il lago verso le due.", "Po polsku „do”, po włosku bez przyimka: *raggiungiamo il rifugio*.",
    "Porównaj słowo po *raggiungiamo* w obu liniach.", "Docieramy do jeziora około drugiej.",
    variants=["Arriviamo al lago verso le due."])

with open(B + "lexical/L30.jsonl", "w", encoding="utf8") as f:
    for d in L:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")

# ---- drip
D = []


def dd(t, theme, prompt, answer, expl, hint, tr, variants=None, options=None, unlock=None, **ex):
    d = base(f"D-loc.fino.a-{len(D) + 1:03d}", t, "loc.fino.a", ["TS-TIME"], theme)
    d.update(prompt=prompt, answer=answer, variants=variants or [], options=options, expl=expl, hint=hint)
    if t != "IC":
        d["tr"] = tr
    if unlock is not None:
        d["unlock"] = unlock
    d.update(ex)
    D.append(d)


dd("IC", "praca", "fino a", "fino a", "", "", "", it="fino a", pl="aż do, do",
   ex={"it": "Resto in ufficio fino alle sei.", "pl": "Zostaję w biurze do szóstej."}, congruent="y", contrast="",
   forms=["fino a", "fino alle", "fino al", "fino ad"])
dd("PI", "kultura", "Il museo è aperto ogni giorno ___ domenica, poi chiude per un mese. (aż do)", "fino a",
   "Koniec okresu → *fino a*: *fino a domenica*.", "Spójrz na wyrażenie *poi chiude*.",
   "Muzeum jest otwarte codziennie do niedzieli, potem zamyka się na miesiąc.", options=["fino a", "dopo", "prima di"])
dd("PI", "miasto", "Il tram arriva ___ Piazza Garibaldi: poi devi andare a piedi. (aż do)", "fino a",
   "Dalej tramwaj nie jedzie → *fino a Piazza Garibaldi*.", "Porównaj *il tram arriva* z *poi devi andare a piedi*.",
   "Tramwaj jedzie do placu Garibaldiego, dalej trzeba iść pieszo.", options=["fino a", "dopo", "durante"])
dd("PC", "czas wolny", "aż do (wtorek)", "fino a martedì", "Granica w czasie → *fino a*: *fino a martedì*.", "",
   "do wtorku", variants=["fino al martedì"])
dd("PC", "praca", "do (ósma)", "fino alle otto", "Z godziną → *fino alle*: *fino alle otto*.", "", "do ósmej",
   variants=["fino a otto"])
dd("GF", "podróże", "Resto qui ___ agosto, poi parto per la Spagna.", "fino ad",
   "Przed samogłoską → *fino ad*: *fino ad agosto*.", "Zwróć uwagę na pierwszą literę wyrazu po luce.",
   "Zostaję tu do sierpnia, potem jadę do Hiszpanii.", variants=["fino a", "fin ad"])
dd("GF", "zakupy", "I negozi del centro restano aperti ___ otto di sera.", "fino alle",
   "Godzina → *fino alle*: *fino alle otto di sera*.", "Co mówi rzeczownik *sera* na końcu zdania?",
   "Sklepy w centrum są otwarte do ósmej wieczorem.")
dd("GF", "jedzenie", "Stasera esco ___ cena, non prima: ho un lavoro da finire.", "dopo",
   "Po czymś, a nie do tego momentu → *dopo*: *dopo cena*.", "Zwróć uwagę na słowa *non prima*.",
   "Dziś wieczorem wychodzę po kolacji, nie wcześniej: mam pracę do skończenia.")
dd("GF", "biuro", "Anna ha lavorato ___ ieri sera senza una pausa.", "fino a",
   "Czynność trwała aż do momentu → *fino a*: *fino a ieri sera*.", "Zwróć uwagę na wyrażenie *senza una pausa*.",
   "Anna pracowała bez przerwy do wczoraj wieczorem.")
dd("PF", "praca", "Kolega pyta, jak długo jeszcze będziesz w biurze. Powiedz, że do siódmej.", "Resto qui fino alle sette.",
   "Granica w czasie → *fino a*: *fino alle sette*.", "", "Zostaję tu do siódmej.",
   variants=["Resto in ufficio fino alle sette.", "Sono qui fino alle sette.", "Fino alle sette resto qui.",
             "Resto fino alle sette.", "Resto qui fino alle 19.", "Resto qui fino alle diciannove."])
with open(B + "drip/loc.fino.a.jsonl", "w", encoding="utf8") as f:
    for d in D:
        f.write(json.dumps(d, ensure_ascii=False) + "\n")
