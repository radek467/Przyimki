# -*- coding: utf-8 -*-
import json, os
ROOT = r"C:\Radek\Języki\Włoski\Przyimki\_build\banks"

def item(id, typ, target, prompt, answer, tr, expl, hint, theme, cs, variants=None, options=None, gloss=None, unlock="ic", l1=""):
    mode = "comp" if typ == "PI" else "prod"
    return {"id": id, "type": typ, "target": target, "prompt": prompt, "answer": answer, "variants": variants or [],
            "options": options, "ok": None, "expl": expl, "hint": hint, "mode": mode, "confusion_set": cs,
            "l1_contrast": l1, "theme": theme, "gloss": gloss or {}, "unlock": unlock, "tr": tr}

def ic(id, target, it, pl, ex, cong, contrast, forms, theme, cs):
    return {"id": id, "type": "IC", "target": target, "prompt": it, "answer": it, "variants": [], "options": None, "ok": None,
            "expl": "", "hint": "", "mode": "none", "confusion_set": cs, "l1_contrast": "", "theme": theme, "gloss": {},
            "unlock": "", "it": it, "pl": pl, "ex": {"it": ex[0], "pl": ex[1]}, "congruent": cong, "contrast": contrast, "forms": forms}

A = ["a", "al", "alla", "all'", "ai", "agli", "alle", "allo", "ad"]

def conj(vs, extra=()):
    out = []
    for v in vs:
        for a in A:
            out.append(f"{v} {a}")
    return out + list(extra)

def vs(verbs, tail):
    return [f"{v} {tail}" for v in verbs]

items = []
n = [0]
def add(x):
    n[0] += 1
    x["id"] = f"L32-{n[0]:03d}"
    items.append(x)

P6 = ["", "", "", "", "", ""]

# ---------- pensare.a ----------
T = "v.pensare.a"; CS = ["THINK"]
add(ic("", T, "pensare a qualcuno / qualcosa", "myśleć o (kimś, czymś)",
       ("Anna pensa sempre a suo fratello in Australia.", "Anna ciągle myśli o swoim bracie w Australii."), "n",
       "Po polsku „myślę o kimś” (miejscownik), po włosku *penso a qualcuno*. Nie ma tu ani *di*, ani *su*.",
       conj(["pensare", "penso", "pensi", "pensa", "pensiamo", "pensate", "pensano"]), "czas wolny", CS))
add(item("", "PI", T, "Marta non riesce a dormire e ___ Luca tutta la notte.", "pensa a",
         "Marta nie może zasnąć i całą noc myśli o Luce.",
         "Bezsenność i ktoś w głowie → *pensare a*: *pensa a Luca*.",
         "Zwróć uwagę na *tutta la notte*.", "rodzina", CS,
         options=["pensa a", "crede a", "gioca a", "rinuncia a"]))
add(item("", "PC", T, "myśleć o (wakacjach)", "pensare alle vacanze",
         "myśleć o wakacjach", "Myśleć o czymś → *pensare a*: *pensare alle vacanze*.", "", "podróże", CS,
         variants=vs(["penso", "pensi", "pensa", "pensiamo", "pensate", "pensano"], "alle vacanze")))
add(item("", "GF", T, "Il nonno è triste: ___ spesso un amico che non c'è più.", "pensa a",
         "Dziadek jest smutny: często myśli o przyjacielu, którego już nie ma.",
         "Myśli o kimś, kogo nie ma → *pensare a*: *pensa a un amico*.",
         "Zastanów się nad słowami *non c'è più*.", "rodzina", CS, variants=["ripensa a"]))
add(item("", "GF", T, "Dopo l'esame ___ due mesi di vacanza che ci aspettano.", "pensiamo ai",
         "Po egzaminie myślimy o dwóch miesiącach wakacji, które na nas czekają.",
         "Przyimek *a* + *i* → *ai*: <b>pensiamo ai</b> *due mesi*.", "Sprawdź, co stoi tuż po luce.", "szkoła", CS))
add(item("", "GF", T, "Luca e Marta ___ una casa più grande, ma costa troppo.", "pensano a",
         "Luca i Marta myślą o większym mieszkaniu, ale to za drogo.",
         "Rozważają coś w myślach → *pensare a*: *pensano a una casa*.", "Jak brzmi druga część zdania po przecinku?", "dom", CS))
