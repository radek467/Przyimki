# -*- coding: utf-8 -*-
import json
from collections import Counter
OUT = r"C:\Radek\Języki\Włoski\Przyimki\_build\banks"

CONJ = {
 "innamorarsi": ("innamorarsi","mi innamoro","ti innamori","si innamora","ci innamoriamo","si innamorano"),
 "preoccuparsi": ("preoccuparsi","mi preoccupo","ti preoccupi","si preoccupa","ci preoccupiamo","si preoccupano"),
 "bisogno": ("avere bisogno","ho bisogno","hai bisogno","ha bisogno","abbiamo bisogno","hanno bisogno"),
 "paura": ("avere paura","ho paura","hai paura","ha paura","abbiamo paura","hanno paura"),
 "voglia": ("avere voglia","ho voglia","hai voglia","ha voglia","abbiamo voglia","hanno voglia"),
 "vivere": ("vivere","vivo","vivi","vive","viviamo","vivono"),
 "soffrire": ("soffrire","soffro","soffri","soffre","soffriamo","soffrono"),
 "ridere": ("ridere","rido","ridi","ride","ridiamo","ridono"),
 "meno": ("fare a meno","faccio a meno","fai a meno","fa a meno","facciamo a meno","fanno a meno"),
}
def fm(k, extra=()):
    return [x + " di" for x in CONJ[k]] + list(extra)
def pcv(k, tails, answer, extra=()):
    out = []
    for c in CONJ[k]:
        for t in tails:
            s = c + " " + t
            if s != answer and s not in out:
                out.append(s)
    for s in extra:
        if s != answer and s not in out:
            out.append(s)
    return out

items = []
def add(**kw):
    d = dict(id="", type=kw["type"], target=kw["target"], prompt=kw["prompt"], answer=kw["answer"],
             variants=kw.get("variants", []), options=kw.get("options"), ok=None, expl=kw.get("expl", ""),
             hint=kw.get("hint", ""), mode=kw["mode"], confusion_set=kw["cs"], l1_contrast="",
             theme=kw["theme"], gloss=kw.get("gloss", {}), unlock=kw.get("unlock", "ic"))
    if kw["type"] == "IC":
        d["unlock"] = ""
        d.update(it=kw["it"], pl=kw["pl"], ex=kw["ex"], congruent=kw["cong"], contrast=kw["contrast"], forms=kw["forms"])
    else:
        d["tr"] = kw["tr"]
    items.append(d)

def IC(t, cs, it, pl, ex, cong, contrast, fo, theme):
    add(type="IC", target=t, prompt=it, answer=it, mode="none", cs=[cs], it=it, pl=pl,
        ex={"it": ex[0], "pl": ex[1]}, cong=cong, contrast=contrast, forms=fo, theme=theme)
def PI(t, cs, prompt, answer, options, expl, hint, theme, tr):
    add(type="PI", target=t, cs=[cs], prompt=prompt, answer=answer, options=options, expl=expl, hint=hint, mode="comp", theme=theme, tr=tr)
def PC(t, cs, prompt, answer, variants, expl, theme, tr):
    add(type="PC", target=t, cs=[cs], prompt=prompt, answer=answer, variants=variants, expl=expl, hint="", mode="prod", theme=theme, tr=tr)
def GF(t, cs, prompt, answer, variants, expl, hint, theme, tr):
    add(type="GF", target=t, cs=[cs], prompt=prompt, answer=answer, variants=variants, expl=expl, hint=hint, mode="prod", theme=theme, tr=tr)
def PF(t, cs, prompt, answer, variants, expl, theme, tr):
    add(type="PF", target=t, cs=[cs], prompt=prompt, answer=answer, variants=variants, expl=expl, hint="", mode="prod", theme=theme, tr=tr)
def FX(t, cs, prompt, answer, variants, expl, hint, theme, tr):
    add(type="FX", target=t, cs=[cs], prompt=prompt, answer=answer, variants=variants, expl=expl, hint=hint, mode="prod", theme=theme, tr=tr, unlock="learned")

F, N, S = "di#feeling", "di#need", "di#state"

# ---------- innamorarsi
t = "v.innamorarsi"
IC(t, F, "innamorarsi di qualcuno / qualcosa", "zakochać się w (kimś, czymś)",
   ("Dopo il primo viaggio Luca si è innamorato di Roma.", "Po pierwszej podróży Luca zakochał się w Rzymie."), "n",
   "Po polsku „zakochać się w kimś” (w + miejscownik), po włosku *innamorarsi di qualcuno*. Nie ma tu *in*.",
   fm("innamorarsi", ["si è innamorato di", "si è innamorata di", "è innamorato di", "è innamorata di", "sono innamorati di", "innamorato di", "innamorata di"]), "czas wolny")
