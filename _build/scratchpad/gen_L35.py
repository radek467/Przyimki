# -*- coding: utf-8 -*-
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "banks")
ART = {"da": ["da","dal","dallo","dalla","dall'","dai","dagli","dalle"],
       "in": ["in","nel","nello","nella","nell'","nei","negli","nelle"],
       "su": ["su","sul","sullo","sulla","sull'","sui","sugli","sulle"],
       "con": ["con","col"]}
def forms(verbs, prep):
    return [f"{v} {p}" for v in verbs for p in ART[prep]]
items=[]
cnt=[0]
def add(**k):
    cnt[0]+=1
    d={"id":"L35-%03d"%cnt[0],"type":k["type"],"target":k["target"],"prompt":k["prompt"],"answer":k.get("answer",k["prompt"]),
       "variants":k.get("variants",[]),"options":k.get("options"),"ok":None,"expl":k.get("expl",""),"hint":k.get("hint",""),
       "mode":k["mode"],"confusion_set":k["cs"],"l1_contrast":k.get("l1",""),"theme":k["theme"],"gloss":k.get("gloss",{}),
       "unlock":k.get("unlock","ic")}
    if k["type"]=="IC":
        d["unlock"]=""
        d.update({"it":k["prompt"],"pl":k["pl"],"ex":k["ex"],"congruent":k["cong"],"contrast":k.get("contrast",""),"forms":k["forms"]})
    else:
        d["tr"]=k["tr"]
    items.append(d)
def IC(t,cs,it,pl,exit,expl_pl,cong,contrast,fm,theme):
    add(type="IC",target=t,prompt=it,pl=pl,ex={"it":exit,"pl":expl_pl},cong=cong,contrast=contrast,forms=fm,mode="none",cs=cs,theme=theme,unlock="")
def PI(t,cs,p,ans,opts,expl,hint,theme,tr,**kw): add(type="PI",target=t,prompt=p,answer=ans,options=opts,expl=expl,hint=hint,mode="comp",cs=cs,theme=theme,tr=tr,**kw)
def PC(t,cs,p,ans,var,expl,theme,tr,**kw): add(type="PC",target=t,prompt=p,answer=ans,variants=var,expl=expl,mode="prod",cs=cs,theme=theme,tr=tr,**kw)
def GF(t,cs,p,ans,var,expl,hint,theme,tr,**kw): add(type="GF",target=t,prompt=p,answer=ans,variants=var,expl=expl,hint=hint,mode="prod",cs=cs,theme=theme,tr=tr,**kw)
def PF(t,cs,p,ans,var,expl,theme,tr,**kw): add(type="PF",target=t,prompt=p,answer=ans,variants=var,expl=expl,mode="prod",cs=cs,theme=theme,tr=tr,**kw)
def FX(t,cs,p,ans,expl,hint,l1,theme,tr,**kw): add(type="FX",target=t,prompt=p,answer=ans,expl=expl,hint=hint,l1=l1,mode="prod",cs=cs,theme=theme,tr=tr,unlock="learned",**kw)

# ---------- dipendere ----------
t="v.dipendere"; cs=["da"]
IC(t,cs,"dipendere da qualcosa / qualcuno","zależeć od (czegoś, kogoś)","Se facciamo la gita dipende dal tempo di domani.","To, czy pojedziemy na wycieczkę, zależy od jutrzejszej pogody.","y","",
   forms(["dipendere","dipende","dipendono","dipendo","dipendi","dipendiamo","dipendete"],"da"),"czas wolny")
PI(t,cs,"Verremo in montagna con voi solo se il tempo regge: tutto ___ come sta il tempo domani. (zależy od)","dipende da",["dipende da","conta su","consiste in","guarisce da"],
   "Zależność od warunku → *dipendere da*: <b>dipende da</b> *come sta il tempo*.","Rozważ związek między *solo se il tempo regge* a słowem *tutto*.","podróże","Pojedziemy z wami w góry tylko wtedy, gdy pogoda dopisze: wszystko zależy od tego, jaka jutro będzie pogoda.")