add(item("", "PF", T, "Kolega pyta, o czym tak intensywnie myślisz. Odpowiedz, że o jutrzejszej podróży.", "Penso al viaggio di domani.",
         "Myślę o jutrzejszej podróży.", "Myśleć o czymś → *pensare a*: *penso al viaggio*.", "", "podróże", CS,
         variants=["Sto pensando al viaggio di domani.", "Penso al viaggio che faccio domani.", "Penso al mio viaggio di domani.", "Penso al viaggio di domani, niente di speciale.", "Penso al viaggio."]))
add(item("", "FX", T, "Pamiętaj: pensare a qualcuno / qualcosa.\nMarta pensa di Luca ogni giorno.", "Marta pensa a Luca ogni giorno.",
         "Marta myśli o Luce każdego dnia.", "Po polsku „myśleć o”, po włosku *pensare a*: *pensa a Luca*.",
         "Przeczytaj ostatnią część zdania razem z pierwszą linią.", "rodzina", CS, unlock="learned"))

# ---------- partecipare ----------
T = "v.partecipare"; CS = ["a#event"]
add(ic("", T, "partecipare a qualcosa", "uczestniczyć w (czymś)",
       ("Domani Chiara partecipa a una gara di nuoto.", "Jutro Chiara bierze udział w zawodach pływackich."), "n",
       "Po polsku „uczestniczyć w”, więc kusi *in*. Po włosku *partecipare a*: <b>a</b> + rzecz.",
       conj(["partecipare", "partecipo", "partecipi", "partecipa", "partecipiamo", "partecipate", "partecipano"]), "kultura", CS))
add(item("", "PI", T, "Domani Luca ___ una gara di sci: ha già il numero sulla pettorina.", "partecipa a",
         "Jutro Luca bierze udział w zawodach narciarskich: ma już numer na koszulce.",
         "Ma numer startowy, więc sam startuje → *partecipare a*.", "Sprawdź, co Luca ma już przygotowane.", "czas wolny", CS,
         options=["partecipa a", "assiste a", "pensa a", "rinuncia a"], gloss={"pettorina": "numer startowy"}))
add(item("", "PC", T, "uczestniczyć w (konferencja)", "partecipare a una conferenza",
         "uczestniczyć w konferencji", "Brać udział w czymś → *partecipare a*: *partecipare a una conferenza*.", "", "praca", CS,
         variants=["partecipare alla conferenza"] + vs(["partecipo", "partecipi", "partecipa", "partecipiamo", "partecipate", "partecipano"], "a una conferenza") + vs(["partecipo", "partecipi", "partecipa", "partecipiamo", "partecipate", "partecipano"], "alla conferenza")))
add(item("", "GF", T, "Ogni martedì Elena ___ un corso di disegno con i vicini.", "partecipa a",
         "Co wtorek Elena uczestniczy w kursie rysunku razem z sąsiadami.",
         "Bierze udział w kursie → *partecipare a*: *partecipa a un corso*.", "Zwróć uwagę na *ogni martedì*.", "kultura", CS,
         variants=["prende parte a", "frequenta", "segue"]))
add(item("", "GF", T, "A fine giugno Paolo e Giulia ___ concorso per giovani cuochi.", "partecipano al",
         "Pod koniec czerwca Paolo i Giulia biorą udział w konkursie dla młodych kucharzy.",
         "*A* + *il* → *al*: <b>partecipano al</b> *concorso*.", "Sprawdź rodzaj rzeczownika *concorso*.", "jedzenie", CS,
         variants=["prendono parte al"]))
add(item("", "PF", T, "Koleżanka pyta, czy będziesz na piątkowym zebraniu w sprawie nowego projektu. Odpowiedz, że tak, weźmiesz w nim udział.",
         "Sì, partecipo alla riunione di venerdì.", "Tak, biorę udział w piątkowym zebraniu.",
         "Brać udział w zebraniu → *partecipare a*: *partecipo alla riunione*.", "", "biuro", CS,
         variants=["Sì, partecipo alla riunione.", "Sì, partecipo alla riunione di venerdì sul nuovo progetto.", "Sì, parteciperò alla riunione di venerdì.", "Sì, parteciperò alla riunione.", "Partecipo alla riunione di venerdì.", "Sì, prendo parte alla riunione di venerdì.", "Sì, partecipo alla riunione sul nuovo progetto."]))