PI(t, F, "Dopo una settimana a Lisbona Paolo ___ quella città e non vuole più tornare a casa.", "si è innamorato di",
   ["si è innamorato di", "ha paura di", "si preoccupa di"], "Pokochał miasto i nie chce wracać → *innamorarsi di*: *si è innamorato di Lisbona*.",
   "Jak Paolo mówi o powrocie do domu?", "podróże", "Po tygodniu w Lizbonie Paolo zakochał się w tym mieście i nie chce wracać do domu.")
PI(t, F, "Quando Marta parla del nuovo collega, le brillano gli occhi: è chiaro che ___ lui.", "si è innamorata di",
   ["si è innamorata di", "ride di", "ha bisogno di"], "Błyszczące oczy, więc uczucie → *innamorarsi di*: *si è innamorata di lui*.",
   "Co zdradzają oczy Marty?", "praca", "Gdy Marta mówi o nowym koledze, błyszczą jej oczy: widać, że się w nim zakochała.")
PC(t, F, "zakochać się w (Marii)", "innamorarsi di Maria",
   pcv("innamorarsi", ["di Maria"], "innamorarsi di Maria"),
   "Zakochać się w kimś → *innamorarsi di*: *innamorarsi di Maria*.", "rodzina", "zakochać się w Marii")
GF(t, F, "Tommaso ha visto la casa in collina e ___ quel giardino pieno di limoni.", "si è innamorato di",
   ["s'è innamorato di", "si innamorò di", "si innamora di"],
   "Zakochanie w czymś → *innamorarsi di*: *si è innamorato di quel giardino*.", "Porównaj czas w obu częściach zdania.", "dom",
   "Tommaso zobaczył dom na wzgórzu i zakochał się w tym ogrodzie pełnym cytryn.")
GF(t, F, "Elena è ___ un ragazzo di Napoli, ma non l'ha ancora detto a nessuno.", "innamorata di",
   [], "Przymiotnik też łączy się z *di*: *innamorata di un ragazzo*.", "Sprawdź rodzaj słowa *Elena* i to, co stoi przed luką.", "rodzina",
   "Elena jest zakochana w chłopaku z Neapolu, ale nikomu jeszcze o tym nie powiedziała.")
PF(t, F, "Koleżanka pyta, dlaczego Anna tak często mówi o Wenecji. Odpowiedz, że Anna zakochała się w tym mieście.", "Anna si è innamorata di Venezia.",
   ["Si è innamorata di Venezia.", "Anna è innamorata di Venezia.", "Anna si innamorò di Venezia.", "Anna si è innamorata di quella città.", "Si è innamorata di quella città.", "Anna è innamorata di quella città.", "Anna si è innamorata di questa città."],
   "Zakochać się w mieście → *innamorarsi di*: *si è innamorata di Venezia*.", "podróże", "Anna zakochała się w Wenecji.")
FX(t, F, "Pamiętaj: innamorarsi di qualcuno.\nGiulia si è innamorata in un musicista di strada.", "Giulia si è innamorata di un musicista di strada.",
   [], "Po polsku „w”, po włosku *di*: *si è innamorata di un musicista*.", "Przeczytaj pierwszą linię i porównaj ją z przyimkiem po *innamorata*.", "kultura",
   "Giulia zakochała się w ulicznym muzyku.")

# ---------- preoccuparsi
t = "v.preoccuparsi"
IC(t, F, "preoccuparsi di qualcosa / di + infinito", "martwić się o (coś, kogoś), przejmować się",
   ("Nonna si preoccupa sempre della salute dei nipoti.", "Babcia zawsze martwi się o zdrowie wnucząt."), "n",
   "Po polsku „martwić się o kogoś” (o + biernik), po włosku *preoccuparsi di qualcuno*. Można też *preoccuparsi per*, ale przed bezokolicznikiem tylko *di*.",
   fm("preoccuparsi", ["si è preoccupato di", "si è preoccupata di", "si sono preoccupati di"]), "rodzina")
PI(t, F, "I genitori ___ i voti del figlio, che sono peggiorati da settembre.", "si preoccupano di",
   ["si preoccupano di", "hanno voglia di", "ridono di"], "Gorsze oceny to powód do niepokoju → *preoccuparsi di*: *si preoccupano dei voti*.",
   "Jak wyglądają oceny od września?", "szkoła", "Rodzice martwią się ocenami syna, które pogorszyły się od września.")
PC(t, F, "martwić się o (zdrowie)", "preoccuparsi della salute",
   pcv("preoccuparsi", ["della salute", "per la salute"], "preoccuparsi della salute"),
   "Martwić się o coś → *preoccuparsi di*: *preoccuparsi della salute*.", "zdrowie", "martwić się o zdrowie")