PI(t,cs,"Tutti i nostri progetti ___ soldi che riceveremo a giugno. (zależą od)","dipendono dai",["dipendono dai","consistono nei","contano sui","guariscono dai"],
   "Plany zależą od pieniędzy → *dipendere da*; *da* + *i* → <b>dipendono dai</b> *soldi*.","*Soldi* to liczba mnoga.","biuro","Wszystkie nasze plany zależą od pieniędzy, które dostaniemy w czerwcu.")
PC(t,cs,"zależeć od (dochodu)","dipendere dal reddito",["dipende dal reddito","dipendo dal reddito","dipendi dal reddito","dipendiamo dal reddito","dipendete dal reddito","dipendono dal reddito"],
   "Zależeć od czegoś → *dipendere da*: <b>dipendere dal</b> *reddito*.","zakupy","zależeć od dochodu",gloss={"reddito":"dochód"})
GF(t,cs,"Il sapore di questo pane ___ qualità della farina e dal tempo di cottura.","dipende dalla",[],
   "Smak zależy od czegoś → *dipendere da*; *da* + *la* → <b>dipende dalla</b> *qualità*.","Zdecyduje rodzaj słowa *qualità*.","jedzenie","Smak tego chleba zależy od jakości mąki i od czasu pieczenia.")
GF(t,cs,"Se ci sarà posto per tutti ___ te: sei l'unico che conosce il proprietario.","dipende da",[],
   "Przed zaimkiem osobowym *da* stoi bez *di*: <b>dipende da</b> *te*, nie *dipende di te*.","Po luce stoi zaimek *te*.","dom","Czy dla wszystkich starczy miejsca, zależy od ciebie: jesteś jedyną osobą, która zna właściciela.",gloss={"sarà":"będzie"})
PF(t,cs,"Znajomy pyta, czy w weekend jedziecie nad morze. Odpowiedz, że to zależy od pogody.","Dipende dal tempo del fine settimana.",
   ["Dipende dal tempo.","Dipende dal meteo.","Dipende da come sarà il tempo.","Dipende dalle previsioni del tempo.","Dipende dalla pioggia.","Dipende dal tempo di sabato.","Dipende dalle previsioni."],
   "Zależeć od czegoś → *dipendere da*: <b>dipende dal</b> *tempo*.","podróże","To zależy od pogody w weekend.")

# ---------- guarire ----------
t="v.guarire"; cs=["da"]
IC(t,cs,"guarire da una malattia","wyzdrowieć z (choroby)","Dopo due settimane di riposo Sara è guarita dall'influenza.","Po dwóch tygodniach odpoczynku Sara wyzdrowiała z grypy.","p",
   "Po polsku „wyzdrowieć z choroby”, po włosku *guarire da una malattia*. Polskie „z” nie daje tu *con*.",
   forms(["guarire","guarisce","guariscono","guarisco","guarisci","guariamo","guarite","è guarito","è guarita","sono guariti","sono guarite"],"da"),"zdrowie")
PI(t,cs,"Dopo un mese a letto Giulia ___ una brutta influenza. (wyzdrowiała z)","è guarita da",["è guarita da","ha contato su","ha litigato con","si è sposata con"],
   "Wyzdrowiała z choroby → *guarire da*: <b>è guarita da</b> *una brutta influenza*.","Okres *dopo un mese a letto* wyznacza początek zdania.","zdrowie","Po miesiącu w łóżku Giulia wyzdrowiała z ciężkiej grypy.")
PI(t,cs,"Il fratello di Elena ___ una malattia infantile e ora gioca di nuovo a pallone. (wyzdrowiał z)","è guarito da",["è guarito da","ha creduto in","ha litigato con","dipende da"],
   "Po chorobie dziecko znów gra → *guarire da*: <b>è guarito da</b> *una malattia*.","Co zmieniło się w drugiej części zdania: *ora gioca di nuovo*?","rodzina","Brat Eleny wyzdrowiał z choroby wieku dziecięcego i znów gra w piłkę.")
