# -*- coding: utf-8 -*-
"""Generator for banks/grammar/L07.jsonl (S3b rewrite). Run from _build/."""
import json, os, itertools

CS = {"per.dest": ["DIR"], "per.rec": ["INDIRECT"], "per.dur": ["TIME-DUR"], "per.thank": ["CAUSE"],
      "per.opin": ["OPINION"], "per.chan": ["MEANS"], "per.cent": ["QUANT"], "q.per": ["Q-PREP", "TIME-DUR", "INDIRECT"]}
MODE = {"GF": "prod", "SF": "prod", "PS": "prod", "CT": "prod", "MC": "comp", "SI": "comp"}
items = []


def it(t, target, prompt, answer, expl, hint, tr, theme, variants=None, options=None, ok=None, l1="", gloss=None):
    items.append({"id": "", "type": t, "target": target, "prompt": prompt, "answer": answer,
                  "variants": variants or [], "options": options, "ok": ok, "expl": expl, "hint": hint,
                  "mode": MODE[t], "confusion_set": CS[target], "l1_contrast": l1, "theme": theme,
                  "gloss": gloss or {}, "tr": tr, "unlock": ""})


def SF(target, s, fixed, expl, hint, tr, theme, variants=None, l1="", gloss=None):
    ok = fixed is None
    it("SF", target, s, s if ok else fixed, expl, hint, tr, theme, variants=variants, ok=ok, l1=l1, gloss=gloss)


def uniq(xs, ans):
    out = []
    for x in xs:
        if x != ans and x not in out:
            out.append(x)
    return out

# ---------------- per.dest ----------------
T = "per.dest"
it("GF", T, "Mia madre arriva stasera: il suo treno parte ___ Verona alle tre.", "da",
   "Pociąg rusza z Werony i jedzie tutaj → *parte da Verona*. *Parte per Verona* znaczyłoby, że jedzie do Werony.",
   "Mama przyjeżdża tutaj. Gdzie zaczyna się jej podróż?",
   "Mama przyjeżdża dziś wieczorem: jej pociąg odjeżdża z Werony o trzeciej.", "podróże")
it("GF", T, "Sono partita da Milano alle sette e sono arrivata ___ Roma alle dieci.", "a",
   "Przy *arrivare* miasto bierze *a*: *sono arrivata a Roma*. *Per* stoi przy *partire* i przy pociągu, który dopiero jedzie.",
   "Spójrz na czasownik tuż przed luką: wyjazd czy przyjazd?",
   "Wyjechałam z Mediolanu o siódmej i przyjechałam do Rzymu o dziesiątej.", "podróże",
   l1="Po polsku „przyjechać do Rzymu”, po włosku *arrivare a Roma*.")
it("MC", T, "Ho comprato due biglietti ___ Venezia: partiamo sabato mattina.", "per",
   "Bilet „do” miasta bierze *per*: *due biglietti per Venezia*. *A* stoi po czasowniku ruchu, jak w *vado a Venezia*.",
   "Przed luką stoi rzeczownik *biglietti*, a nie czasownik ruchu.",
   "Kupiłem dwa bilety do Wenecji: wyjeżdżamy w sobotę rano.", "podróże", options=["per", "a", "in"],
   l1="Po polsku „bilety do Wenecji”, ale *do* nie daje tu *a*: *biglietti per Venezia*.")
SF(T, "Domani parto a Parigi per lavoro e torno venerdì.", "Domani parto per Parigi per lavoro e torno venerdì.",
   "Po *partire* cel podróży bierze *per*: *parto per Parigi*. *A* stoi po *andare* i *arrivare*.",
   "Spójrz na czasownik: *partire* czy *andare*?",
   "Jutro wyjeżdżam służbowo do Paryża i wracam w piątek.", "praca",
   l1="Po polsku „wyjeżdżam do Paryża”, po włosku *parto per Parigi*.")
SF(T, "Il volo per Varsavia parte da Milano alle nove.", None,
   "*Per Varsavia* to cel lotu, a *da Milano* to miejsce startu. Zdanie jest poprawne.",
   "Sprawdź oba przyimki: dokąd leci samolot i skąd startuje?",
   "Samolot do Warszawy odlatuje z Mediolanu o dziewiątej.", "podróże")
v = ["Vorrei un biglietto per Firenze, per favore.", "Un biglietto per Firenze, per favore.",
     "Vorrei comprare un biglietto per Firenze.", "Vorrei un biglietto per Firenze, grazie.",
     "Buongiorno, vorrei un biglietto per Firenze.", "Voglio un biglietto per Firenze.",
     "Vorrei comprare un biglietto per Firenze, per favore.", "Buongiorno, vorrei un biglietto per Firenze, per favore."]
it("PS", T, "Stoisz przy kasie na dworcu. Poproś o bilet do Florencji.\n(volere / biglietto / Firenze)",
   "Vorrei un biglietto per Firenze.",
   "Bilet „do” miasta to *un biglietto per Firenze*.",
   "Po polsku „bilet do Florencji”. Czy *biglietto* to czasownik ruchu?",
   "Poproszę bilet do Florencji.", "podróże", variants=v,
   l1="Po polsku „bilet do Florencji”, po włosku *un biglietto per Firenze*.")
v = ["Parto per Milano domani mattina.", "Sì, domani mattina parto per Milano.", "Domani mattina partirò per Milano.",
     "Parto domani mattina per Milano.", "Domani mattina vado a Milano.", "Vado a Milano domani mattina.",
     "Domani mattina parto, vado a Milano.", "Domani mattina parto per Milano, per lavoro.",
     "Sì, parto per Milano domani mattina."]