GF(t, F, "Prima della cena Elisa ___ avere abbastanza sedie per tutti: le conta due volte.", "si preoccupa di",
   ["si preoccupa sempre di"], "Przed bezokolicznikiem tylko *di*: *si preoccupa di avere* sedie.", "Ile razy Elisa liczy krzesła?", "jedzenie",
   "Przed kolacją Elisa martwi się, czy będzie dość krzeseł dla wszystkich: liczy je dwa razy.")
GF(t, F, "Nonostante la pioggia Carla non ___ ritardo del treno: ha comunque tre ore libere.", "si preoccupa del",
   ["si preoccupa per il", "si preoccupa per un"], "*Di* + *il* → *del*: *si preoccupa del ritardo*.", "Czytaj razem *nonostante* i *tre ore libere*.", "podróże",
   "Mimo deszczu Carla nie przejmuje się opóźnieniem pociągu: i tak ma trzy wolne godziny.")
PF(t, F, "Kolega pyta, czy Luisa martwi się o ojca, który leży w szpitalu. Odpowiedz, że tak, bardzo.", "Sì, Luisa si preoccupa molto di suo padre.",
   ["Sì, si preoccupa molto di suo padre.", "Sì, Luisa si preoccupa molto per suo padre.", "Sì, si preoccupa molto per suo padre.", "Sì, Luisa si preoccupa molto del padre.", "Sì, si preoccupa molto del padre.", "Sì, Luisa si preoccupa molto per il padre.", "Sì, si preoccupa molto per il padre.", "Sì, Luisa si preoccupa tanto di suo padre.", "Sì, si preoccupa tanto di suo padre.", "Sì, Luisa si preoccupa tanto per suo padre.", "Sì, si preoccupa tanto per suo padre."],
   "Martwić się o kogoś → *preoccuparsi di*: *si preoccupa di suo padre*.", "zdrowie", "Tak, Luisa bardzo martwi się o swojego ojca.")
FX(t, F, "Pamiętaj: preoccuparsi di qualcuno.\nI genitori si preoccupano su Giulia perché esce sempre tardi.", "I genitori si preoccupano di Giulia perché esce sempre tardi.",
   ["I genitori si preoccupano per Giulia perché esce sempre tardi."], "Po polsku „o”, po włosku *di* (rzadziej *per*): *si preoccupano di Giulia*.", "Porównaj przyimek po *si preoccupano* z pierwszą linią.", "rodzina",
   "Rodzice martwią się o Giulię, bo zawsze wraca późno.")

# ---------- avere bisogno
t = "v.avere.bisogno"
IC(t, N, "avere bisogno di qualcosa / di + infinito", "potrzebować (czegoś)",
   ("Il bambino ha bisogno di un cappotto più caldo.", "Dziecko potrzebuje cieplejszego płaszcza."), "n",
   "Po polsku „potrzebuję pomocy” bez przyimka, po włosku *ho bisogno di aiuto*. Pominięcie *di* to częsty błąd.",
   fm("bisogno", ["avrei bisogno di", "avrebbe bisogno di"]), "dom")
PI(t, N, "Prima di partire per la montagna Anna ___ scarpe più comode: con quelle vecchie le fanno male i piedi.", "ha bisogno di",
   ["ha bisogno di", "ha voglia di", "ha paura di"], "Stare buty bolą, więc to konieczność → *avere bisogno di*: *ha bisogno di scarpe*.",
   "Dlaczego Anna odkłada stare buty?", "podróże", "Przed wyjazdem w góry Anna potrzebuje wygodniejszych butów: w starych bolą ją stopy.")
PC(t, N, "potrzebować (pomocy)", "avere bisogno di aiuto",
   pcv("bisogno", ["di aiuto", "dell'aiuto", "di un aiuto"], "avere bisogno di aiuto"),
   "Potrzebować czegoś → *avere bisogno di*: *avere bisogno di aiuto*.", "praca", "potrzebować pomocy")
GF(t, N, "Per finire la tesi Davide ___ tre mesi di tempo in più.", "ha bisogno di",
   ["avrebbe bisogno di"], "Potrzeba czasu → *avere bisogno di*: *ha bisogno di tre mesi*.", "Czym kończy się praca nad tezą, jeśli brakuje czasu?", "szkoła",
   "Żeby skończyć pracę dyplomową, Davide potrzebuje jeszcze trzech miesięcy.")
GF(t, N, "Se vuoi, passo io in farmacia. ___ qualcosa in particolare?", "hai bisogno di",
   ["Hai bisogno di", "Avresti bisogno di", "Avrai bisogno di"], "Pytasz o potrzebę rozmówcy → *avere bisogno di*: *hai bisogno di qualcosa?*", "Jaka jest osoba czasownika *vuoi*?", "zdrowie",
   "Jeśli chcesz, zajrzę do apteki. Potrzebujesz czegoś konkretnego?")