PC(t,cs,"wyzdrowieć z (przeziębienia)","guarire dal raffreddore",["guarisce dal raffreddore","guarisco dal raffreddore","guarisci dal raffreddore","guariamo dal raffreddore","guarite dal raffreddore","guariscono dal raffreddore","guarire del raffreddore"],
   "Wyzdrowieć z choroby → *guarire da*: <b>guarire dal</b> *raffreddore*.","zdrowie","wyzdrowieć z przeziębienia")
GF(t,cs,"Dopo tre giorni di riposo il bambino è ___ bronchite, ma tossisce ancora un po'.","guarito dalla",["guarito della"],
   "Wyzdrowiał z choroby → *guarire da*; *da* + *la* → <b>guarito dalla</b> *bronchite*.","*Bronchite* ma rodzaj żeński.","zdrowie","Po trzech dniach odpoczynku dziecko wyzdrowiało z zapalenia oskrzeli, ale jeszcze trochę kaszle.",gloss={"bronchite":"zapalenie oskrzeli"})
GF(t,cs,"Elena è stata molto male, ma a maggio ___ una malattia che spesso dura mesi.","è guarita da",["è guarita di","guarì da"],
   "Wyzdrowiała z choroby → *guarire da*: <b>è guarita da</b> *una malattia*.","Wskazówką jest okolicznik *a maggio*.","zdrowie","Elena była bardzo chora, ale w maju wyzdrowiała z choroby, która często trwa miesiącami.")
PF(t,cs,"Koleżanka pyta o Marca. Powiedz, że wyzdrowiał ze szkarlatyny.","Marco è guarito dalla scarlattina.",
   ["Marco è guarito da una scarlattina.","È guarito dalla scarlattina.","Marco è guarito della scarlattina.","Marco guarisce dalla scarlattina.","Marco è guarito dalla scarlattina ieri."],
   "Wyzdrowiał z choroby → *guarire da*: <b>è guarito dalla</b> *scarlattina*.","zdrowie","Marco wyzdrowiał ze szkarlatyny.",gloss={"scarlattina":"szkarlatyna"})
FX(t,cs,"Pamiętaj: guarire da una malattia.\nDopo un mese di cure Anna è guarita con una brutta polmonite.","Dopo un mese di cure Anna è guarita da una brutta polmonite.",
   "Wyzdrowieć z choroby → *guarire da*: <b>da</b> *una brutta polmonite*, nie *con*.","Porównaj to, co stoi po *guarita*, ze wzorem w pierwszej linii.",
   "Po polsku „wyzdrowieć z”, a polskie „z” kusi, żeby powiedzieć *con*.","zdrowie","Po miesiącu leczenia Anna wyzdrowiała z ciężkiego zapalenia płuc.",gloss={"polmonite":"zapalenie płuc"})

# ---------- credere in ----------
t="v.credere.in"; cs=["BELIEVE"]
IC(t,cs,"credere in qualcosa / qualcuno","wierzyć w (coś, kogoś)","Elena crede nell'amicizia più che nei soldi.","Elena wierzy w przyjaźń bardziej niż w pieniądze.","y",
   "",forms(["credere","crede","credono","credo","credi","crediamo","credete","ha creduto","hanno creduto"],"in"),"kultura")
PI(t,cs,"Il nuovo allenatore ___ giovani del vivaio e li fa giocare ogni domenica. (wierzy w)","crede nei",["crede nei","crede ai","pensa ai","partecipa ai"],
   "Ufa młodym graczom, wierzy w ich wartość → *credere in*: <b>crede nei</b> *giovani*.","Co robi trener z młodymi: *li fa giocare*?","wiadomości","Nowy trener wierzy w młodych z akademii i wystawia ich do gry w każdą niedzielę.",gloss={"vivaio":"akademia piłkarska"})