it("PS", T, "Koleżanka widzi u ciebie walizkę. Powiedz, że jutro rano wyjeżdżasz do Mediolanu.\n(domani mattina / partire / Milano)",
   "Domani mattina parto per Milano.",
   "Z *partire* cel podróży bierze *per*: *parto per Milano*. Z *andare* byłoby *vado a Milano*.",
   "Spójrz na czasownik z nawiasu: *partire*.",
   "Jutro rano wyjeżdżam do Mediolanu.", "podróże", variants=v,
   l1="Po polsku „wyjeżdżam do Mediolanu”: *do* nie daje tu *a*, tylko *per*.")
it("CT", T, "Questo è il treno ___ Roma: salgo e parto subito.\nQuesto è il treno ___ Roma: mia sorella scende adesso.",
   "per | da",
   "Pierwszy pociąg jedzie do Rzymu → *il treno per Roma*. Z drugiego wysiada siostra, więc przyjechał z Rzymu → *il treno da Roma*.",
   "W którym pociągu ktoś zaczyna podróż, a w którym ją kończy?",
   "To pociąg do Rzymu: wsiadam i zaraz jadę. / To pociąg z Rzymu: moja siostra właśnie wysiada.", "podróże")
it("CT", T, "Domani parto ___ Torino con il primo treno.\nDomani vado ___ Torino con il primo treno.", "per | a",
   "*Partire* łączy się z *per*: *parto per Torino*. *Andare* łączy się z *a*: *vado a Torino*.",
   "Porównaj czasowniki przed lukami.",
   "Jutro wyjeżdżam do Turynu pierwszym pociągiem. / Jutro jadę do Turynu pierwszym pociągiem.", "podróże")

# ---------------- per.rec ----------------
T = "per.rec"
it("GF", T, "Prima di partire ho dato le chiavi di casa ___ mia vicina.", "a",
   "*Dare* łączy się z *a*: *ho dato le chiavi a mia vicina*. *Per* stoi przy rzeczy przeznaczonej dla kogoś, nie po *dare*.",
   "Po polsku „dać sąsiadce”, bez przyimka. Jaki przyimek łączy się z *dare*?",
   "Przed wyjazdem dałem sąsiadce klucze do domu.", "dom",
   l1="Po polsku „dać sąsiadce” (celownik), po włosku *dare a qualcuno*.")
it("MC", T, "Ho regalato una sciarpa ___ Paolo per il suo ultimo giorno in ufficio.", "a",
   "*Regalare* łączy się z *a*: *ho regalato una sciarpa a Paolo*. *Per* stoi przy samym rzeczowniku: *una sciarpa per Paolo*.",
   "Spójrz na czasownik przed rzeczą: *regalare*.",
   "Podarowałem Paolowi szalik na jego ostatni dzień w biurze.", "praca", options=["a", "per", "di"],
   l1="Po polsku „prezent dla Paola” kusi, żeby dać *per*, ale *regalare* bierze *a*.")
it("MC", T, "Ho comprato questo libro ___ te: so che ti piacciono i gialli.", "per",
   "Książka jest przeznaczona dla ciebie → *per te*. *Con te* znaczyłoby, że kupowaliście razem.",
   "Co mówi druga część zdania?",
   "Kupiłem tę książkę dla ciebie: wiem, że lubisz kryminały.", "kultura", options=["per", "con", "da"],
   gloss={"gialli": "kryminały"})
SF(T, "Ho un piccolo regalo a te: l'ho comprato a Napoli.", "Ho un piccolo regalo per te: l'ho comprato a Napoli.",
   "Przy rzeczowniku odbiorca bierze *per*: *un regalo per te*. *A te* stoi po czasowniku, jak w *lo do a te*.",
   "Sprawdź, czy odbiorca stoi przy rzeczowniku *regalo*, czy po czasowniku dawania.",
   "Mam dla ciebie mały prezent: kupiłem go w Neapolu.", "rodzina",
   l1="Po polsku „prezent dla ciebie” → *un regalo per te*, nie *a te*.")
SF(T, "Ho dato il mio vecchio computer per mio nipote.", "Ho dato il mio vecchio computer a mio nipote.",
   "*Dare* łączy się z *a*: *ho dato il computer a mio nipote*.",
   "Spójrz na czasownik: *dare*.",
   "Dałem mój stary komputer bratankowi.", "technologia",
   l1="Potoczne polskie „dałem dla bratanka” kusi, żeby dać *per*, ale *dare* bierze *a*.")
SF(T, "Ieri sera ho mandato tutte le foto a Chiara.", None,
   "*Mandare* łączy się z *a*: *ho mandato le foto a Chiara*. Zdanie jest poprawne.",
   "Spójrz na czasownik *mandare*. Co stoi po nim?",
   "Wczoraj wieczorem wysłałem Chiarze wszystkie zdjęcia.", "technologia",
   l1="Po polsku „wysłałem zdjęcia do Chiary”, a po włosku *a Chiara*.")
v = ["I cioccolatini sono per Marta.", "Sono per Marta.", "Sono cioccolatini per Marta.", "Questi sono per Marta.",
     "Sono per Marta, questi cioccolatini.", "Questi cioccolatini sono per Marta, non per te.",
     "No, sono per Marta.", "No, questi cioccolatini sono per Marta.", "I cioccolatini sono per Marta, non per te."]
it("PS", T, "Kolega widzi na twoim biurku pudełko czekoladek i chce się poczęstować. Powiedz mu, że są dla Marty.\n(cioccolatini / Marta)",
   "Questi cioccolatini sono per Marta.",
   "Czekoladki są przeznaczone dla Marty → *sono per Marta*.",
   "Marta już je ma czy dopiero je dostanie?",
   "Te czekoladki są dla Marty.", "praca", variants=v,
   l1="Po polsku „dla Marty”, po włosku *per Marta*.")