GF(t, N, "Dopo il turno di notte i medici ___ dormire almeno otto ore.", "hanno bisogno di",
   ["avrebbero bisogno di"], "Przed bezokolicznikiem tylko *di*: *hanno bisogno di dormire*.", "Zobacz, w jakiej liczbie stoi podmiot.", "zdrowie",
   "Po nocnej zmianie lekarze potrzebują spać co najmniej osiem godzin.")
PF(t, N, "Szef pyta, czego brakuje w biurze. Odpowiedz, że potrzebujecie nowych krzeseł.", "Abbiamo bisogno di sedie nuove.",
   ["Abbiamo bisogno di nuove sedie.", "Abbiamo bisogno di alcune sedie nuove.", "Abbiamo bisogno di alcune nuove sedie.", "Abbiamo bisogno di sedie nuove per l'ufficio.", "Abbiamo bisogno di nuove sedie per l'ufficio.", "Avremmo bisogno di sedie nuove.", "Avremmo bisogno di nuove sedie."],
   "Potrzebować czegoś → *avere bisogno di*: *abbiamo bisogno di sedie*.", "biuro", "Potrzebujemy nowych krzeseł.")
FX(t, N, "Pamiętaj: avere bisogno di qualcosa.\nNon so come fare: ho bisogno il tuo consiglio.", "Non so come fare: ho bisogno del tuo consiglio.",
   ["Non so come fare: ho bisogno di un tuo consiglio."], "Po polsku bez przyimka, po włosku *di* + *il* → *del*: *ho bisogno del tuo consiglio*.", "Sprawdź, co stoi między *bisogno* a *tuo*.", "praca",
   "Nie wiem, co zrobić: potrzebuję twojej rady.")

# ---------- avere paura
t = "v.avere.paura"
IC(t, F, "avere paura di qualcosa / di + infinito", "bać się (czegoś)",
   ("Sara ha paura del buio e dorme con la luce accesa.", "Sara boi się ciemności i śpi przy zapalonym świetle."), "n",
   "Po polsku „boję się psów” bez przyimka, po włosku *ho paura dei cani*. Gdy boisz się o kogoś, mówisz *ho paura per*: *ho paura per mio fratello*.",
   fm("paura"), "zdrowie")
PI(t, F, "Giacomo suona benissimo, ma prima di ogni concerto ___ sbagliare davanti a tutti.", "ha paura di",
   ["ha paura di", "ha voglia di", "ha bisogno di"], "Strach przed błędem na scenie → *avere paura di*: *ha paura di sbagliare*.",
   "Co czuje Giacomo przed koncertem, mimo że gra bardzo dobrze?", "kultura", "Giacomo gra znakomicie, ale przed każdym koncertem boi się pomylić przy wszystkich.")
PI(t, F, "Luisa ___ i ragni: appena ne vede uno, esce dalla stanza.", "ha paura di",
   ["ha paura di", "si preoccupa di", "ha bisogno di"], "Wychodzi z pokoju na widok pająka → *avere paura di*: *ha paura dei ragni*.",
   "Co robi Luisa, gdy zobaczy jednego?", "przyroda", "Luisa boi się pająków: gdy tylko zobaczy jednego, wychodzi z pokoju.")
PC(t, F, "bać się (psów)", "avere paura dei cani",
   pcv("paura", ["dei cani"], "avere paura dei cani"),
   "Bać się czegoś → *avere paura di*: *avere paura dei cani*.", "przyroda", "bać się psów")
GF(t, F, "Il bambino non vuole entrare in acqua perché ___ onde.", "ha paura delle",
   ["ha paura di quelle"], "*Di* + *le* → *delle*: *ha paura delle onde*.", "Zwróć uwagę na słowo, które stoi po luce.", "przyroda",
   "Chłopiec nie chce wejść do wody, bo boi się fal.")
GF(t, F, "Nonostante l'esperienza, Carlo ___ parlare in pubblico.", "ha paura di",
   ["ha ancora paura di", "ha sempre paura di"], "Przed bezokolicznikiem tylko *di*: *ha paura di parlare*.", "Co oznacza *nonostante* w tym zdaniu?", "praca",
   "Mimo doświadczenia Carlo boi się wystąpień publicznych.")
PF(t, F, "Koleżanka pyta, dlaczego Piotr nie podróżuje samolotem. Odpowiedz, że boi się latać.", "Ha paura di volare.",
   ["Piotr ha paura di volare.", "Ha paura di andare in aereo.", "Piotr ha paura di andare in aereo.", "Ha paura dell'aereo.", "Piotr ha paura dell'aereo.", "Ha paura di prendere l'aereo.", "Piotr ha paura di prendere l'aereo.", "Ha molta paura di volare.", "Piotr ha molta paura di volare."],
   "Bać się czegoś → *avere paura di*: *ha paura di volare*.", "podróże", "Boi się latać.")