PI(t,cs,"Lo scienziato ___ un futuro senza malattie e lavora per questo da trent'anni. (wierzy w)","crede in",["crede in","dipende da","si sposa con","consiste in"],
   "Wiara w coś, co ma dopiero nadejść → *credere in*: <b>crede in</b> *un futuro*.","Liczy się okres: *da trent'anni*.","wiadomości","Naukowiec wierzy w przyszłość bez chorób i pracuje na to od trzydziestu lat.")
PC(t,cs,"wierzyć w (przyszłość)","credere nel futuro",["credo nel futuro","credi nel futuro","crede nel futuro","crediamo nel futuro","credete nel futuro","credono nel futuro","credere nell'avvenire","credere in un futuro"],
   "Wierzyć w coś → *credere in*; *in* + *il* → <b>credere nel</b> *futuro*.","kultura","wierzyć w przyszłość")
GF(t,cs,"Marta ha scelto medicina perché ___ ricerca scientifica e vuole curare i bambini.","crede nella",["credeva nella","ha sempre creduto nella","crede molto nella"],
   "Wiara w wartość badań → *credere in*; *in* + *la* → <b>crede nella</b> *ricerca*.","Powód wyboru studiów podaje człon po *perché*.","szkoła","Marta wybrała medycynę, bo wierzy w badania naukowe i chce leczyć dzieci.")
GF(t,cs,"Marta ha cambiato versione tre volte: Luca non ___ sua storia.","crede alla",["crede più alla"],
   "Tu chodzi o to, co ktoś opowiada, więc stoi *a*: <b>crede alla</b> *sua storia*. *In* oznacza wiarę w istnienie lub wartość.","Spójrz na rzeczownik *storia* i na to, co zrobiła Marta.","rodzina","Marta zmieniła wersję trzy razy: Luca nie wierzy w jej historię.")
PF(t,cs,"Znajomy pyta, dlaczego twoja szefowa tak dużo inwestuje w szkolenia. Odpowiedz, że wierzy w ludzi.","Crede nelle persone.",
   ["Crede molto nelle persone.","Crede nella gente.","Perché crede nelle persone.","La mia capa crede nelle persone.","Lei crede nelle persone.","Crede nei suoi collaboratori."],
   "Wierzyć w kogoś → *credere in*; *in* + *le* → <b>crede nelle</b> *persone*.","praca","Wierzy w ludzi.")

# ---------- consistere ----------
t="v.consistere"; cs=["in"]
IC(t,cs,"consistere in qualcosa","polegać na (czymś)","Il mio compito consiste nell'accogliere i clienti alla porta.","Moje zadanie polega na witaniu klientów przy drzwiach.","n",
   "Po polsku „polegać na” (miejscownik), po włosku *consistere in*. Nie ma tu *su*.",
   forms(["consistere","consiste","consistono","consisteva","consistevano"],"in"),"praca")
PI(t,cs,"Il segreto di questa ricetta ___ pochi ingredienti freschi e molta pazienza. (polega na)","consiste in",["consiste in","dipende da","conta su","crede in"],
   "Polega na czymś, to jest jego istota → *consistere in*: <b>consiste in</b> *pochi ingredienti*.","Pomyśl o rzeczownikach *segreto* i *pazienza*.","jedzenie","Sekret tego przepisu polega na kilku świeżych składnikach i dużej cierpliwości.",gloss={"ingredienti":"składniki"})
PI(t,cs,"Il vero problema del nostro ufficio ___ mancanza di comunicazione tra i reparti. (polega na)","consiste nella",["consiste nella","dipende dalla","conta sulla","guarisce dalla"],
   "Istota problemu → *consistere in*; *in* + *la* → <b>consiste nella</b> *mancanza*.","Rodzaj słowa *mancanza* podpowie końcówkę.","biuro","Prawdziwy problem naszego biura polega na braku komunikacji między działami.")
PC(t,cs,"polegać na (cierpliwości)","consistere nella pazienza",["consiste nella pazienza","consistono nella pazienza","consisteva nella pazienza","consistere in pazienza","consiste in pazienza"],
   "Polegać na czymś → *consistere in*; *in* + *la* → <b>consistere nella</b> *pazienza*.","kultura","polegać na cierpliwości")