v = []
for d in ("Domani", ""):
    for verb in ("do", "darò"):
        for ch in ("le chiavi", "le chiavi di casa"):
            for p in ("ad", "a"):
                if d:
                    v.append(f"Domani {verb} {ch} {p} Anna.")
                    v.append(f"{verb.capitalize()} {ch} {p} Anna domani.")
v.append("Domani le chiavi le do ad Anna.")
v.append("Domani lascio le chiavi ad Anna.")
v.append("Domani lascio le chiavi a Anna.")
it("PS", T, "Wyjeżdżasz na tydzień. Powiedz koledze, że jutro dasz Annie klucze.\n(domani / dare / chiavi / Anna)",
   "Domani do le chiavi ad Anna.",
   "*Dare* łączy się z *a*, a przed *A* piszesz zwykle *ad*: *do le chiavi ad Anna*.",
   "Spójrz na czasownik *dare*. Jakim słowem zaczyna się imię?",
   "Jutro dam Annie klucze.", "dom", variants=uniq(v, "Domani do le chiavi ad Anna."),
   l1="Po polsku „dam Annie” (celownik), po włosku *do ad Anna*.")
it("CT", T, "Ho un regalo ___ Anna: è nella mia borsa.\nHo dato un regalo ___ Anna ieri sera.", "per | ad",
   "Przy rzeczowniku *regalo* stoi *per*: *un regalo per Anna*. Po *dare* stoi *a* (przed *A* zwykle *ad*): *ho dato un regalo ad Anna*.",
   "Porównaj, co stoi przed luką: rzeczownik czy czasownik dawania.",
   "Mam prezent dla Anny: jest w mojej torbie. / Wczoraj wieczorem dałem Annie prezent.", "rodzina",
   variants=["per | a"])

# ---------------- per.dur ----------------
T = "per.dur"
it("GF", T, "Studio italiano ___ due anni e adesso capisco quasi tutto.", "da",
   "Nauka trwa do dziś → *studio italiano da due anni*. *Per* pasuje do okresu, który się skończył albo jest zaplanowany.",
   "Czy ta nauka już się skończyła?",
   "Uczę się włoskiego od dwóch lat i teraz rozumiem prawie wszystko.", "szkoła",
   l1="Po polsku „uczę się od dwóch lat”: *od* przy czynności, która trwa, daje *da*.")
it("GF", T, "L'anno scorso ho lavorato a Londra ___ sei mesi, poi sono tornata a casa.", "per",
   "Praca w Londynie się skończyła → *ho lavorato per sei mesi*. Można też bez przyimka: *ho lavorato sei mesi*.",
   "Czy ta praca trwa do dziś?",
   "W zeszłym roku pracowałam w Londynie przez sześć miesięcy, potem wróciłam do domu.", "praca", variants=["Ø"],
   l1="Po polsku „przez sześć miesięcy”: tu *przez* daje *per* albo nic.")
it("MC", T, "Ho letto tutto il libro ___ due giorni: non riuscivo a smettere.", "in",
   "Liczysz czas potrzebny na całą książkę → *in due giorni*. *Per due giorni* mówi tylko, jak długo trwało czytanie.",
   "Książka jest przeczytana do końca. Ile czasu to zajęło?",
   "Przeczytałem całą książkę w dwa dni: nie mogłem przestać.", "kultura", options=["in", "per", "da"],
   l1="Po polsku „w dwa dni” → *in due giorni*.")
it("MC", T, "Ieri sera ho guardato la TV ___ tre ore, poi sono andato a letto.", "per",
   "Oglądanie się skończyło, a ty podajesz, ile trwało → *per tre ore* (albo bez przyimka).",
   "Czy oglądanie trwa do teraz? Czy coś tu zostało skończone w tym czasie?",
   "Wczoraj wieczorem oglądałem telewizję przez trzy godziny, potem poszedłem spać.", "dom",
   options=["per", "da", "in"])
SF(T, "Abito a Bologna per cinque anni e mi trovo benissimo.", "Abito a Bologna da cinque anni e mi trovo benissimo.",
   "Mieszkasz tam nadal (*abito*, czas teraźniejszy) → *abito da cinque anni*.",
   "Spójrz na czas czasownika *abito*. Czy to się skończyło?",
   "Mieszkam w Bolonii od pięciu lat i bardzo mi się tu podoba.", "miasto",
   l1="Po polsku „mieszkam od pięciu lat”: przy czynności, która trwa, jest *da*.")
SF(T, "Ieri ho aspettato l'autobus da mezz'ora, poi ho preso un taxi.",
   "Ieri ho aspettato l'autobus per mezz'ora, poi ho preso un taxi.",
   "Czekanie się skończyło → *ho aspettato per mezz'ora* albo bez przyimka. *Da* pasuje do czynności, która trwa do teraz.",
   "Czy to czekanie jeszcze trwa?",
   "Wczoraj czekałem na autobus pół godziny, potem wziąłem taksówkę.", "miasto",
   variants=["Ieri ho aspettato l'autobus mezz'ora, poi ho preso un taxi."])
SF(T, "Siamo rimasti in Sicilia due settimane e poi siamo tornati a Milano.", None,
   "Przy czasie trwania *per* można pominąć: *siamo rimasti due settimane* jest poprawne.",
   "Po polsku nie ma tu przyimka. Czy po włosku musi być?",
   "Zostaliśmy na Sycylii dwa tygodnie, a potem wróciliśmy do Mediolanu.", "podróże")