add(item("", "FX", T, "Pamiętaj: partecipare a qualcosa.\nDomani Marco partecipa in un concorso di fotografia.",
         "Domani Marco partecipa a un concorso di fotografia.", "Jutro Marco bierze udział w konkursie fotograficznym.",
         "Po polsku „w”, po włosku *partecipare a*, nie *in*.", "Porównaj słowo po *partecipa* z pierwszą linią.", "kultura", CS, unlock="learned"))

# ---------- assistere ----------
T = "v.assistere"; CS = ["a#event"]
add(ic("", T, "assistere a qualcosa", "być obecnym na (czymś), oglądać na żywo",
       ("Ieri sera Paolo ha assistito a un concerto in piazza.", "Wczoraj wieczorem Paolo był na koncercie na placu."), "n",
       "Po polsku „być na koncercie” albo „oglądać”, po włosku *assistere a un concerto*. Samo *assistere qualcuno* znaczy „opiekować się kimś”.",
       conj(["assistere", "assisto", "assisti", "assiste", "assistiamo", "assistete", "assistono"]), "kultura", CS))
add(item("", "PI", T, "Marta non gioca in squadra: domenica ___ una partita solo come spettatrice.", "assiste a",
         "Marta nie gra w drużynie: w niedzielę jest na meczu tylko jako widzka.",
         "Tylko ogląda, nie gra → *assistere a*: *assiste a una partita*.", "Co mówi słowo *spettatrice* o roli Marty?", "czas wolny", CS,
         options=["assiste a", "partecipa a", "gioca a", "pensa a"]))
add(item("", "PC", T, "być obecnym na (spektakl)", "assistere a uno spettacolo",
         "być na spektaklu", "Być obecnym na czymś → *assistere a*: *assistere a uno spettacolo*.", "", "kultura", CS,
         variants=["assistere allo spettacolo"] + vs(["assisto", "assisti", "assiste", "assistiamo", "assistete", "assistono"], "a uno spettacolo") + vs(["assisto", "assisti", "assiste", "assistiamo", "assistete", "assistono"], "allo spettacolo")))
add(item("", "GF", T, "Per il suo lavoro Giulia ___ processi in tribunale e poi scrive gli articoli.", "assiste ai",
         "W pracy Giulia bywa na rozprawach w sądzie, a potem pisze artykuły.",
         "Obecność na rozprawach → *assistere a*; *a* + *i* → <b>assiste ai</b>.", "Co Giulia robi z tym, co zobaczy?", "wiadomości", CS,
         gloss={"processi": "rozprawy"}))
add(item("", "GF", T, "Dopo l'operazione un'infermiera ___ il signor Rossi giorno e notte.", "assiste",
         "Po operacji pielęgniarka opiekuje się panem Rossim dniem i nocą.",
         "Opieka nad osobą → *assistere* bez przyimka: *assiste il signor Rossi*.", "Przyjrzyj się temu, co stoi zaraz po luce.", "zdrowie", CS,
         variants=["assiste"]))
add(item("", "PF", T, "Koleżanka pyta, co się działo w sobotę na rynku. Powiedz, że Marta i Luca oglądali tam koncert.",
         "Marta e Luca hanno assistito a un concerto.", "Marta i Luca byli na koncercie.",
         "Być na koncercie → *assistere a*: *hanno assistito a un concerto*.", "", "kultura", CS,
         variants=["Marta e Luca hanno assistito a un concerto in piazza.", "Marta e Luca hanno assistito al concerto.", "Marta e Luca assistono a un concerto.", "Marta e Luca hanno assistito a un concerto al mercato.", "Marta e Luca hanno assistito a un concerto in piazza sabato."]))
add(item("", "FX", T, "Pamiętaj: assistere a qualcosa.\nDomani sera assistiamo un concerto di jazz.",
         "Domani sera assistiamo a un concerto di jazz.", "Jutro wieczorem idziemy na koncert jazzowy.",
         "Po polsku „oglądać koncert”, po włosku *assistere a un concerto*.", "Sprawdź, czego brakuje między *assistiamo* a *un concerto*.", "kultura", CS, unlock="learned"))