FX(t, F, "Pamiętaj: avere paura di qualcosa.\nBruno ha paura i cani da quando uno l'ha morso.", "Bruno ha paura dei cani da quando uno l'ha morso.",
   ["Bruno ha paura dei cani da quando uno lo ha morso."], "Po polsku „boi się psów” bez przyimka, po włosku *di* + *i* → *dei*: *ha paura dei cani*.", "Przeczytaj, co stoi między *paura* a *cani*.", "przyroda",
   "Bruno boi się psów, od kiedy jeden go ugryzł.")

# ---------- avere voglia
t = "v.avere.voglia"
IC(t, N, "avere voglia di qualcosa / di + infinito", "mieć ochotę na (coś)",
   ("Dopo la passeggiata abbiamo voglia di un gelato.", "Po spacerze mamy ochotę na lody."), "n",
   "Po polsku „mam ochotę na lody” (na + biernik), po włosku *ho voglia di gelato*. Nie ma tu *su*, *per* ani *a*.",
   fm("voglia"), "jedzenie")
PI(t, N, "Dopo cena Giulia non ha fame, ma ___ un gelato alla crema: è solo una golosità.", "ha voglia di",
   ["ha voglia di", "ha bisogno di", "ha paura di"], "Niegłodna, tylko łakomstwo → *avere voglia di*: *ha voglia di un gelato*.",
   "Co zdanie mówi o głodzie Giulii?", "jedzenie", "Po kolacji Giulia nie jest głodna, ale ma ochotę na lody śmietankowe: to tylko łakomstwo.")
PC(t, N, "mieć ochotę na (pizzę)", "avere voglia di pizza",
   pcv("voglia", ["di pizza", "di una pizza"], "avere voglia di pizza"),
   "Mieć ochotę na coś → *avere voglia di*: *avere voglia di pizza*.", "jedzenie", "mieć ochotę na pizzę")
GF(t, N, "Dopo il lavoro Luca ___ un gelato alla stracciatella, anche se è novembre.", "ha voglia di",
   [], "Zachcianka na lody mimo zimna → *avere voglia di*: *ha voglia di un gelato*.", "Co mówi końcówka zdania o porze roku?", "jedzenie",
   "Po pracy Luca ma ochotę na lody stracciatella, chociaż jest listopad.")
GF(t, N, "Ieri sera nessuno ___ cucinare, così abbiamo ordinato sushi.", "aveva voglia di",
   ["ha avuto voglia di"], "Przed bezokolicznikiem *di*: *aveva voglia di cucinare*.", "Co zamówiono zamiast gotowania?", "jedzenie",
   "Wczoraj wieczorem nikt nie miał ochoty gotować, więc zamówiliśmy sushi.")
GF(t, N, "Sabato Paolo e Chiara ___ andare al mare, ma il tempo è brutto.", "hanno voglia di",
   ["avrebbero voglia di"], "Chcieliby, ale pogoda przeszkadza → *avere voglia di*: *hanno voglia di andare*.", "Czytaj razem pierwszą część i słowo *ma*.", "czas wolny",
   "W sobotę Paolo i Chiara mają ochotę pojechać nad morze, ale pogoda jest brzydka.")
PF(t, N, "Kolega proponuje wspólny wieczór. Odpowiedz, że masz ochotę pójść do kina.", "Ho voglia di andare al cinema.",
   ["Ho voglia di cinema.", "Ho voglia di un film.", "Ho voglia di vedere un film.", "Sì, ho voglia di andare al cinema.", "Sì, ho voglia di cinema.", "Ho molta voglia di andare al cinema.", "Ho voglia di andare al cinema stasera."],
   "Mieć ochotę na coś → *avere voglia di*: *ho voglia di andare al cinema*.", "kultura", "Mam ochotę pójść do kina.")
FX(t, N, "Pamiętaj: avere voglia di qualcosa.\nDopo la lezione Tommaso ha voglia su un caffè.", "Dopo la lezione Tommaso ha voglia di un caffè.",
   [], "Po polsku „na”, po włosku *di*: *ha voglia di un caffè*.", "Porównaj przyimek po *voglia* z pierwszą linią.", "szkoła",
   "Po lekcji Tommaso ma ochotę na kawę.")

# ---------- vivere di
t = "v.vivere.di"
IC(t, S, "vivere di qualcosa", "żyć z (czegoś), utrzymywać się z",
   ("Quel pittore vive della vendita dei suoi quadri.", "Ten malarz żyje ze sprzedaży swoich obrazów."), "p",
   "Po polsku „żyć z czegoś”, po włosku zwykle *vivere di*. Gdy podajesz kwotę, mów *con*: *vive con mille euro al mese*.",
   fm("vivere"), "praca")