SF(T, "Ho vissuto a Torino per tre anni, adesso abito a Genova.", None,
   "Życie w Turynie się skończyło → *ho vissuto per tre anni*. Gdyby trwało do dziś, byłoby *da*.",
   "Gdzie ta osoba mieszka teraz?",
   "Mieszkałem w Turynie przez trzy lata, teraz mieszkam w Genui.", "miasto")
v = []
for s in ("Siamo stati", "Siamo state", "Sono stato", "Sono stata"):
    v += [f"{s} in Grecia per due settimane.", f"{s} in Grecia due settimane.",
          f"{s} due settimane in Grecia.", f"{s} per due settimane in Grecia."]
v += ["Siamo rimasti in Grecia per due settimane.", "Siamo rimasti in Grecia due settimane.",
      "Siamo stati in vacanza in Grecia per due settimane."]
it("PS", T, "Kolega pyta o wakacje. Powiedz, że byliście w Grecji dwa tygodnie.\n(stare / Grecia / due settimane)",
   "Siamo stati in Grecia per due settimane.",
   "Pobyt się skończył → *per due settimane* albo bez przyimka. Kraj bierze *in*: *in Grecia*.",
   "Wakacje już się skończyły. Jaki przyimek stoi przed nazwą kraju?",
   "Byliśmy w Grecji przez dwa tygodnie.", "podróże", variants=uniq(v, "Siamo stati in Grecia per due settimane."))
v = ["Vorrei prenotare una camera per tre notti, per favore.", "Voglio prenotare una camera per tre notti.",
     "Prenoto una camera per tre notti.", "Buongiorno, vorrei prenotare una camera per tre notti.",
     "Vorrei prenotare una camera per tre notti, grazie.", "Vorrei prenotare una camera doppia per tre notti.",
     "Vorrei prenotare una camera singola per tre notti.", "Vorrei prenotare per tre notti una camera.",
     "Posso prenotare una camera per tre notti?", "Buongiorno, vorrei prenotare una camera per tre notti, per favore."]
it("PS", T, "Dzwonisz do hotelu. Powiedz, że chcesz zarezerwować pokój na trzy noce.\n(prenotare / camera / tre notti)",
   "Vorrei prenotare una camera per tre notti.",
   "Planowany okres pobytu bierze *per*: *una camera per tre notti*. Polskie „na” nie daje tu *su* ani *a*.",
   "Po polsku „na trzy noce”. Ile ma trwać pobyt i czy już się zaczął?",
   "Chciałbym zarezerwować pokój na trzy noce.", "podróże", variants=v,
   l1="Po polsku „pokój na trzy noce”, po włosku *una camera per tre notti*.")
it("CT", T, "Abito a Roma ___ tre anni: mi piace molto.\nHo abitato a Roma ___ tre anni, poi sono tornato in Polonia.",
   "da | per",
   "Pierwsze trwa do dziś → *da tre anni*. Drugie się skończyło → *per tre anni* albo bez przyimka.",
   "Porównaj czasy czasowników: *abito* i *ho abitato*.",
   "Mieszkam w Rzymie od trzech lat: bardzo mi się podoba. / Mieszkałem w Rzymie przez trzy lata, potem wróciłem do Polski.",
   "miasto", variants=["da | Ø"])
it("CT", T, "Ho fatto tutti i compiti ___ un'ora: erano facili.\nHo fatto i compiti ___ un'ora, ma non li ho finiti.",
   "in | per",
   "Pierwsze: ile czasu zajęło zrobienie wszystkiego → *in un'ora*. Drugie: jak długo trwała praca → *per un'ora* albo bez przyimka.",
   "W którym zdaniu zadania są zrobione do końca?",
   "Zrobiłem wszystkie zadania w godzinę: były łatwe. / Odrabiałem lekcje przez godzinę, ale ich nie skończyłem.",
   "szkoła", variants=["in | Ø"])

# ---------------- per.thank ----------------
T = "per.thank"
it("GF", T, "Grazie ___ Luca ho trovato un buon dentista vicino a casa.", "a",
   "*Grazie a* znaczy „dzięki komuś”: *grazie a Luca*. *Grazie per* to podziękowanie za coś.",
   "Po luce stoi osoba, a potem zdanie o tym, co się udało.",
   "Dzięki Luce znalazłem dobrego dentystę blisko domu.", "zdrowie",
   l1="Po polsku „dzięki Luce” to celownik → *grazie a Luca*.")
it("MC", T, "Grazie ___ tutto, siete stati gentilissimi con noi.", "per",
   "Dziękujesz za coś → *grazie per tutto*. Można też *grazie di tutto*.",
   "Po luce stoi rzecz czy osoba?",
   "Dziękujemy za wszystko, byliście dla nas bardzo mili.", "rodzina", options=["per", "a", "con"],
   l1="Po polsku „dziękuję za”: *za* nie daje tu *a*.")
it("MC", T, "Grazie ___ te ho finito il lavoro in tempo.", "a",
   "Dzięki tobie praca jest skończona → *grazie a te*. *Grazie per* stoi przed tym, za co dziękujesz.",
   "Po *te* nie ma rzeczy, za którą dziękujesz. Co mówi reszta zdania?",
   "Dzięki tobie skończyłem pracę na czas.", "praca", options=["a", "per", "di"])
SF(T, "Grazie per Giulia ho trovato questo lavoro.", "Grazie a Giulia ho trovato questo lavoro.",
   "„Dzięki Giulii” → *grazie a Giulia*. *Grazie per* łączy się z tym, za co dziękujesz: *grazie per l'aiuto*.",
   "Co stoi po *grazie*: rzecz, za którą dziękujesz, czy osoba?",
   "Dzięki Giulii znalazłem tę pracę.", "praca",
   l1="Po polsku „dzięki Giulii” to celownik → *grazie a Giulia*.")