# ---------- rinunciare ----------
T = "v.rinunciare"; CS = ["a#use"]
add(ic("", T, "rinunciare a qualcosa", "zrezygnować z (czegoś)",
       ("Per la dieta Anna rinuncia ai dolci.", "Z powodu diety Anna rezygnuje ze słodyczy."), "n",
       "Po polsku „zrezygnować z” (dopełniacz), więc kusi *con* albo *da*. Po włosku *rinunciare a*.",
       conj(["rinunciare", "rinuncio", "rinunci", "rinuncia", "rinunciamo", "rinunciate", "rinunciano"]), "zakupy", CS))
add(item("", "PI", T, "Per risparmiare, Luca ___ un viaggio in Spagna e resta a casa.", "rinuncia a",
         "Żeby oszczędzać, Luca rezygnuje z podróży do Hiszpanii i zostaje w domu.",
         "Zostaje w domu, więc odpuszcza → *rinunciare a*: *rinuncia a un viaggio*.", "Co Luca robi zamiast jechać?", "podróże", CS,
         options=["rinuncia a", "pensa a", "partecipa a", "si abitua a"]))
add(item("", "PC", T, "zrezygnować z (kolacji)", "rinunciare alla cena",
         "zrezygnować z kolacji", "Zrezygnować z czegoś → *rinunciare a*: *rinunciare alla cena*.", "", "jedzenie", CS,
         variants=vs(["rinuncio", "rinunci", "rinuncia", "rinunciamo", "rinunciate", "rinunciano"], "alla cena") + ["rinunciare a una cena"]))
add(item("", "GF", T, "Il treno costa troppo: Elena e Paolo ___ una vacanza al mare quest'anno.", "rinunciano a",
         "Pociąg jest za drogi: Elena i Paolo rezygnują w tym roku z wakacji nad morzem.",
         "Rezygnują z wakacji → *rinunciare a*: *rinunciano a una vacanza*.", "Zwróć uwagę na słowa *costa troppo*.", "podróże", CS))
add(item("", "GF", T, "Per la salute il signor Bianchi ___ caffè dopo cena.", "rinuncia al",
         "Ze względu na zdrowie pan Bianchi rezygnuje z kawy po kolacji.",
         "*A* + *il* → *al*: <b>rinuncia al</b> *caffè*.", "Spójrz na rodzaj rzeczownika po luce.", "zdrowie", CS))
add(item("", "GF", T, "Il traffico è terribile, così Marta ___ andare al concerto.", "rinuncia a",
         "Korki są okropne, więc Marta rezygnuje z pójścia na koncert.",
         "Przed bezokolicznikiem też stoi *a*: <b>rinuncia a</b> *andare*.", "Co następuje po luce: rzeczownik czy czasownik?", "miasto", CS,
         variants=["rinuncia ad"]))
add(item("", "PF", T, "Koleżanka zaprasza cię na pizzę, ale masz za dużo pracy. Powiedz, że rezygnujesz z kolacji.",
         "Rinuncio alla cena.", "Rezygnuję z kolacji.", "Zrezygnować z czegoś → *rinunciare a*: *rinuncio alla cena*.", "", "praca", CS,
         variants=["Rinuncio alla cena stasera.", "Stasera rinuncio alla cena.", "Rinuncio alla pizza.", "Rinuncio alla pizza stasera.", "Stasera rinuncio alla pizza.", "Rinuncio alla cena, ho troppo lavoro.", "Devo rinunciare alla cena."]))
add(item("", "FX", T, "Pamiętaj: rinunciare a qualcosa.\nMarco ha rinunciato da una vacanza in Grecia.",
         "Marco ha rinunciato a una vacanza in Grecia.", "Marco zrezygnował z wakacji w Grecji.",
         "Po polsku „z”, po włosku *rinunciare a*, nie *da*.", "Zwróć uwagę na słowo przed *una vacanza*.", "podróże", CS, unlock="learned"))

# ---------- credere.a ----------
T = "v.credere.a"; CS = ["BELIEVE"]
add(ic("", T, "credere a qualcuno / a qualcosa", "wierzyć komuś, wierzyć w to, co ktoś mówi",
       ("Non credo a Marco: dice cose diverse ogni giorno.", "Nie wierzę Markowi: codziennie mówi co innego."), "y",
       "", conj(["credere", "credo", "credi", "crede", "crediamo", "credete", "credono"]), "rodzina", CS))