PI(t, S, "Da due anni Franco non lavora più e ___ solo risparmi e una piccola pensione.", "vive di",
   ["vive di", "soffre di", "ride di"], "Nie pracuje, więc utrzymuje się z oszczędności → *vivere di*: *vive di risparmi*.",
   "Co mówi zdanie o pracy Franca?", "praca", "Od dwóch lat Franco już nie pracuje i żyje tylko z oszczędności i niewielkiej emerytury.")
PC(t, S, "żyć z (muzyki)", "vivere di musica",
   pcv("vivere", ["di musica", "della musica"], "vivere di musica"),
   "Źródło utrzymania → *vivere di*: *vivere di musica*.", "kultura", "żyć z muzyki")
GF(t, S, "Marta è una fotografa e ___ matrimoni e feste di compleanno.", "vive di",
   ["vive solo di"], "Źródło utrzymania → *vivere di*: *vive di matrimoni*.", "Co Marta robi zawodowo?", "praca",
   "Marta jest fotografką i żyje ze ślubów i urodzin.")
GF(t, S, "I nonni non hanno molto: ___ pensione e di quello che cresce nell'orto.", "vivono di",
   [], "Z czego żyją → *vivere di*: *vivono di pensione*.", "Słowo *e* łączy dwa źródła utrzymania.", "rodzina",
   "Dziadkowie nie mają dużo: żyją z emerytury i z tego, co rośnie w ogródku.")
GF(t, S, "Paolo ___ 900 euro al mese: sono pochi, ma si organizza bene.", "vive con",
   ["vive di"], "Przy kwocie zwykle *con*: *vive con 900 euro*.", "Co Paolo ma do dyspozycji co miesiąc?", "biuro",
   "Paolo żyje za 900 euro miesięcznie: to mało, ale dobrze się organizuje.")
PF(t, S, "Kolega pyta, z czego utrzymuje się Elena, która nie ma etatu. Odpowiedz, że z tłumaczeń.", "Elena vive di traduzioni.",
   ["Vive di traduzioni.", "Elena vive delle traduzioni.", "Vive delle traduzioni.", "Elena vive di lavori di traduzione.", "Vive di lavori di traduzione."],
   "Źródło utrzymania → *vivere di*: *vive di traduzioni*.", "praca", "Elena żyje z tłumaczeń.")
FX(t, S, "Pamiętaj: vivere di qualcosa.\nIl pittore vive con i quadri che vende ai turisti.", "Il pittore vive dei quadri che vende ai turisti.",
   ["Il pittore vive di quadri che vende ai turisti."], "Po polsku „z”, po włosku źródło utrzymania to *di*: *vive dei quadri*.", "Czyje są obrazy w drugiej części zdania?", "kultura",
   "Malarz żyje z obrazów, które sprzedaje turystom.")

# ---------- soffrire
t = "v.soffrire"
IC(t, S, "soffrire di qualcosa", "cierpieć na (chorobę, stały kłopot)",
   ("La zia di Paolo soffre di mal di schiena da anni.", "Ciocia Paola cierpi na ból pleców od lat."), "n",
   "Po polsku „cierpieć na” (na + biernik), po włosku *soffrire di*. *Soffrire per* podaje przyczynę cierpienia, np. *soffrire per amore*.",
   fm("soffrire", ["soffriva di", "ha sofferto di"]), "zdrowie")
PI(t, S, "Dopo ogni cena pesante Luca ___ mal di stomaco e prende sempre una tisana.", "soffre di",
   ["soffre di", "ha paura di", "si preoccupa di"], "Powtarzający się ból po jedzeniu → *soffrire di*: *soffre di mal di stomaco*.",
   "Co Luca robi po każdej ciężkiej kolacji?", "zdrowie", "Po każdej ciężkiej kolacji Luca cierpi na ból brzucha i zawsze pije napar ziołowy.")
PC(t, S, "cierpieć na (alergię)", "soffrire di allergia",
   pcv("soffrire", ["di allergia", "di un'allergia"], "soffrire di allergia"),
   "Choroba lub stały kłopot → *soffrire di*: *soffrire di allergia*.", "zdrowie", "cierpieć na alergię")
GF(t, S, "Il nonno ___ asma da giovane, ma oggi respira meglio.", "soffriva di",
   ["ha sofferto di", "soffrì di"], "Choroba z przeszłości → *soffrire di*: *soffriva di asma*.", "Wyrażenie *da giovane* wskazuje czas.", "zdrowie",
   "Dziadek w młodości cierpiał na astmę, ale dziś oddycha lepiej.")