SF(T, "Grazie di tutto: ci vediamo a Natale.", None,
   "Po *grazie* przed rzeczą może stać *per* albo *di*: *grazie di tutto* jest poprawne.",
   "Sprawdź na karcie, jakie przyimki mogą stać po *grazie*.",
   "Dziękuję za wszystko: do zobaczenia w Boże Narodzenie.", "rodzina")
v = ["Grazie mille per l'aiuto.", "Grazie dell'aiuto.", "Grazie per il tuo aiuto.", "Grazie del tuo aiuto.",
     "Grazie mille dell'aiuto.", "Grazie mille per il tuo aiuto.", "Grazie tante per l'aiuto.",
     "Grazie per tutto l'aiuto.", "Ti ringrazio per l'aiuto.", "Grazie per l'aiuto con il trasloco."]
it("PS", T, "Koleżanka pomogła ci w przeprowadzce. Podziękuj jej za pomoc.\n(grazie / aiuto)",
   "Grazie per l'aiuto.",
   "Dziękujesz za coś → *grazie per l'aiuto* (albo *grazie dell'aiuto*).",
   "Po polsku „dziękuję za pomoc”. Czy polskie „za” daje tu *a*?",
   "Dziękuję za pomoc.", "dom", variants=v,
   l1="Po polsku „dziękuję za”, po włosku *grazie per*.")
v = ["Grazie a Marco il progetto è pronto.", "È pronto grazie a Marco.", "Il progetto è pronto in tempo grazie a Marco.",
     "Grazie a Marco il progetto è pronto in tempo.", "È tutto pronto grazie a Marco.",
     "Il progetto è pronto, grazie a Marco.", "Il progetto è già pronto grazie a Marco.",
     "Il progetto è pronto solo grazie a Marco."]
it("PS", T, "Szef chwali projekt oddany na czas. Powiedz, że to dzięki Marcowi.\n(progetto / pronto / Marco)",
   "Il progetto è pronto grazie a Marco.",
   "„Dzięki Marcowi” → *grazie a Marco*. *Grazie per* stoi przed rzeczą, za którą dziękujesz.",
   "Po polsku „dzięki Marcowi” to celownik. Czy to podziękowanie za coś?",
   "Projekt jest gotowy dzięki Marcowi.", "praca", variants=v,
   l1="Po polsku „dzięki Marcowi” (celownik) → *grazie a Marco*.")
it("CT", T, "Grazie ___ l'aiuto, Marco, sei un vero amico.\nGrazie ___ Marco ho finito il trasloco in un giorno.", "per | a",
   "Pierwsze: dziękujesz za pomoc → *grazie per l'aiuto*. Drugie: „dzięki Marcowi” → *grazie a Marco*.",
   "Co stoi po luce: rzecz, za którą dziękujesz, czy osoba?",
   "Dziękuję za pomoc, Marco, jesteś prawdziwym przyjacielem. / Dzięki Marcowi skończyłem przeprowadzkę w jeden dzień.",
   "dom")

# ---------------- per.opin ----------------
T = "per.opin"
it("GF", T, "Stasera dormi ___ me? Il divano è comodo.", "da",
   "Nocujesz w czyimś domu → *dormi da me*. *Per me* znaczyłoby „dla mnie” albo „moim zdaniem”.",
   "Gdzie ta osoba spędzi noc?",
   "Śpisz dziś u mnie? Kanapa jest wygodna.", "dom",
   l1="Po polsku „u mnie” → *da me*.")
it("MC", T, "___ me questo ristorante è troppo caro: andiamo in pizzeria.", "Per",
   "To twoja ocena → *per me*, czyli „moim zdaniem”. Można też *secondo me*.",
   "Ta restauracja jest u ciebie czy to twoja ocena?",
   "Moim zdaniem ta restauracja jest za droga: chodźmy do pizzerii.", "jedzenie", options=["Per", "Da", "Con"],
   l1="Po polsku „dla mnie (to za drogo)” → *per me*.")
SF(T, "Per me piace molto questo film, ma a Luca no.", "A me piace molto questo film, ma a Luca no.",
   "*Piacere* łączy się z *a*: *a me piace*. *Per me* to „moim zdaniem” i nie stoi przy *piacere*.",
   "Spójrz na drugą część zdania: *a Luca no*.",
   "Mnie ten film bardzo się podoba, ale Luce nie.", "kultura",
   variants=["Mi piace molto questo film, ma a Luca no."],
   l1="Po polsku „dla mnie ten film jest świetny”, ale z *piacere* mówisz *a me piace*.")
SF(T, "Per me Giulia ha ragione: il progetto costa troppo.", None,
   "*Per me* znaczy „moim zdaniem”, tak jak *secondo me*. Zdanie jest poprawne.",
   "Czy ktoś tu coś dostaje?",
   "Moim zdaniem Giulia ma rację: projekt kosztuje za dużo.", "praca")
v = ["Secondo me la commedia è migliore.", "Per me è migliore la commedia.", "Secondo me è migliore la commedia.",
     "La commedia per me è migliore.", "La commedia secondo me è migliore.", "Per me la commedia è meglio.",
     "Secondo me la commedia è meglio.", "Per me la commedia è migliore, guardiamo quella.",
     "Per me la commedia è migliore di questo film.", "Secondo me la commedia è migliore, guardiamo quella."]