add(item("", "PI", T, "Paolo racconta sempre storie incredibili, quindi nessuno ___ lui.", "crede a",
         "Paolo zawsze opowiada niewiarygodne historie, więc nikt mu nie wierzy.",
         "Nie wierzą jego słowom → *credere a*: *crede a lui*.", "Co oznacza *quindi* po przecinku?", "rodzina", CS,
         options=["crede a", "pensa a", "assiste a", "gioca a"]))
add(item("", "PI", T, "Il bambino dice che ha visto un drago e sua sorella non ___ una parola.", "crede a",
         "Chłopiec mówi, że widział smoka, a jego siostra nie wierzy w ani jedno słowo.",
         "Nie wierzy w to, co mówi brat → *credere a*: *non crede a una parola*.", "Zwróć uwagę na *drago*.", "rodzina", CS,
         options=["crede a", "pensa a", "rinuncia a", "serve a"], gloss={"drago": "smok"}))
add(item("", "PC", T, "wierzyć (Marcie)", "credere a Marta", "wierzyć Marcie",
         "Wierzyć komuś → *credere a*: *credere a Marta*.", "", "rodzina", CS,
         variants=vs(["credo", "credi", "crede", "crediamo", "credete", "credono"], "a Marta")))
add(item("", "GF", T, "Anna dice che arriva domani, ma io non ___ lei: ha già cambiato idea tre volte.", "credo a",
         "Anna mówi, że przyjedzie jutro, ale nie wierzę jej: już trzy razy zmieniła zdanie.",
         "Nie wierzę jej słowom → *credere a*: *non credo a lei*.", "Zastanów się nad słowami *tre volte*.", "rodzina", CS))
add(item("", "GF", T, "Il professore non ___ scuse di Luca: sono sempre le stesse.", "crede alle",
         "Profesor nie wierzy w wymówki Luki: zawsze są te same.",
         "*A* + *le* → *alle*: <b>crede alle</b> *scuse*.", "Sprawdź liczbę rzeczownika *scuse*.", "szkoła", CS))
add(item("", "PF", T, "Kolega opowiada, że Marta wygrała milion na loterii. Powiedz, że nie wierzysz w tę historię.",
         "Non credo a questa storia.", "Nie wierzę w tę historię.", "Nie wierzyć w opowieść → *credere a*: *non credo a questa storia*.", "", "wiadomości", CS,
         variants=["Non credo alla storia.", "Non credo alla sua storia.", "Non credo a una parola.", "Non credo a quello che dici.", "Non credo a questa cosa.", "Non credo a questa notizia.", "Non credo a una sola parola."]))

# ---------- giocare ----------
T = "v.giocare"; CS = ["a#event"]
add(ic("", T, "giocare a calcio, a carte", "grać w (grę, sport)",
       ("I ragazzi giocano a pallavolo ogni martedì.", "Chłopcy grają we wtorki w siatkówkę."), "n",
       "Po polsku „grać w”, więc kusi *in*. Po włosku *giocare a*, a instrument to *suonare*: *suono la chitarra*.",
       conj(["giocare", "gioco", "giochi", "gioca", "giochiamo", "giocate", "giocano"]), "czas wolny", CS))
add(item("", "PI", T, "Il sabato sera Chiara e le amiche ___ carte fino a tardi.", "giocano a",
         "W soboty wieczorem Chiara i koleżanki grają w karty do późna.",
         "Karty to gra → *giocare a*: *giocano a carte*.", "Co robi się z kartami?", "czas wolny", CS,
         options=["giocano a", "pensano a", "partecipano a", "assistono a"]))
add(item("", "PC", T, "grać w (karty)", "giocare a carte", "grać w karty",
         "Grać w grę → *giocare a*: *giocare a carte*.", "", "czas wolny", CS,
         variants=vs(["gioco", "giochi", "gioca", "giochiamo", "giocate", "giocano"], "a carte")))
add(item("", "GF", T, "Il fine settimana Marco e suo fratello ___ tennis nel parco.", "giocano a",
         "W weekend Marco i jego brat grają w tenisa w parku.",
         "Sport → *giocare a*: <b>giocano a</b> *tennis*.", "Zwróć uwagę na słowa *nel parco*.", "czas wolny", CS,
         variants=["giocano al"]))