GF(t,cs,"Lo scopo del corso ___ imparare a scrivere e-mail professionali.","consiste nell'",[],
   "Po *consistere in* może stać bezokolicznik; *in* + *l'* → <b>consiste nell'</b>*imparare*.","Zobacz, od jakiej głoski zaczyna się bezokolicznik.","szkoła","Celem kursu jest nauka pisania profesjonalnych e-maili.")
GF(t,cs,"La differenza tra i due corsi consiste solo ___ numero di ore: il programma è lo stesso.","nel",[],
   "Różnica leży w jednej rzeczy → *consistere in*; *in* + *il* → <b>nel</b> *numero*.","Jaki rodzaj ma *numero*?","szkoła","Różnica między kursami polega tylko na liczbie godzin: program jest ten sam.")
PF(t,cs,"Nowy kolega pyta, na czym polega twoja praca. Odpowiedz, że na organizowaniu podróży.","Il mio lavoro consiste nell'organizzare viaggi.",
   ["Il mio lavoro consiste nell'organizzare i viaggi.","Il mio lavoro consiste nell'organizzazione di viaggi.","Consiste nell'organizzare viaggi.","Consiste nell'organizzare i viaggi.","Il mio compito consiste nell'organizzare viaggi.","La mia attività consiste nell'organizzare viaggi."],
   "Polegać na czynności → *consistere in* + bezokolicznik: <b>consiste nell'</b>*organizzare*.","praca","Moja praca polega na organizowaniu podróży.")
FX(t,cs,"Pamiętaj: consistere in qualcosa.\nIl suo successo consiste su una buona organizzazione.","Il suo successo consiste in una buona organizzazione.",
   "Po *consistere* stoi *in*, nie *su*: <b>consiste in</b> *una buona organizzazione*.","Przeczytaj uważnie przyimek tuż po *consiste*.",
   "Po polsku „polegać na”, więc kusi *su*; po włosku *consistere in*.","kultura","Jego sukces polega na dobrej organizacji.")

# ---------- contare su ----------
t="v.contare.su"; cs=["su"]
IC(t,cs,"contare su qualcuno / qualcosa","liczyć na (kogoś, coś)","Per il trasloco Paolo conta sui suoi vecchi amici.","Przy przeprowadzce Paolo liczy na swoich starych przyjaciół.","y",
   "",forms(["contare","conta","contano","conto","conti","contiamo","contate","ha contato","hanno contato"],"su"),"dom")
PI(t,cs,"Per la festa di sabato Sara ___ sua sorella: ha già promesso di portare i dolci. (liczy na)","conta su",["conta su","dipende da","crede in","litiga con"],
   "Liczy na pomoc siostry → *contare su*: <b>conta su</b> *sua sorella*.","Najważniejsze jest *ha già promesso*.","jedzenie","Na sobotnie przyjęcie Sara liczy na siostrę: ta już obiecała przynieść ciasta.")
PI(t,cs,"Se hai un problema al lavoro, chiamami: puoi sempre ___ di me. (liczyć na)","contare su",["contare su","dipendere da","credere in","litigare con"],
   "Możesz na kogoś liczyć → *contare su*; przed zaimkiem dochodzi *di*: <b>contare su</b> *di me*.","Słowo *chiamami* mówi, kto prosi o pomoc.","praca","Jeśli masz problem w pracy, zadzwoń: zawsze możesz na mnie liczyć.")
PC(t,cs,"liczyć na (kolegów)","contare sui colleghi",["conto sui colleghi","conti sui colleghi","conta sui colleghi","contiamo sui colleghi","contate sui colleghi","contano sui colleghi"],
   "Liczyć na kogoś → *contare su*; *su* + *i* → <b>contare sui</b> *colleghi*.","praca","liczyć na kolegów")