it("PS", T, "Znajomi wybierają film na wieczór. Powiedz, że twoim zdaniem komedia jest lepsza.\n(commedia / migliore)",
   "Per me la commedia è migliore.",
   "Opinię podajesz przez *per me* albo *secondo me*: *per me la commedia è migliore*.",
   "Po polsku „moim zdaniem” nie ma przyimka. Jak to powiesz po włosku?",
   "Moim zdaniem komedia jest lepsza.", "kultura", variants=v,
   l1="Po polsku „moim zdaniem”, po włosku *per me* albo *secondo me*.")
it("CT", T, "___ me questo caffè è troppo forte, non lo bevo.\nHo fatto il caffè: vieni ___ me?", "Per | da",
   "Pierwsze: twoja ocena → *per me*. Drugie: przychodzisz do czyjegoś domu → *vieni da me*.",
   "W którym zdaniu ktoś idzie do czyjegoś domu?",
   "Dla mnie ta kawa jest za mocna, nie wypiję jej. / Zrobiłem kawę: przyjdziesz do mnie?", "jedzenie",
   variants=["Secondo | da"])

# ---------------- per.chan ----------------
T = "per.chan"
it("GF", T, "Non ho la stampante: mi mandi il contratto ___ email?", "per",
   "Sposób wysłania → *per email* (albo *via email*). Polskie „mailem” nie daje tu *con*.",
   "Po polsku „mailem”. Jak po włosku wysyłasz coś mailem, bez rodzajnika?",
   "Nie mam drukarki: wyślesz mi umowę mailem?", "biuro", variants=["via"],
   l1="Po polsku narzędnik „mailem”, po włosku *per email*.")
it("MC", T, "Oggi vado in ufficio ___ autobus perché piove.", "in",
   "Pojazd bez rodzajnika bierze *in*: *in autobus*. *Per* stoi przy kanale kontaktu: *per telefono*.",
   "Czy przed *autobus* stoi rodzajnik? Jedziesz nim czy się przez niego kontaktujesz?",
   "Dziś jadę do biura autobusem, bo pada.", "miasto", options=["in", "per", "con"])
it("MC", T, "Ho prenotato il tavolo ___ telefono, perché il sito non funziona.", "per",
   "Kanał kontaktu bierze *per*: *per telefono*, *per email*, *per posta*.",
   "Telefon jest tu przedmiotem w ręku czy drogą kontaktu z restauracją?",
   "Zarezerwowałem stolik przez telefon, bo strona nie działa.", "jedzenie", options=["per", "con", "in"],
   l1="Po polsku „telefonicznie” albo „przez telefon” → *per telefono*.")
it("MC", T, "Domani telefono ___ Marta e le chiedo il suo nuovo indirizzo.", "a",
   "*Telefonare* łączy się z *a*: *telefono a Marta*. *Per telefono* to sposób kontaktu.",
   "Po luce stoi osoba, a nie *telefono*.",
   "Jutro zadzwonię do Marty i zapytam ją o nowy adres.", "rodzina", options=["a", "per", "Ø"],
   l1="Po polsku „zadzwonię do Marty” → *telefono a Marta*.")
SF(T, "Stasera ti mando i biglietti con email.", "Stasera ti mando i biglietti per email.",
   "Kanał kontaktu bez rodzajnika bierze *per*: *per email*. *Con* wymagałoby rodzajnika: *con un'email*.",
   "Po polsku „mailem”. Czy przed *email* stoi rodzajnik?",
   "Dziś wieczorem wyślę ci bilety mailem.", "podróże",
   variants=["Stasera ti mando i biglietti via email.", "Stasera ti mando i biglietti per e-mail.",
             "Stasera ti mando i biglietti via e-mail.", "Stasera ti mando i biglietti con un'email."],
   l1="Polski narzędnik „mailem” kusi, żeby dać *con*.")
SF(T, "Ho mandato i documenti per posta, ma non sono ancora arrivati.", None,
   "Sposób wysłania → *per posta*. Zdanie jest poprawne.",
   "Po polsku „pocztą”. Jak ten narzędnik wygląda po włosku?",
   "Wysłałem dokumenty pocztą, ale jeszcze nie doszły.", "biuro")
v = []
for pr in ("Le", "Ti"):
    for verb in ("mando", "manderò", "invio"):
        for p in ("per", "via"):
            for e in ("email", "e-mail"):
                v.append(f"{pr} {verb} la fattura {p} {e}.")
                v.append(f"{pr} {verb} per{'' if p == 'per' else ''} la fattura {p} {e}.".replace(f" per la fattura", " la fattura") if False else f"{pr} {verb} {p} {e} la fattura.")
        v.append(f"{pr} {verb} la fattura con un'email.")
v += ["Mando la fattura per email.", "Va bene, le mando la fattura per email.", "Certo, le mando la fattura per email."]
it("PS", T, "Klientka prosi o fakturę. Powiedz jej, że wyślesz ją mailem.\n(mandare / fattura / email)",
   "Le mando la fattura per email.",
   "Kanał kontaktu bez rodzajnika → *per email* (albo *via email*).",
   "Po polsku „mailem”. Czy możesz dać *con* bez rodzajnika?",
   "Wyślę Pani fakturę mailem.", "biuro", variants=uniq(v, "Le mando la fattura per email."))
v = ["Stasera parliamo per telefono.", "Ne parliamo per telefono stasera.", "Stasera ne parliamo per telefono.",
     "Parliamo stasera per telefono.", "Parliamo al telefono stasera.", "Stasera parliamo al telefono.",
     "Possiamo parlare per telefono stasera?", "Stasera possiamo parlare per telefono?",
     "Parliamo per telefono stasera?", "Stasera parliamo per telefono?", "Ne parliamo stasera per telefono."]