GF(t, S, "Molti turisti ___ mal di mare sul traghetto per la Sardegna.", "soffrono di",
   [], "Dolegliwość podczas podróży → *soffrire di*: *soffrono di mal di mare*.", "Spójrz na to, czym podróżują turyści.", "podróże",
   "Wielu turystów cierpi na chorobę morską na promie na Sardynię.")
GF(t, S, "Elisa ___ insonnia da quando ha cambiato lavoro.", "soffre di",
   [], "Stały kłopot ze zdrowiem → *soffrire di*: *soffre di insonnia*.", "Co zmieniło się w życiu Elisy?", "praca",
   "Elisa cierpi na bezsenność, odkąd zmieniła pracę.")
PF(t, S, "Lekarz pyta, czy ktoś w rodzinie Marka ma bóle głowy. Odpowiedz, że jego siostra często na nie cierpi.", "Sua sorella soffre di mal di testa.",
   ["La sorella di Marco soffre di mal di testa.", "Sua sorella soffre spesso di mal di testa.", "La sorella di Marco soffre spesso di mal di testa.", "Sua sorella soffre di forti mal di testa.", "La sorella di Marco soffre di forti mal di testa."],
   "Powtarzająca się dolegliwość → *soffrire di*: *soffre di mal di testa*.", "zdrowie", "Jego siostra cierpi na bóle głowy.")
FX(t, S, "Pamiętaj: soffrire di qualcosa.\nIl nonno di Elena soffre su mal di schiena da molti anni.", "Il nonno di Elena soffre di mal di schiena da molti anni.",
   [], "Po polsku „na”, po włosku *di*: *soffre di mal di schiena*.", "Przyjrzyj się przyimkowi przed *mal di schiena*.", "zdrowie",
   "Dziadek Eleny cierpi na ból pleców od wielu lat.")

# ---------- ridere
t = "v.ridere"
IC(t, F, "ridere di qualcuno / qualcosa", "śmiać się z (kogoś, czegoś)",
   ("I bambini ridono del clown con il naso rosso.", "Dzieci śmieją się z klauna z czerwonym nosem."), "n",
   "Po polsku „śmiać się z kogoś” (z + dopełniacz), po włosku *ridere di qualcuno*. *Ridere con qualcuno* znaczy „śmiać się razem z kimś”.",
   fm("ridere", ["ha riso di", "hanno riso di", "ridevano di"]), "czas wolny")
PI(t, F, "Al compleanno tutti ___ Marco, che ha raccontato la barzelletta dimenticando il finale.", "ridono di",
   ["ridono di", "si preoccupano di", "hanno paura di"], "Żart bez puenty to powód do kpin → *ridere di*: *ridono di Marco*.",
   "Co stało się z żartem Marca?", "czas wolny", "Na urodzinach wszyscy śmieją się z Marca, który opowiedział dowcip i zapomniał puenty.")
PC(t, F, "śmiać się z (kolegi)", "ridere del collega",
   pcv("ridere", ["del collega", "di un collega"], "ridere del collega"),
   "Śmiać się z kogoś → *ridere di*: *ridere del collega*.", "praca", "śmiać się z kolegi")
GF(t, F, "Non ___ me: all'inizio sbagliavano tutti i congiuntivi, anche gli italiani!", "ridere di",
   [], "Śmiać się z kogoś → *ridere di*: *non ridere di me*.", "Zobacz, o kogo chodzi przy luce.", "szkoła",
   "Nie śmiej się ze mnie: na początku wszyscy mylą tryb łączący, nawet Włosi.")
GF(t, F, "Gli studenti ___ professore perché ha messo due calzini di colori diversi.", "ridono del",
   ["ridevano del", "hanno riso del"], "*Di* + *il* → *del*: *ridono del professore*.", "Co zdradza wyrażenie *calzini di colori diversi*?", "szkoła",
   "Studenci śmieją się z profesora, bo włożył dwie skarpetki w różnych kolorach.")
GF(t, F, "Quando Elena è inciampata sul palco, nessuno ___ lei: tutti l'hanno applaudita.", "ha riso di",
   ["rideva di", "rise di"], "Nikt nie kpił → *ridere di*: *nessuno ha riso di lei*.", "Czym skończyło się potknięcie na scenie?", "kultura",
   "Gdy Elena potknęła się na scenie, nikt się z niej nie śmiał: wszyscy jej zaklaskali.")
PF(t, F, "Koleżanka pyta, dlaczego Giulia jest obrażona na braci. Odpowiedz, że śmiali się z jej ubrań.", "Perché hanno riso dei suoi vestiti.",
   ["Perché ridevano dei suoi vestiti.", "Perché i fratelli hanno riso dei suoi vestiti.", "Perché i suoi fratelli hanno riso dei suoi vestiti.", "Perché ridono dei suoi vestiti.", "Perché i fratelli ridevano dei suoi vestiti.", "Perché i suoi fratelli ridevano dei suoi vestiti."],
   "Śmiać się z czegoś → *ridere di*: *hanno riso dei suoi vestiti*.", "rodzina", "Bo śmiali się z jej ubrań.")