GF(t,cs,"Il capo ___ tutta la squadra per finire il progetto entro venerdì.","conta su",["conta sulla","conta su di"],
   "Liczy na zespół → *contare su*: <b>conta su</b> *tutta la squadra*.","Liczy się słowo *tutta* po luce.","biuro","Szef liczy na cały zespół, żeby skończyć projekt do piątku.")
GF(t,cs,"Ho bisogno di aiuto con il computer: posso contare ___ te?","su di",["su"],
   "Przed zaimkiem osobowym po *contare su* dochodzi *di*: <b>su di</b> *te*.","Po luce stoi zaimek osobowy.","technologia","Potrzebuję pomocy z komputerem: czy mogę na ciebie liczyć?")
GF(t,cs,"Mi aiuti a traslocare sabato? – Certo, ___ puoi contare.","ci",["Ci"],
   "Zaimek *ci* zastępuje *su* + to, co obiecujesz: <b>ci</b> *puoi contare*.","Po *contare* nie ma żadnego dopełnienia.","dom","Pomożesz mi w sobotę w przeprowadzce? – Jasne, możesz na to liczyć.")
PF(t,cs,"Znajomy prosi o pomoc w remoncie. Powiedz mu, że może na ciebie liczyć.","Puoi contare su di me.",
   ["Puoi contare su me.","Conta su di me.","Conta su me.","Puoi sempre contare su di me.","Potete contare su di me.","Contaci."],
   "Liczyć na kogoś → *contare su*; z zaimkiem *su di*: <b>contare su di</b> *me*.","dom","Możesz na mnie liczyć.")

# ---------- sposarsi ----------
t="v.sposarsi"; cs=["con"]
IC(t,cs,"sposarsi con qualcuno","ożenić się, wyjść za mąż (za kogoś)","Dopo cinque anni Chiara si è sposata con un medico di Padova.","Po pięciu latach Chiara wyszła za mąż za lekarza z Padwy.","y",
   "Z *si*: *sposarsi con qualcuno*. Bez *si* czasownik nie ma przyimka: *sposare qualcuno* (z lekcji o czasownikach bez przyimka).",
   ["sposarsi con","mi sposo con","ti sposi con","si sposa con","ci sposiamo con","vi sposate con","si sposano con","si è sposato con","si è sposata con","si sono sposati con","si sono sposate con"],"rodzina")
PI(t,cs,"Il prossimo giugno Anna ___ un vecchio amico d'infanzia. (wychodzi za mąż za)","si sposa con",["si sposa con","litiga con","è d'accordo con","conta su"],
   "Ślub z kimś → *sposarsi con*: <b>si sposa con</b> *un vecchio amico*.","Okolicznik *il prossimo giugno* wyznacza czas.","rodzina","W przyszłym czerwcu Anna wychodzi za mąż za starego przyjaciela z dzieciństwa.")
PI(t,cs,"Dopo dieci anni di fidanzamento Marco ___ Elisa: la festa è sabato in un hotel sul lago. (żeni się z)","si sposa con",["si sposa con","litiga con","crede in","è d'accordo con"],
   "Wesele w sobotę → *sposarsi con*: <b>si sposa con</b> *Elisa*.","Co znaczą razem *dopo dieci anni di fidanzamento* i *festa*?","rodzina","Po dziesięciu latach narzeczeństwa Marco żeni się z Elisą: wesele jest w sobotę w hotelu nad jeziorem.",gloss={"fidanzamento":"narzeczeństwo"})
PC(t,cs,"ożenić się z (koleżanką z pracy)","sposarsi con una collega di lavoro",["sposarsi con una collega","si sposa con una collega di lavoro","si sposa con una collega","si sposano con una collega","sposare una collega di lavoro","sposare una collega"],
   "Ślub z kimś → *sposarsi con*: <b>sposarsi con</b> *una collega*.","praca","ożenić się z koleżanką z pracy")