it("PS", T, "Nie masz teraz czasu na spotkanie. Zaproponuj koledze rozmowę przez telefon wieczorem.\n(parlare / telefono / stasera)",
   "Parliamo per telefono stasera.",
   "Rozmowa „przez telefon” → *parlare per telefono* (albo *al telefono*).",
   "Telefon jest tu drogą rozmowy. Jak mówisz *przez* przy kanale kontaktu?",
   "Porozmawiajmy dziś wieczorem przez telefon.", "praca", variants=v)
it("CT", T, "Domani ti mando i documenti ___ posta.\nDomani ti porto i documenti ___ macchina.", "per | in",
   "Wysyłasz pocztą → *per posta*. Przywozisz samochodem → *in macchina*.",
   "Porównaj czasowniki: *mandare* i *portare*.",
   "Jutro wyślę ci dokumenty pocztą. / Jutro przywiozę ci dokumenty samochodem.", "biuro")

# ---------------- per.cent ----------------
T = "per.cent"
it("GF", T, "In questo negozio fanno il venti per cento ___ sconto su tutto.", "di",
   "Po procencie rzecz, której dotyczy, bierze *di*: *il venti per cento di sconto*.",
   "Po polsku „dwadzieścia procent zniżki”, bez przyimka. Co łączy dwa rzeczowniki po włosku?",
   "W tym sklepie dają dwadzieścia procent zniżki na wszystko.", "zakupy",
   l1="Po polsku dopełniacz „zniżki” bez przyimka → *di sconto*.")
it("MC", T, "Tre studenti ___ dieci parlano bene l'inglese.", "su",
   "„Trzech na dziesięciu” to stosunek → *tre su dieci*. *Per* stoi tylko w *per cento*.",
   "Po luce stoi *dieci*, nie *cento*.",
   "Trzech studentów na dziesięciu dobrze mówi po angielsku.", "szkoła", options=["su", "per", "di"],
   l1="Po polsku „trzech na dziesięciu” → *tre su dieci*.")
it("MC", T, "Con questa offerta il biglietto costa il trenta ___ cento in meno.", "per",
   "Procent to zawsze *per cento*: *il trenta per cento in meno*.",
   "Po luce stoi *cento*.",
   "Z tą ofertą bilet kosztuje o trzydzieści procent mniej.", "zakupy", options=["per", "su", "di"])
SF(T, "Questa settimana c'è il trenta per cento sconto su tutte le scarpe.",
   "Questa settimana c'è il trenta per cento di sconto su tutte le scarpe.",
   "Po procencie rzecz bierze *di*: *il trenta per cento di sconto*.",
   "Sprawdź, co łączy *cento* i *sconto*.",
   "W tym tygodniu jest trzydzieści procent zniżki na wszystkie buty.", "zakupy",
   l1="Po polsku „procent zniżki” bez przyimka, po włosku *per cento di sconto*.")
SF(T, "Tre ragazzi su dieci vanno a scuola in autobus.", None,
   "„Trzech na dziesięciu” → *tre su dieci*. Zdanie jest poprawne.",
   "Po *su* stoi *dieci*, nie *cento*.",
   "Trzech chłopców na dziesięciu jeździ do szkoły autobusem.", "szkoła")
v = ["Oggi c'è uno sconto del venti per cento.", "Oggi fanno il venti per cento di sconto.",
     "C'è il venti per cento di sconto oggi.", "Oggi c'è il 20 per cento di sconto.",
     "Oggi c'è il venti percento di sconto.", "Oggi c'è il 20% di sconto.", "Oggi fanno uno sconto del venti per cento.",
     "Sì, oggi c'è il venti per cento di sconto.", "Oggi c'è il venti per cento di sconto su tutto.",
     "Oggi c'è uno sconto del 20 per cento.", "Oggi c'è uno sconto del 20%."]
it("PS", T, "Kolega pyta, czy w tym sklepie są dziś promocje. Powiedz, że dziś jest dwadzieścia procent zniżki.\n(oggi / sconto / venti)",
   "Oggi c'è il venti per cento di sconto.",
   "Procent → *il venti per cento*, a rzecz po nim → *di sconto*.",
   "Ile przyimków potrzebujesz między *venti* i *sconto*?",
   "Dziś jest dwadzieścia procent zniżki.", "zakupy", variants=v,
   l1="Po polsku „procent zniżki” bez przyimków, po włosku *per cento di sconto*.")
v = ["Sei su dieci clienti sono contenti.", "Sei clienti su dieci sono contenti del servizio.",
     "Il sessanta per cento dei clienti è contento.", "Il sessanta per cento dei clienti sono contenti.",
     "Il 60 per cento dei clienti è contento.", "Il 60% dei clienti è contento.",
     "Sei clienti su dieci sono contenti.".replace("contenti.", "contenti, quattro no.")]
it("PS", T, "Na zebraniu podajesz wynik ankiety: sześciu klientów na dziesięciu jest zadowolonych.\n(clienti / contenti / sei / dieci)",
   "Sei clienti su dieci sono contenti.",
   "„Sześciu na dziesięciu” → *sei su dieci*. W procentach byłoby *il sessanta per cento*.",
   "Po polsku „na dziesięciu”. Czy to procent?",
   "Sześciu klientów na dziesięciu jest zadowolonych.", "praca", variants=v,
   l1="Po polsku „sześciu na dziesięciu” → *sei su dieci*.")
it("CT", T, "Con la carta ho pagato il trenta ___ cento in meno.\nNel test ho sbagliato tre domande ___ dieci.", "per | su",
   "Pierwsze to procent → *il trenta per cento*. Drugie to stosunek → *tre su dieci*.",
   "Porównaj słowa po lukach: *cento* i *dieci*.",
   "Kartą zapłaciłem o trzydzieści procent mniej. / W teście pomyliłem się w trzech pytaniach na dziesięć.", "zakupy")