add(item("", "GF", T, "Ogni sera Elena ___ la chitarra per i suoi figli.", "suona",
         "Co wieczór Elena gra dzieciom na gitarze.",
         "Instrument → *suonare*, bez przyimka: *suona la chitarra*.", "Co Elena trzyma w rękach?", "rodzina", CS))
add(item("", "GF", T, "Nel pomeriggio Giulia e Paolo ___ pallavolo in spiaggia.", "giocano a",
         "Po południu Giulia i Paolo grają w siatkówkę na plaży.",
         "Gra zespołowa → *giocare a*: <b>giocano a</b> *pallavolo*.", "Spójrz na *in spiaggia*.", "czas wolny", CS,
         variants=["giocano alla"]))
add(item("", "PF", T, "Kolega pyta, co robisz w niedzielę po południu. Odpowiedz, że grasz w piłkę nożną z przyjaciółmi.",
         "Gioco a calcio con gli amici.", "Gram w piłkę nożną z przyjaciółmi.", "Grać w sport → *giocare a*: *gioco a calcio*.", "", "czas wolny", CS,
         variants=["Gioco al calcio con gli amici.", "Gioco a calcio con i miei amici.", "Gioco a pallone con gli amici.", "Gioco a calcio con degli amici.", "La domenica pomeriggio gioco a calcio con gli amici.", "Gioco a calcetto con gli amici.", "Gioco a calcio con gli amici la domenica."]))
add(item("", "FX", T, "Pamiętaj: giocare a calcio, a carte.\nI cugini di Marta giocano in tennis ogni domenica.",
         "I cugini di Marta giocano a tennis ogni domenica.", "Kuzyni Marty grają w tenisa w każdą niedzielę.",
         "Po polsku „w”, po włosku *giocare a*, nie *in*.", "Przyjrzyj się słowu przed *tennis*.", "czas wolny", CS, unlock="learned",
         variants=["I cugini di Marta giocano al tennis ogni domenica."]))

# ---------- servire ----------
T = "v.servire"; CS = ["a#use"]
add(ic("", T, "servire a qualcosa", "służyć do (czegoś), przydać się do",
       ("A che cosa serve questo pulsante verde?", "Do czego służy ten zielony przycisk?"), "y",
       "", conj(["servire", "serve", "servono"]) + ["serve per", "servono per", "servire per"], "technologia", CS))
add(item("", "PI", T, "Questo coltello ___ tagliare il pane, non la carne.", "serve a",
         "Ten nóż służy do krojenia chleba, nie mięsa.",
         "Przeznaczenie przedmiotu → *servire a*: *serve a tagliare*.", "Co mówi druga część zdania po przecinku?", "jedzenie", CS,
         options=["serve a", "si abitua a", "rinuncia a", "gioca a"], variants=["serve per"]))
add(item("", "PC", T, "służyć do (krojenia chleba)", "servire a tagliare il pane", "służyć do krojenia chleba",
         "Przeznaczenie → *servire a*: *servire a tagliare il pane*.", "", "jedzenie", CS,
         variants=["servire per tagliare il pane", "serve a tagliare il pane", "serve per tagliare il pane", "servono a tagliare il pane", "servono per tagliare il pane"]))
add(item("", "GF", T, "Questo programma ___ tradurre testi lunghi in pochi secondi.", "serve a",
         "Ten program służy do tłumaczenia długich tekstów w kilka sekund.",
         "Do czego program służy → *servire a*: *serve a tradurre*.", "Zwróć uwagę na *in pochi secondi*.", "technologia", CS,
         variants=["serve per"]))
add(item("", "GF", T, "Secondo Luca queste riunioni non ___ niente: durano due ore e nessuno decide.", "servono a",
         "Według Luki te zebrania do niczego nie służą: trwają dwie godziny i nikt nie decyduje.",
         "Do niczego się nie przydają → *servire a*: *non servono a niente*.", "Co Luca mówi o wyniku zebrań?", "biuro", CS))
add(item("", "GF", T, "Le password lunghe ___ proteggere i dati: per questo il sistema chiede venti caratteri.", "servono a",
         "Długie hasła służą do ochrony danych: dlatego system wymaga dwudziestu znaków.",
         "Cel długich haseł → *servire a*: *servono a proteggere*.", "Co tłumaczy zdanie po dwukropku?", "technologia", CS,
         variants=["servono per"]))