GF(t,cs,"Ieri Marta ___ Paolo, il suo compagno di università, in una chiesa sul lago.","si è sposata con",["ha sposato"],
   "Z *si* używasz *con*: <b>si è sposata con</b> *Paolo*. Bez *si* byłoby *ha sposato*.","Czasownik jest w czasie przeszłym, a podmiot to kobieta.","rodzina","Wczoraj Marta wyszła za Paola, swojego kolegę z uniwersytetu, w kościele nad jeziorem.")
GF(t,cs,"Il prossimo maggio il fratello di Elena ___ una ragazza francese conosciuta a Lione.","si sposa con",["si sposerà con","sposa","sposerà"],
   "Z *si* używasz *con*: <b>si sposa con</b> *una ragazza*.","Okolicznik *il prossimo maggio* wyznacza czas.","rodzina","W przyszłym maju brat Eleny żeni się z Francuzką poznaną w Lyonie.")
PF(t,cs,"Kolega pyta, za kogo wychodzi Anna. Odpowiedz, że za inżyniera z Turynu.","Anna si sposa con un ingegnere di Torino.",
   ["Anna sposa un ingegnere di Torino.","Si sposa con un ingegnere di Torino.","Anna si sposerà con un ingegnere di Torino.","Anna sposerà un ingegnere di Torino.","Anna si è sposata con un ingegnere di Torino."],
   "Ślub z kimś → *sposarsi con*: <b>si sposa con</b> *un ingegnere*.","rodzina","Anna wychodzi za inżyniera z Turynu.")

# ---------- litigare ----------
t="v.litigare"; cs=["con"]
IC(t,cs,"litigare con qualcuno","kłócić się z (kimś)","Ieri Paolo ha litigato con un tassista davanti alla stazione.","Wczoraj Paolo pokłócił się z taksówkarzem przed dworcem.","y",
   "",["litigare con","litigo con","litighi con","litiga con","litighiamo con","litigate con","litigano con","ha litigato con","hanno litigato con","hai litigato con","abbiamo litigato con","litigare col"],"miasto")
PI(t,cs,"Ieri sera Marta ___ suo fratello per il televisore e adesso non gli parla più. (pokłóciła się z)","ha litigato con",["ha litigato con","è d'accordo con","si è sposata con","ha telefonato a"],
   "Kłótnia z kimś → *litigare con*: <b>ha litigato con</b> *suo fratello*.","Skutek podaje druga część zdania: *non gli parla più*.","rodzina","Wczoraj wieczorem Marta pokłóciła się z bratem o telewizor i teraz się do niego nie odzywa.")
PI(t,cs,"Elena non ___ mai i suoi colleghi: preferisce parlare con calma. (nie kłóci się z)","litiga con",["litiga con","è d'accordo con","telefona a","dipende da"],
   "Nie kłóci się z nikim → *litigare con*: <b>litiga con</b> *i suoi colleghi*.","Wskazówką jest cała fraza *preferisce parlare con calma*.","biuro","Elena nigdy nie kłóci się z kolegami: woli rozmawiać spokojnie.")
PC(t,cs,"kłócić się z (sąsiadem)","litigare con il vicino",["litigo con il vicino","litighi con il vicino","litiga con il vicino","litighiamo con il vicino","litigate con il vicino","litigano con il vicino","litigare col vicino","litigare con un vicino","litiga col vicino"],
   "Kłótnia z kimś → *litigare con*: <b>litigare con</b> *il vicino*.","dom","kłócić się z sąsiadem")
GF(t,cs,"Anna ha litigato ___ capo per le ferie e adesso non si parlano più.","con il",["col"],
   "Kłótnia z osobą → *litigare con*; z rodzajnikiem: <b>con il</b> *capo*.","*Capo* jest rodzaju męskiego.","praca","Anna pokłóciła się z szefem o urlop i teraz ze sobą nie rozmawiają.")
GF(t,cs,"Mario e il suo socio hanno litigato ___ una questione di soldi.","per",["su"],
   "Osoba dostaje *con*, powód kłótni dostaje *per* (albo *su*): <b>per</b> *una questione di soldi*.","Czy *una questione* to osoba?","biuro","Mario i jego wspólnik pokłócili się o sprawę pieniędzy.")