# ---------------- q.per ----------------
T = "q.per"
it("GF", T, "___ quanto tempo abiti a Milano? – Da due anni, e mi piace molto.", "Da",
   "Mieszkasz tam nadal (*abiti*) → *Da quanto tempo?*. *Per quanto tempo?* pyta o okres skończony albo planowany.",
   "Spójrz na czas czasownika i na odpowiedź.",
   "Od jak dawna mieszkasz w Mediolanie? – Od dwóch lat i bardzo mi się podoba.", "miasto",
   l1="Polskie „jak długo” nie ma przyimka. Po włosku liczy się, czy coś trwa nadal.")
it("MC", T, "___ chi scrivi? – A mia sorella, vive in Canada.", "A",
   "*Scrivere* łączy się z *a*, więc pytasz *A chi scrivi?*.",
   "Spójrz na odpowiedź.",
   "Do kogo piszesz? – Do mojej siostry, mieszka w Kanadzie.", "rodzina", options=["A", "Per", "Da"],
   l1="Po polsku „do kogo piszesz?” → *A chi scrivi?*")
it("MC", T, "___ quanto tempo sei rimasto a Parigi? – Una settimana, poi sono tornato.", "Per",
   "Pobyt się skończył → *Per quanto tempo sei rimasto?*. *Da quanto tempo* pyta o coś, co trwa.",
   "Czy ten pobyt w Paryżu jeszcze trwa?",
   "Jak długo byłeś w Paryżu? – Tydzień, potem wróciłem.", "podróże", options=["Per", "Da", "In"])
it("MC", T, "___ chi sono questi fiori? – Per mia madre, oggi è il suo compleanno.", "Per",
   "Pytasz o odbiorcę → *Per chi sono?*. *Di chi sono?* pyta, czyje coś jest.",
   "Spójrz na odpowiedź.",
   "Dla kogo są te kwiaty? – Dla mojej mamy, dziś są jej urodziny.", "rodzina", options=["Per", "Di", "A"])
SF(T, "Per quanto tempo studi italiano? – Da tre anni, con un'insegnante di Roma.",
   "Da quanto tempo studi italiano? – Da tre anni, con un'insegnante di Roma.",
   "Nauka trwa nadal (*studi*) → *Da quanto tempo?*.",
   "Spójrz na odpowiedź i na czas czasownika.",
   "Od jak dawna uczysz się włoskiego? – Od trzech lat, z nauczycielką z Rzymu.", "szkoła",
   l1="Polskie „jak długo” kusi, żeby dać *per*, ale przy czynności, która trwa, jest *da*.")
SF(T, "A chi hai dato le chiavi? A Marco?", None,
   "*Dare* łączy się z *a*, więc pytasz *A chi?*. Zdanie jest poprawne.",
   "Jaki przyimek łączy się z *dare*?",
   "Komu dałeś klucze? Marcowi?", "dom",
   l1="Po polsku „komu?” bez przyimka, po włosku *a chi?*.")
v = ["Quanto tempo resti a Lisbona?", "Per quanto tempo rimani a Lisbona?", "Quanto tempo rimani a Lisbona?",
     "Per quanto tempo starai a Lisbona?", "Per quanto tempo resterai a Lisbona?", "Quanto tempo resterai a Lisbona?",
     "Quanto tempo stai a Lisbona?", "Per quanto tempo stai a Lisbona?", "E per quanto tempo resti a Lisbona?",
     "Per quanto tempo rimarrai a Lisbona?", "Quanto tempo rimarrai a Lisbona?", "A Lisbona per quanto tempo resti?",
     "Per quanto resti a Lisbona?"]
it("PS", T, "Znajomy mówi, że jedzie do Lizbony. Zapytaj, na jak długo tam zostanie.\n(restare / Lisbona)",
   "Per quanto tempo resti a Lisbona?",
   "Planowany pobyt → *Per quanto tempo resti?* (można też bez *per*). *Da quanto tempo* pyta o coś, co już trwa.",
   "Pobyt dopiero się zacznie. Czy pytasz o coś, co już trwa?",
   "Na jak długo zostajesz w Lizbonie?", "podróże", variants=v,
   l1="Po polsku „na jak długo?”: *na* nie daje tu *su*, tylko *per*.")
v = ["Questa torta per chi è?", "Mamma, per chi è questa torta?", "Per chi è la torta?", "Per chi hai fatto questa torta?",
     "Mamma, questa torta per chi è?", "Per chi è questa torta, mamma?", "Per chi è questa torta?".replace("?", ", mamma?") ]
it("PS", T, "Na stole w kuchni stoi tort. Zapytaj mamę, dla kogo jest.\n(torta / questa)",
   "Per chi è questa torta?",
   "Pytasz o odbiorcę → *Per chi è?*. Przyimek stoi na początku pytania.",
   "Po polsku „dla kogo”. Gdzie po włosku stoi przyimek w pytaniu?",
   "Dla kogo jest ten tort?", "jedzenie", variants=uniq(v, "Per chi è questa torta?"))

import re
for x in items:
    x["expl"] = re.sub(r":\s+(?=[*A-ZĄĆĘŁŃÓŚŹŻ„])", " → ", x["expl"])
for n, x in enumerate(items, 1):
    x["id"] = f"L07-{n:03d}"
out = os.path.join("banks", "grammar", "L07.jsonl")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for x in items:
        f.write(json.dumps(x, ensure_ascii=False) + "\n")
from collections import Counter
print(len(items), Counter(x["type"] for x in items))