add(item("", "PF", T, "Dziecko pyta, do czego służy ta duża łyżka. Wyjaśnij, że do mieszania zupy.",
         "Serve a mescolare la zuppa.", "Służy do mieszania zupy.", "Przeznaczenie → *servire a*: *serve a mescolare*.", "", "dom", CS,
         variants=["Serve per mescolare la zuppa.", "Questo cucchiaio serve a mescolare la zuppa.", "Questo cucchiaio serve per mescolare la zuppa.", "Il cucchiaio serve a mescolare la zuppa.", "Serve a girare la zuppa.", "Serve a mescolare la minestra.", "Serve per girare la zuppa."]))

# ---------- abituarsi ----------
T = "v.abituarsi"; CS = ["a#mental"]
add(ic("", T, "abituarsi a qualcosa", "przyzwyczaić się do (czegoś)",
       ("Dopo un mese Elena si abitua alla nuova città.", "Po miesiącu Elena przyzwyczaja się do nowego miasta."), "y",
       "", conj(["abituarsi", "mi abituo", "ti abitui", "si abitua", "ci abituiamo", "vi abituate", "si abituano"]) + [f"si sono abituati {a}" for a in A] + [f"si è abituata {a}" for a in A], "miasto", CS))
add(item("", "PI", T, "Poco a poco Paolo ___ un orario nuovo: ora si alza alle sei senza problemi.", "si abitua a",
         "Stopniowo Paolo przyzwyczaja się do nowego rozkładu: teraz wstaje o szóstej bez problemu.",
         "Stopniowa zmiana nawyku → *abituarsi a*: *si abitua a un orario*.", "Zwróć uwagę na *poco a poco*.", "praca", CS,
         options=["si abitua a", "rinuncia a", "pensa a", "serve a"]))
add(item("", "PC", T, "przyzwyczaić się do (hałasu)", "abituarsi al rumore", "przyzwyczaić się do hałasu",
         "Przyzwyczaić się do czegoś → *abituarsi a*: *abituarsi al rumore*.", "", "miasto", CS,
         variants=vs(["mi abituo", "ti abitui", "si abitua", "ci abituiamo", "vi abituate", "si abituano"], "al rumore")))
add(item("", "GF", T, "Dopo due mesi con un neonato, Anna e Marco ___ svegliarsi alle cinque.", "si sono abituati a",
         "Po dwóch miesiącach z noworodkiem Anna i Marco przyzwyczaili się do wstawania o piątej.",
         "Zmiana nawyku → *abituarsi a*; przed bezokolicznikiem samo *a*: *si sono abituati a svegliarsi*.", "Zwróć uwagę na *dopo due mesi*.", "rodzina", CS,
         variants=["si abituano a"], gloss={"neonato": "noworodek"}))
add(item("", "GF", T, "Dopo il trasloco in campagna, Giulia ___ silenzio della notte.", "si abitua al",
         "Po przeprowadzce na wieś Giulia przyzwyczaja się do nocnej ciszy.",
         "*A* + *il* → *al*: <b>si abitua al</b> *silenzio*.", "Sprawdź rodzaj rzeczownika *silenzio*.", "dom", CS,
         variants=["si è abituata al"]))
add(item("", "PF", T, "Włoski kolega pyta, jak ci się mieszka w nowym mieście. Odpowiedz, że dopiero przyzwyczajasz się do zimna.",
         "Mi sto abituando al freddo.", "Przyzwyczajam się do zimna.", "Przyzwyczajać się do czegoś → *abituarsi a*: *mi abituo al freddo*.", "", "pogoda", CS,
         variants=["Mi abituo al freddo.", "Mi sto ancora abituando al freddo.", "Mi sto abituando all'inverno.", "Mi abituo all'inverno.", "Mi sto abituando al clima.", "Mi abituo al clima.", "Mi sto abituando un po' al freddo.", "Mi sto abituando al freddo, ma è dura."]))

os.makedirs(os.path.join(ROOT, "lexical"), exist_ok=True)
with open(os.path.join(ROOT, "lexical", "L32.jsonl"), "w", encoding="utf-8", newline="\n") as f:
    for x in items:
        f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(items))

# ---------- drip loc.dietro ----------
T = "loc.dietro"; CS = ["TS-SPACE"]
dr = []
def dadd(x):
    x["id"] = f"D-loc.dietro-{len(dr)+1:03d}"
    dr.append(x)