FX(t, F, "Pamiętaj: ridere di qualcuno.\nGli amici ridevano su Paolo perché non sapeva ballare.", "Gli amici ridevano di Paolo perché non sapeva ballare.",
   [], "Po polsku „z”, po włosku *di*: *ridevano di Paolo*.", "Sprawdź przyimek po *ridevano*.", "czas wolny",
   "Przyjaciele śmiali się z Paola, bo nie umiał tańczyć.")

# ---------- fare a meno
t = "v.fare.a.meno"
IC(t, N, "fare a meno di qualcosa / qualcuno", "obejść się bez (czegoś, kogoś)",
   ("Elena non può fare a meno del suo telefono.", "Elena nie potrafi obejść się bez telefonu."), "n",
   "Po polsku „obejść się bez kawy” z *bez*, po włosku *fare a meno del caffè*. Uczysz się całego wyrażenia, z *a meno* w środku.",
   fm("meno", ["posso fare a meno di"]), "zakupy")
PI(t, N, "Dopo l'intervento il medico ha detto a Gianni che per un mese deve ___ sport e sigarette.", "fare a meno di",
   ["fare a meno di", "avere voglia di", "avere bisogno di"], "Zakaz na miesiąc → *fare a meno di*: *fare a meno di sport*.",
   "Co lekarz nakazał Gianniemu po zabiegu?", "zdrowie", "Po zabiegu lekarz powiedział Gianniemu, że przez miesiąc ma obejść się bez sportu i papierosów.")
PC(t, N, "obejść się bez (kawy)", "fare a meno del caffè",
   pcv("meno", ["del caffè", "di caffè"], "fare a meno del caffè", ["fare senza caffè"]),
   "Obejść się bez czegoś → *fare a meno di*: *fare a meno del caffè*.", "jedzenie", "obejść się bez kawy")
GF(t, N, "Luca non può ___ caffè: ne prende cinque al giorno.", "fare a meno di",
   ["fare senza"], "Nie może się bez tego obejść → *fare a meno di*: *fare a meno di caffè*.", "Zobacz, ile razy dziennie Luca pije kawę.", "jedzenie",
   "Luca nie potrafi obejść się bez kawy: pije pięć dziennie.")
GF(t, N, "Con lo sciopero i pendolari non possono ___ macchina: il treno non passa.", "fare a meno della",
   ["fare senza la"], "*Di* + *la* → *della*: *fare a meno della macchina*.", "Co jeździ, a co nie jeździ w tym zdaniu?", "miasto",
   "Z powodu strajku dojeżdżający nie mogą obejść się bez samochodu: pociąg nie kursuje.")
GF(t, N, "Per risparmiare, Anna e Marco quest'anno ___ vacanze lunghe e restano in città.", "fanno a meno di",
   ["faranno a meno di", "fanno senza"], "Rezygnują z długich wakacji → *fare a meno di*: *fanno a meno di vacanze*.", "Gdzie Anna i Marco spędzają wolny czas?", "podróże",
   "Żeby zaoszczędzić, Anna i Marco w tym roku obchodzą się bez długich wakacji i zostają w mieście.")
PF(t, N, "Przyjaciel pyta, czy w podróży będziesz potrzebować komputera. Odpowiedz, że obejdziesz się bez niego.", "Posso fare a meno del computer.",
   ["Faccio a meno del computer.", "Posso fare a meno del portatile.", "Faccio a meno del portatile.", "Sì, posso fare a meno del computer.", "Sì, faccio a meno del computer.", "Posso farne a meno.", "Posso fare senza computer."],
   "Obejść się bez czegoś → *fare a meno di*: *posso fare a meno del computer*.", "technologia", "Mogę obejść się bez komputera.")
FX(t, N, "Pamiętaj: fare a meno di qualcosa.\nNon posso fare a meno il mio telefono.", "Non posso fare a meno del mio telefono.",
   ["Non posso fare a meno di un telefono."], "Po włosku po *a meno* stoi *di* + *il* → *del*: *fare a meno del telefono*.", "Przeczytaj słowa między *meno* a *telefono*.", "technologia",
   "Nie potrafię obejść się bez telefonu.")

for n, i in enumerate(items, 1):
    i["id"] = "L34-%03d" % n
with open(OUT + r"\lexical\L34.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for i in items:
        f.write(json.dumps(i, ensure_ascii=False) + "\n")
print(Counter(i["type"] for i in items), len(items))