PF(t,cs,"Koleżanka pyta, dlaczego Marco jest zły. Odpowiedz, że pokłócił się z bratem.","Ha litigato con suo fratello.",
   ["Marco ha litigato con suo fratello.","Ha litigato con il fratello.","Marco ha litigato con il fratello.","Ha litigato col fratello.","Ha litigato con suo fratello, ecco perché.","Perché ha litigato con suo fratello."],
   "Kłótnia z kimś → *litigare con*: <b>ha litigato con</b> *suo fratello*.","rodzina","Pokłócił się z bratem.")

# ---------- essere d'accordo ----------
t="v.essere.accordo"; cs=["con"]
IC(t,cs,"essere d'accordo con qualcuno","zgadzać się z (kimś)","Il professore non è d'accordo con i suoi studenti.","Profesor nie zgadza się ze swoimi studentami.","y",
   "",["essere d'accordo con","sono d'accordo con","sei d'accordo con","è d'accordo con","siamo d'accordo con","siete d'accordo con","era d'accordo con"],"szkoła")
PI(t,cs,"Anche Luca ___ Marta: il film è bellissimo e da vedere assolutamente. (zgadza się z)","è d'accordo con",["è d'accordo con","litiga con","si sposa con","conta su"],
   "Ma to samo zdanie co ktoś → *essere d'accordo con*: <b>è d'accordo con</b> *Marta*.","Słowo *anche* zestawia dwie osoby.","kultura","Luca też zgadza się z Martą: film jest piękny i koniecznie trzeba go zobaczyć.")
PI(t,cs,"Per fortuna il mio collega ___ me: tutti e due vogliamo partire venerdì. (zgadza się ze mną)","è d'accordo con",["è d'accordo con","dipende da","ha litigato con","conta su"],
   "Obaj chcą tego samego → *essere d'accordo con*: <b>è d'accordo con</b> *me*.","Fraza po dwukropku mówi, jak mają się opinie.","praca","Na szczęście mój kolega zgadza się ze mną: obaj chcemy wyjechać w piątek.")
PC(t,cs,"zgadzać się z (Markiem)","essere d'accordo con Marco",["sono d'accordo con Marco","sei d'accordo con Marco","è d'accordo con Marco","siamo d'accordo con Marco","siete d'accordo con Marco"],
   "Zgadzać się z kimś → *essere d'accordo con*: <b>essere d'accordo con</b> *Marco*.","praca","zgadzać się z Markiem")
GF(t,cs,"Elena non ___ Luca sul prezzo, e la discussione continua da un'ora.","è d'accordo con",["non è d'accordo con"],
   "Zgoda z osobą → *essere d'accordo con*: <b>è d'accordo con</b> *Luca*.","Połącz *non* z członem *la discussione continua*.","zakupy","Elena nie zgadza się z Lucą co do ceny i dyskusja trwa już godzinę.")
GF(t,cs,"Siamo tutti d'accordo ___ un punto: bisogna partire prima delle otto.","su",[],
   "Zgoda co do tematu → *su*: *d'accordo* <b>su</b> *un punto*, a z osobą → *con*.","Zaraz po luce stoi *un punto*.","podróże","Wszyscy zgadzamy się co do jednego: trzeba wyjechać przed ósmą.")
PF(t,cs,"Kolega proponuje przenieść spotkanie na piątek. Powiedz, że się z nim zgadzasz.","Sono d'accordo con te.",
   ["Sono d'accordo.","Sì, sono d'accordo con te.","Sono d'accordo con te, spostiamo a venerdì.","Sono d'accordo con te sul venerdì.","Concordo."],
   "Zgadzać się z kimś → *essere d'accordo con*: <b>sono d'accordo con</b> *te*.","biuro","Zgadzam się z tobą.")

with open(os.path.join(B,"lexical","L35.jsonl"),"w",encoding="utf8") as f:
    for d in items: f.write(json.dumps(d,ensure_ascii=False)+"\n")
print(len(items))