dadd(ic("", T, "dietro", "za (stoję za czymś), z tyłu",
        ("Il gatto dorme dietro il divano.", "Kot śpi za kanapą."), "y", "",
        ["dietro", "dietro a", "dietro di"], "dom", CS))
dadd(item("", "PI", T, "Non trovo il telecomando: è caduto ___ il divano, tra il muro e lo schienale.", "dietro",
          "Nie mogę znaleźć pilota: wpadł za kanapę, między ścianę a oparcie.",
          "Między ścianą a oparciem, czyli z tyłu → *dietro*: *dietro il divano*.", "Spójrz na słowa *tra il muro e lo schienale*.", "dom", CS,
          options=["dietro", "davanti a", "dietro di"], variants=["dietro a"]))
dadd(item("", "PI", T, "Non vedo niente, perché un signore altissimo è seduto proprio ___ me.", "davanti a",
          "Nic nie widzę, bo tuż przede mną siedzi bardzo wysoki pan.",
          "Zasłania widok, więc siedzi z przodu → *davanti a*: *davanti a me*.", "Co sprawia, że nic nie widać?", "kultura", CS,
          options=["davanti a", "dietro di", "dietro"]))
dadd(item("", "PC", T, "za (domem)", "dietro la casa", "za domem",
          "Za czymś → *dietro*: *dietro la casa*.", "", "dom", CS,
          variants=["dietro casa", "dietro alla casa", "dietro a casa", "dietro una casa", "dietro a una casa"]))
dadd(item("", "PC", T, "za (mną)", "dietro di me", "za mną",
          "Przed zaimkiem osobowym → *dietro di*: *dietro di me*.", "", "miasto", CS,
          variants=["dietro a me"]))
dadd(item("", "GF", T, "Nella foto di classe i bambini più alti stanno ___, quelli piccoli stanno davanti.", "dietro",
          "Na zdjęciu klasowym najwyżsi uczniowie stoją z tyłu, a mali stoją z przodu.",
          "Przeciwieństwo *davanti* → *dietro*: wysocy stoją z tyłu.", "Co mówi druga część zdania po przecinku?", "szkoła", CS))
dadd(item("", "GF", T, "Mi hanno parcheggiato la macchina proprio ___ garage e adesso non riesco a uscire.", "davanti al",
          "Zaparkowali mi samochód tuż przed garażem i teraz nie mogę wyjechać.",
          "Samochód blokuje wyjazd, więc stoi przed bramą: <b>davanti al</b> *garage*.", "Dlaczego nie można wyjechać?", "miasto", CS,
          variants=["di fronte al"]))
dadd(item("", "GF", T, "Dall'ingresso non si vede il parcheggio dei dipendenti: è ___ edificio.", "dietro l'",
          "Od wejścia nie widać parkingu dla pracowników: jest za budynkiem.",
          "Nie widać go od frontu, więc jest z tyłu: <b>dietro l'</b>*edificio*.", "Co oznacza zdanie *non si vede*?", "biuro", CS,
          variants=["dietro all'", "dietro a l'"][:1]))
dadd(item("", "GF", T, "Non girarti: sono ___ di te e ti sto per fare una sorpresa.", "dietro",
          "Nie odwracaj się: stoję za tobą i zaraz zrobię ci niespodziankę.",
          "Przed zaimkiem *di te* → <b>dietro</b> *di te*: stoję z tyłu.", "Dlaczego ktoś mówi *non girarti*?", "rodzina", CS,
          variants=[]))
dadd(item("", "PF", T, "Turysta pyta cię, gdzie jest toaleta. Powiedz, że za barem.",
          "La toilette è dietro il bar.", "Toaleta jest za barem.", "Za czymś → *dietro*: *dietro il bar*.", "", "podróże", CS,
          variants=["Il bagno è dietro il bar.", "È dietro il bar.", "La toilette è dietro al bar.", "Il bagno è dietro al bar.", "La toilette è dietro a un bar.", "Dietro il bar.", "Il bagno è dietro il bar, a destra."]))
with open(os.path.join(ROOT, "drip", "loc.dietro.jsonl"), "w", encoding="utf-8", newline="\n") as f:
    for x in dr:
        f.write(json.dumps(x, ensure_ascii=False) + "\n")
print(len(dr))
