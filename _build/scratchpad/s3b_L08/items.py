# -*- coding: utf-8 -*-
# L08 items, read by gen.py. tra<->fra swaps are added to variants automatically.
A = ITEMS.append
Z = "Po polsku „za” przy czasie, po włosku *tra/fra*, nie *per*."

# ---------- tra.pos ----------
A(I("GF", "tra.pos", "Abito ___ Lucca, una piccola città tra Pisa e Firenze.", "a",
    "Mieszkasz w mieście → *abito a Lucca*. *Tra* opisuje tu tylko położenie Lukki między dwoma miastami.",
    "Mieszkam w Lukce, małym mieście między Pizą a Florencją.",
    hint="Co stoi zaraz po luce: miasto czy dwa miejsca połączone przez *e*?",
    l1="Po polsku „w Lukce”, po włosku *a Lucca*, nie *in*.", th="miasto"))
A(I("GF", "tra.pos", "La stazione è ___ il fiume e il centro storico, a dieci minuti a piedi.", "tra",
    "Dwa punkty połączone przez *e* → *tra il fiume e il centro storico*; tak samo *fra*.",
    "Dworzec jest między rzeką a starym miastem, dziesięć minut pieszo.",
    hint="Ile miejsc stoi po luce i czym są połączone?", th="miasto"))
A(I("MC", "tra.pos", "Ho trovato una vecchia foto ___ due pagine di un libro.", "tra",
    "Zdjęcie leży między dwiema stronami → *tra due pagine*. *In* znaczyłoby „w środku czegoś”, *su* „na wierzchu”.",
    "Znalazłem stare zdjęcie między dwiema stronami książki.", opts=["tra", "in", "su"],
    hint="Zdjęcie leży na stronie czy między stronami?", l1="Po polsku można „włożyć w książkę”, ale tu chodzi o miejsce między stronami.", th="dom"))
A(I("SF", "tra.pos", "Il bar dove lavora Giulia è tra la banca a la posta.",
    "Il bar dove lavora Giulia è tra la banca e la posta.",
    "Dwa miejsca łączy *e*, nie *a* → *tra la banca e la posta*. Polskie „między X a Y” kusi, żeby wstawić *a*.",
    "Bar, w którym pracuje Giulia, jest między bankiem a pocztą.", ok=False,
    hint="Przeczytaj słowo, które łączy bank i pocztę.",
    l1="Po polsku „między bankiem a pocztą”, po włosku *tra la banca e la posta*.", th="miasto"))
A(I("SF", "tra.pos", "Il paese di mia nonna è tra le montagne, lontano da tutto.",
    "Il paese di mia nonna è tra le montagne, lontano da tutto.",
    "Zdanie jest poprawne: wieś leży wśród gór → *tra le montagne*. *In montagna* znaczy po prostu „w górach”, bez liczby mnogiej.",
    "Wieś mojej babci leży wśród gór, daleko od wszystkiego.", ok=True,
    hint="Po polsku powiesz „w górach”. Czy to znaczy, że *tra* jest błędem?", th="przyroda"))
A(I("SF", "tra.pos", "Ieri ho parcheggiato la macchina fra due alberi, vicino a casa.",
    "Ieri ho parcheggiato la macchina fra due alberi, vicino a casa.",
    "Zdanie jest poprawne: samochód stoi między dwoma drzewami → *fra due alberi*. *Vicino a casa* też jest dobrze.",
    "Wczoraj zaparkowałem samochód między dwoma drzewami, niedaleko domu.", ok=True,
    hint="Sprawdź oba przyimki: przy drzewach i przy domu.", th="miasto"))
A(I("PS", "tra.pos", "Turysta pyta o aptekę. Powiedz, że stoi między pocztą a bankiem.\n(farmacia / posta / banca)",
    "La farmacia è tra la posta e la banca.",
    "Dwa miejsca po obu stronach → *tra la posta e la banca*. Łączy je *e*, nie *a*.",
    "Apteka jest między pocztą a bankiem.",
    v=["La farmacia è tra la banca e la posta.", "La farmacia si trova tra la posta e la banca.",
       "La farmacia si trova tra la banca e la posta.", "È tra la posta e la banca."],
    hint="Po polsku „między X a Y”. Jakie słowo łączy X i Y po włosku?",
    l1="Po polsku „między pocztą a bankiem”, po włosku *tra la posta e la banca*.", th="miasto"))

# ---------- tra.fut ----------
A(I("SI", "tra.fut", "Marco arriva tra due ore.\nGdzie jest teraz Marco?", "jeszcze go tu nie ma",
    "*Tra due ore* to czas, który musi upłynąć → Marco dopiero przyjedzie.",
    "Marco przyjeżdża za dwie godziny.", opts=["jeszcze go tu nie ma", "jest tu już od dwóch godzin"],
    hint="Czy te dwie godziny już minęły?", th="rodzina"))
A(I("SI", "tra.fut", "Ho finito il progetto in due settimane.\nCo mówi to zdanie?", "projekt zajął dwa tygodnie",
    "*In due settimane* to czas potrzebny na zrobienie czegoś. „Za dwa tygodnie” to *tra due settimane*.",
    "Skończyłem projekt w dwa tygodnie.", opts=["projekt zajął dwa tygodnie", "projekt będzie gotowy za dwa tygodnie"],
    hint="Spójrz na czas czasownika i na przyimek przed liczbą.", th="praca"))
A(I("SI", "tra.fut", "Il corso di tedesco finisce fra un mese.\nCzy kurs jeszcze trwa?", "tak, potrwa jeszcze miesiąc",
    "*Fra un mese* liczy czas do przodu → kurs skończy się dopiero za miesiąc.",
    "Kurs niemieckiego kończy się za miesiąc.", opts=["tak, potrwa jeszcze miesiąc", "nie, skończył się miesiąc temu"],
    hint="Od dziś do przodu czy do tyłu?", th="szkoła"))
A(I("SI", "tra.fut", "Lavoro in questa banca da tre anni.\nCzy ta osoba już tam pracuje?", "tak, od trzech lat",
    "*Da tre anni* liczy czas od początku do dziś. „Za trzy lata” to *tra tre anni*.",
    "Pracuję w tym banku od trzech lat.", opts=["tak, od trzech lat", "nie, zacznie za trzy lata"],
    hint="Który przyimek stoi przed liczbą lat?", th="praca"))
A(I("GF", "tra.fut", "Ho scritto tutta la relazione ___ due ore: era facile.", "in",
    "Ile czasu zajęła praca → *in due ore* (lekcja 4). *Tra due ore* mówi, kiedy coś się stanie.",
    "Napisałam cały raport w dwie godziny: był łatwy.",
    hint="Raport jest już gotowy. Pytasz, kiedy, czy ile czasu to zajęło?", th="biuro", gl={"relazione": "raport"}))
A(I("GF", "tra.fut", "Il dottore è ancora occupato: ti chiama ___ venti minuti.", "tra",
    "Czas do zdarzenia, liczony od teraz → *tra venti minuti*; to samo *fra*.",
    "Lekarz jest jeszcze zajęty: zawoła cię za dwadzieścia minut.", v=["entro"],
    hint="Lekarz jest zajęty teraz. Kiedy przyjdzie twoja kolej?", l1=Z, th="zdrowie"))
A(I("MC", "tra.fut", "Sbrigati, il treno per Roma parte ___ cinque minuti!", "tra",
    "Odjazd za pięć minut → *tra cinque minuti*. *In cinque minuti* znaczyłoby, ile trwa odjeżdżanie, a *per* – na jak długo.",
    "Pospiesz się, pociąg do Rzymu odjeżdża za pięć minut.", opts=["tra", "per", "in"],
    hint="Pięć minut do odjazdu czy pięć minut jazdy?", l1=Z, th="podróże", gl={"sbrigati": "pospiesz się"}))
A(I("MC", "tra.fut", "Ho pagato cinquanta euro ___ la camera, con la colazione.", "per",
    "Cena za coś → *per la camera*. Polskie „za” przy cenie to *per*, przy czasie *tra*.",
    "Zapłaciłem pięćdziesiąt euro za pokój, ze śniadaniem.", opts=["per", "tra", "a"],
    hint="Po polsku „za”. Ale czy po luce stoi czas?",
    l1="Polskie „za” ma kilka odpowiedników: za pokój → *per la camera*, za tydzień → *tra una settimana*.", th="podróże"))
A(I("MC", "tra.fut", "Lavoro in questo ufficio ___ una settimana e conosco già tutti.", "da",
    "Czas od początku do dziś → *da una settimana* (lekcja 3). *Tra una settimana* byłoby w przyszłości.",
    "Pracuję w tym biurze od tygodnia i już wszystkich znam.", opts=["da", "tra", "in"],
    hint="Czy ta osoba już tu pracuje?", th="praca"))
A(I("SF", "tra.fut", "Il film comincia per dieci minuti, sbrigati.", "Il film comincia fra dieci minuti, sbrigati.",
    "Czas do zdarzenia → *fra dieci minuti*. *Per dieci minuti* znaczy „przez dziesięć minut”.",
    "Film zaczyna się za dziesięć minut, pospiesz się.", ok=False,
    hint="Film zacznie się po tych dziesięciu minutach czy będzie trwał tyle czasu?", l1=Z, th="kultura", gl={"sbrigati": "pospiesz się"}))
A(I("SF", "tra.fut", "Lavoro qui tra due mesi e mi piace molto.", "Lavoro qui da due mesi e mi piace molto.",
    "Już tu pracujesz i ci się podoba → *da due mesi*. *Tra due mesi* opisuje przyszłość.",
    "Pracuję tu od dwóch miesięcy i bardzo mi się podoba.", ok=False,
    hint="Skąd ta osoba wie, że praca jej się podoba?", th="praca"))
A(I("SF", "tra.fut", "Il pacco arriva in due giorni, dice il sito.",
    "Il pacco arriva in due giorni, dice il sito.",
    "Zdanie jest poprawne: *in due giorni* to czas dostawy. *Tra due giorni* mówiłoby o konkretnym dniu od dziś.",
    "Paczka dochodzi w dwa dni, tak podaje strona.", ok=True,
    hint="Sklep podaje dzień przyjazdu czy czas dostawy?", th="zakupy"))
A(I("SF", "tra.fut", "Siamo partiti lunedì e siamo arrivati a Bari fra due giorni.",
    "Siamo partiti lunedì e siamo arrivati a Bari dopo due giorni.",
    "*Tra/fra* liczy od teraz do przodu. Od chwili w przeszłości liczysz z *dopo* → *dopo due giorni*.",
    "Wyjechaliśmy w poniedziałek i dojechaliśmy do Bari po dwóch dniach.", ok=False,
    v=["Siamo partiti lunedì e siamo arrivati a Bari due giorni dopo."],
    hint="Te dwa dni liczysz od dziś czy od poniedziałku?",
    l1="Po polsku i „za dwa dni”, i „po dwóch dniach”; włoski rozróżnia *tra* i *dopo*.", th="podróże"))
A(I("PS", "tra.fut", "Kolega pyta, kiedy wracasz z Rzymu. Odpowiedz, że za tydzień.\n(tornare / Roma / settimana)",
    "Torno da Roma tra una settimana.",
    "Czas do powrotu → *tra una settimana*; skąd wracasz → *da Roma*.",
    "Wracam z Rzymu za tydzień.",
    v=["Tra una settimana torno da Roma.", "Torno tra una settimana.", "Torno da Roma fra una settimana."],
    hint="Po polsku „za tydzień”. Który przyimek liczy czas do przodu?", l1=Z, th="podróże"))
A(I("PS", "tra.fut", "Szefowa pyta o raport. Powiedz, że skończysz go za dwie godziny.\n(finire / relazione / due ore)",
    "Finisco la relazione tra due ore.",
    "Czas do końca pracy → *tra due ore*. *In due ore* znaczy, ile czasu zajmuje praca.",
    "Skończę raport za dwie godziny.",
    v=["Tra due ore finisco la relazione.", "La relazione la finisco tra due ore.", "Finisco la relazione fra due ore."],
    hint="Szefowa pyta, kiedy, a nie ile czasu ci to zajmie.", l1=Z, th="biuro", gl={"relazione": "raport"}))
A(I("PS", "tra.fut", "Opowiadasz o wakacjach. Powiedz, że byliście w Rzymie przez tydzień.\n(stare / Roma / settimana)",
    "Siamo stati a Roma per una settimana.",
    "Jak długo coś trwało → *per una settimana* albo samo *una settimana*. *Tra* liczy tylko czas do przodu.",
    "Byliśmy w Rzymie przez tydzień.",
    v=["Siamo stati a Roma una settimana.", "Siamo state a Roma per una settimana.", "Siamo state a Roma una settimana.",
       "Per una settimana siamo stati a Roma."],
    hint="Tydzień już minął. Pytasz o to, kiedy, czy jak długo?", th="podróże"))
A(I("CT", "tra.fut", "Il treno per Napoli parte ___ un'ora: abbiamo tempo per un caffè.\nCon il treno veloce si va da Roma a Napoli ___ un'ora.",
    "tra | in",
    "Godzina do odjazdu → *tra un'ora*. Godzina jazdy → *in un'ora*.",
    "Pociąg do Neapolu odjeżdża za godzinę: mamy czas na kawę. / Szybkim pociągiem z Rzymu do Neapolu jedzie się godzinę.",
    hint="W którym zdaniu godzina mija przed wyjazdem, a w którym w czasie jazdy?", th="podróże"))
A(I("CT", "tra.fut", "Sono in ufficio ___ due ore e non ho ancora finito.\nArrivo in ufficio ___ due ore: adesso sono ancora a casa.",
    "da | tra",
    "Jesteś w biurze od dwóch godzin → *da due ore*. Przyjedziesz dopiero za dwie godziny → *tra due ore*.",
    "Jestem w biurze od dwóch godzin i jeszcze nie skończyłem. / Będę w biurze za dwie godziny: teraz jestem jeszcze w domu.",
    hint="Gdzie jest ta osoba teraz w każdym zdaniu?", th="biuro"))
A(I("CT", "tra.fut", "Parto ___ una settimana: oggi è lunedì e il volo è lunedì prossimo.\nParto ___ una settimana: poi torno a casa e ricomincio a lavorare.",
    "tra | per",
    "Wyjazd za tydzień → *tra una settimana*. Wyjazd na tydzień → *per una settimana*.",
    "Wyjeżdżam za tydzień: dziś jest poniedziałek, a lot jest w przyszły poniedziałek. / Wyjeżdżam na tydzień: potem wracam do domu i znowu pracuję.",
    hint="W pierwszym zdaniu czekasz na lot, w drugim jesteś już w podróży.",
    l1="Po polsku „za tydzień” i „na tydzień”, po włosku *tra una settimana* i *per una settimana*.", th="podróże"))

# ---------- tra.group ----------
A(I("GF", "tra.group", "Domani pomeriggio studiamo ___ me: a casa mia c'è più silenzio.", "da",
    "W czyimś domu → *da me* (lekcja 3). *Tra me* potrzebuje drugiej osoby: *tra me e te*.",
    "Jutro po południu uczymy się u mnie: w moim domu jest ciszej.",
    hint="Gdzie będziecie się uczyć?", l1="Po polsku „u mnie”, po włosku *da me*.", th="szkoła"))
A(I("MC", "tra.group", "Domenica il pranzo è ___ noi: portate solo il dolce.", "da",
    "Obiad jest w waszym domu → *da noi*. *Tra noi* znaczy „między nami”, *con noi* – „z nami”.",
    "W niedzielę obiad jest u nas: przynieście tylko deser.", opts=["da", "tra", "con"],
    hint="Gości ktoś w swoim domu, czy coś zostaje w tajemnicy?", th="rodzina"))
A(I("MC", "tra.group", "Sabato sera esco ___ i miei amici di scuola.", "con",
    "Wychodzisz razem z przyjaciółmi → *con i miei amici*. *Tra amici* opisuje, co dzieje się w grupie: *tra amici ci si aiuta*.",
    "W sobotę wieczorem wychodzę z przyjaciółmi ze szkoły.", opts=["con", "tra", "da"],
    hint="Przyjaciele idą razem z tobą czy coś dzieje się w ich gronie?", th="czas wolny"))
A(I("SF", "tra.group", "Questa cosa resta tra di noi, va bene?", "Questa cosa resta tra di noi, va bene?",
    "Zdanie jest poprawne: *tra di noi* to wariant *tra noi*. Krótsze *tra noi* brzmi lepiej, ale oba są dobre.",
    "Ta sprawa zostaje między nami, dobrze?", ok=True,
    hint="Czy *di* po *tra* przed zaimkiem jest błędem?", th="praca"))
A(I("SF", "tra.group", "Chi da voi parla tedesco? Ho una lettera da Berlino.", "Chi tra voi parla tedesco? Ho una lettera da Berlino.",
    "„Kto z was” to wybór z grupy → *chi tra voi* (albo *chi di voi*). *Da voi* znaczy „u was”.",
    "Kto z was mówi po niemiecku? Mam list z Berlina.", ok=False,
    v=["Chi di voi parla tedesco? Ho una lettera da Berlino."],
    hint="Po polsku „z was”. Czy chodzi tu o czyjś dom?",
    l1="Po polsku „kto z was”, po włosku *chi tra voi* albo *chi di voi*, nie *da voi*.", th="biuro"))
A(I("PS", "tra.group", "Mówisz koledze coś w zaufaniu. Poproś, żeby to zostało między wami.\n(cosa / restare / noi)",
    "Per favore, questa cosa resta tra noi.",
    "W zaufaniu, w małej grupie → *tra noi* (też *tra di noi*).",
    "Proszę, ta sprawa zostaje między nami.",
    v=["Questa cosa resta tra noi, per favore.", "Per favore, questa cosa resta tra di noi.",
       "Questa cosa resta tra di noi, per favore.", "Questa cosa resta tra noi.", "Questa cosa resta tra di noi.",
       "Per favore, questa cosa rimane tra noi.", "Questa cosa rimane tra noi.", "Mi raccomando, questa cosa resta tra noi."],
    hint="Kto ma znać tę sprawę? Tylko wy dwaj.", th="praca"))
A(I("PS", "tra.group", "Opowiadasz o pracy. Powiedz, że wśród twoich kolegów nikt nie mówi po niemiecku.\n(colleghi / nessuno / parlare / tedesco)",
    "Tra i miei colleghi nessuno parla tedesco.",
    "„Wśród” to *tra*: *tra i miei colleghi*. Możesz też powiedzieć *nessuno dei miei colleghi*.",
    "Wśród moich kolegów nikt nie mówi po niemiecku.",
    v=["Nessuno tra i miei colleghi parla tedesco.", "Tra i miei colleghi nessuno parla il tedesco.",
       "Nessuno dei miei colleghi parla tedesco.", "Tra i colleghi nessuno parla tedesco.",
       "Tra i miei colleghi nessuno sa parlare tedesco."],
    hint="Polskie „wśród” ma tylko jeden włoski odpowiednik w tej lekcji.", th="praca"))
A(I("CT", "tra.group", "Questo segreto resta ___ noi: non dirlo a nessuno.\nSabato la festa è ___ noi: abbiamo una terrazza grande.",
    "tra | da",
    "Tajemnica w waszej grupie → *tra noi*. Impreza w waszym domu → *da noi*.",
    "Ta tajemnica zostaje między nami: nikomu nie mów. / W sobotę impreza jest u nas: mamy duży taras.",
    v=["tra di | da"], hint="W którym zdaniu chodzi o dom, a w którym o zaufanie?",
    l1="Po polsku „między nami” i „u nas”, po włosku *tra noi* i *da noi*.", th="rodzina"))

# ---------- tra.range ----------
A(I("GF", "tra.range", "Il negozio è chiuso ___ l'una e le quattro, tutti i giorni.", "tra",
    "Przedział od jednej godziny do drugiej → *tra l'una e le quattro*.",
    "Sklep jest zamknięty między pierwszą a czwartą, codziennie.",
    hint="Ile godzin stoi po luce i jak są połączone?", th="zakupy"))
A(I("GF", "tra.range", "Ci vediamo ___ mezzogiorno in piazza, va bene?", "a",
    "Jedna godzina → *a mezzogiorno* (lekcja 2). *Tra* potrzebuje dwóch punktów: *tra mezzogiorno e l'una*.",
    "Spotykamy się w południe na placu, dobrze?", v=["verso"],
    hint="Ile godzin podaje to zdanie?", th="miasto"))
A(I("MC", "tra.range", "Arrivo ___ maggio e giugno, ma non so ancora il giorno esatto.", "tra",
    "Dwa miesiące jako granice → *tra maggio e giugno*. Jeden miesiąc to *a maggio* albo *in maggio*.",
    "Przyjadę między majem a czerwcem, ale jeszcze nie znam dokładnego dnia.", opts=["tra", "a", "in"],
    hint="Ile miesięcy wymienia zdanie?", th="podróże"))
A(I("SF", "tra.range", "Il corriere passa domani tra le dieci e mezzogiorno.",
    "Il corriere passa domani tra le dieci e mezzogiorno.",
    "Zdanie jest poprawne: przedział godzin → *tra le dieci e mezzogiorno*. *Mezzogiorno* nie ma rodzajnika.",
    "Kurier przyjedzie jutro między dziesiątą a południem.", ok=True,
    hint="Sprawdź słowo, które łączy dwie godziny.", th="zakupy"))
A(I("SF", "tra.range", "Passo da te stasera tra le sei a le sette.", "Passo da te stasera tra le sei e le sette.",
    "Dwie godziny łączy *e* → *tra le sei e le sette*. Polskie „między szóstą a siódmą” kusi, żeby wstawić *a*.",
    "Wpadnę do ciebie dziś wieczorem między szóstą a siódmą.", ok=False,
    hint="Po polsku „między X a Y”. Czy po włosku też jest tam *a*?",
    l1="Po polsku „między szóstą a siódmą”, po włosku *tra le sei e le sette*.", th="rodzina"))
A(I("PS", "tra.range", "Kurier pyta, kiedy może przyjść. Odpowiedz, że jutro między dziewiątą a dziesiątą.\n(venire / domani / nove / dieci)",
    "Può venire domani tra le nove e le dieci.",
    "Przedział godzin → *tra le nove e le dieci*. Przed godziną stoi rodzajnik *le*.",
    "Może pan przyjść jutro między dziewiątą a dziesiątą.",
    v=["Domani tra le nove e le dieci.", "Venga domani tra le nove e le dieci.", "Può venire tra le nove e le dieci domani.",
       "Puoi venire domani tra le nove e le dieci.", "Domani può venire tra le nove e le dieci."],
    hint="Dwie godziny jako granice. Jakim słowem je połączysz?", th="zakupy"))
A(I("CT", "tra.range", "Ti chiamo ___ mezzogiorno e l'una, dopo la riunione.\nTi chiamo ___ mezzogiorno in punto, prima di pranzo.",
    "tra | a",
    "Dwie godziny jako granice → *tra mezzogiorno e l'una*. Jedna dokładna godzina → *a mezzogiorno*.",
    "Zadzwonię między dwunastą a pierwszą, po zebraniu. / Zadzwonię dokładnie w południe, przed obiadem.",
    hint="Ile godzin podaje każde zdanie?", th="praca"))

# ---------- tra.pron ----------
A(I("MC", "tra.pron", "C'è sempre stata una bella amicizia ___ me e mio fratello.", "tra",
    "Relacja dwóch osób → *tra me e mio fratello*. *Con* wymagałoby jednej osoby: *un'amicizia con mio fratello*.",
    "Między mną a moim bratem zawsze była piękna przyjaźń.", opts=["tra", "con", "di"],
    hint="Ile osób stoi po luce?", th="rodzina"))
A(I("SF", "tra.pron", "Tra me e Luca non ci sono segreti.", "Tra me e Luca non ci sono segreti.",
    "Zdanie jest poprawne: po przyimku stoi *me*, nie *io* → *tra me e Luca*.",
    "Między mną a Lucą nie ma tajemnic.", ok=True,
    hint="Po przyimku: *io* czy *me*?", th="rodzina"))
A(I("SF", "tra.pron", "Tra me a mia sorella ci sono solo due anni di differenza.",
    "Tra me e mia sorella ci sono solo due anni di differenza.",
    "Dwie osoby łączy *e* → *tra me e mia sorella*. *A* to kalka z polskiego „między mną a siostrą”.",
    "Między mną a moją siostrą są tylko dwa lata różnicy.", ok=False,
    hint="Przeczytaj słowo między *me* a *mia sorella*.",
    l1="Po polsku „między mną a siostrą”, po włosku *tra me e mia sorella*.", th="rodzina"))
A(I("PS", "tra.pron", "Opowiadasz o bracie. Powiedz, że między wami jest pięć lat różnicy.\n(fratello / cinque anni / differenza)",
    "Tra me e mio fratello ci sono cinque anni di differenza.",
    "Dwie osoby, w tym ty → *tra me e mio fratello*: zaimek *me* i spójnik *e*.",
    "Między mną a moim bratem jest pięć lat różnicy.",
    v=["Ci sono cinque anni di differenza tra me e mio fratello.", "Tra me e mio fratello c'è una differenza di cinque anni.",
       "C'è una differenza di cinque anni tra me e mio fratello.", "Tra me e mio fratello ci sono cinque anni di differenza d'età.",
       "Tra mio fratello e me ci sono cinque anni di differenza."],
    hint="Po przyimku stoi zaimek. Który: *io* czy *me*? I czym połączysz dwie osoby?",
    l1="Po polsku „między mną a bratem”, po włosku *tra me e mio fratello*.", th="rodzina"))

# ---------- tra.choice ----------
A(I("GF", "tra.choice", "Ci vediamo ___ tre settimane, dopo le vacanze.", "fra",
    "Czas do spotkania → *fra tre settimane*. *Tra* też jest poprawne, ale *fra tre* brzmi lepiej.",
    "Widzimy się za trzy tygodnie, po wakacjach.",
    hint="Spotkanie jest teraz czy po tych tygodniach?", l1=Z, th="czas wolny"))
A(I("MC", "tra.choice", "Il film comincia ___ tre minuti, spegni il telefono.", "fra",
    "Czas do początku filmu → *fra tre minuti* (lepiej brzmi niż *tra tre*). *Per* mówi, jak długo coś trwa.",
    "Film zaczyna się za trzy minuty, wyłącz telefon.", opts=["fra", "per", "da"],
    hint="Film już trwa czy jeszcze się nie zaczął?", l1=Z, th="kultura"))
A(I("SF", "tra.choice", "Tra tre anni mia figlia finisce l'università.", "Tra tre anni mia figlia finisce l'università.",
    "Zdanie jest poprawne. *Fra tre anni* brzmi lepiej, ale *tra tre anni* nie jest błędem.",
    "Za trzy lata moja córka kończy studia.", ok=True,
    hint="Czy powtórzone brzmienie to błąd gramatyczny?", th="rodzina"))
A(I("PS", "tra.choice", "Opowiadasz o córce. Powiedz, że za trzy lata skończy szkołę.\n(figlia / finire / scuola / tre anni)",
    "Mia figlia finisce la scuola fra tre anni.",
    "Czas do zdarzenia → *fra tre anni*. *Tra tre anni* też jest poprawne, tylko gorzej brzmi.",
    "Moja córka skończy szkołę za trzy lata.",
    v=["Fra tre anni mia figlia finisce la scuola.", "Mia figlia finirà la scuola fra tre anni.",
       "Fra tre anni mia figlia finirà la scuola."],
    hint="Po polsku „za trzy lata”. Który z dwóch synonimów brzmi lepiej przed *tre*?", l1=Z, th="szkoła"))

# ---------- q.fra ----------
A(I("SI", "q.fra", "Fra quanto arriva il treno?\nO co pyta ta osoba?", "za ile minut przyjedzie pociąg",
    "*Fra quanto?* to „za ile?”: czas, który zostało czekać.",
    "Za ile przyjedzie pociąg?", opts=["za ile minut przyjedzie pociąg", "ile trwa podróż pociągiem", "od kiedy pociąg stoi na stacji"],
    hint="Przyimek na początku pytania liczy czas do przodu czy wstecz?", th="podróże"))
A(I("GF", "q.fra", "___ quanto tempo vivi in questa città? Ti piace?", "Da",
    "Pytasz o czas od początku do dziś → *Da quanto tempo vivi qui?* (lekcja 3). *Fra quanto* pyta o przyszłość.",
    "Od jak dawna mieszkasz w tym mieście? Podoba ci się?",
    hint="Ta osoba już tu mieszka czy dopiero się przeprowadzi?", th="miasto"))
A(I("MC", "q.fra", "___ quanto parte il prossimo treno per Milano?", "Fra",
    "„Za ile?” → *Fra quanto parte?* *Da quanto* pyta o czas od przeszłości, *in quanto* – ile coś trwa.",
    "Za ile odjeżdża następny pociąg do Mediolanu?", opts=["Fra", "Da", "In", "Per"],
    hint="Pociąg jeszcze stoi. O co pytasz: kiedy odjedzie czy ile jedzie?", l1="Po polsku „za ile?”, po włosku *fra quanto?*, nie *per quanto?*.", th="podróże"))
A(I("MC", "q.fra", "___ quanto tempo resti a Napoli? Una settimana?", "Per",
    "Pytasz, jak długo coś potrwa → *Per quanto tempo resti?* (albo bez przyimka). *Fra quanto* pyta, kiedy coś się zacznie.",
    "Na jak długo zostajesz w Neapolu? Na tydzień?", opts=["Per", "Fra", "Da"], v=["Ø"],
    hint="Odpowiedź „tydzień” mówi, kiedy, czy jak długo?", th="podróże"))
A(I("SF", "q.fra", "Per quanto arriva l'autobus? Sono qui da mezz'ora.", "Fra quanto arriva l'autobus? Sono qui da mezz'ora.",
    "„Za ile?” → *Fra quanto arriva?* *Per quanto* pyta, jak długo coś trwa. *Da mezz'ora* jest dobrze.",
    "Za ile przyjedzie autobus? Jestem tu od pół godziny.", ok=False,
    hint="Pytasz, jak długo autobus będzie jechał, czy kiedy przyjedzie?",
    l1="Po polsku „za ile?”, po włosku *fra quanto?*: polskie „za” kusi, żeby dać *per*.", th="miasto"))
A(I("SF", "q.fra", "Da quanto tempo aspetti l'autobus? Sei qui da molto?", "Da quanto tempo aspetti l'autobus? Sei qui da molto?",
    "Zdanie jest poprawne: czekasz od jakiegoś czasu do teraz → *Da quanto tempo aspetti?*",
    "Od jak dawna czekasz na autobus? Długo tu jesteś?", ok=True,
    hint="Czekanie zaczęło się wcześniej i trwa teraz.", th="miasto"))
A(I("PS", "q.fra", "Czekasz z Włochem na przystanku. Zapytaj, za ile przyjedzie autobus.\n(arrivare / autobus / quanto)",
    "Fra quanto arriva l'autobus?",
    "„Za ile?” → *Fra quanto arriva l'autobus?* Przyimek stoi na początku pytania.",
    "Za ile przyjedzie autobus?",
    v=["Fra quanto tempo arriva l'autobus?", "Scusi, fra quanto arriva l'autobus?", "L'autobus fra quanto arriva?",
       "Fra quanti minuti arriva l'autobus?"],
    hint="Pytasz o czas, który zostało czekać. Gdzie po włosku stoi przyimek w pytaniu?", l1=Z, th="miasto"))
A(I("PS", "q.fra", "Pytasz nową koleżankę, od jak dawna mieszka w Mediolanie.\n(abitare / Milano / quanto)",
    "Da quanto tempo abiti a Milano?",
    "Od początku do dziś → *Da quanto tempo abiti a Milano?* *Fra quanto* pytałoby o przyszłość.",
    "Od jak dawna mieszkasz w Mediolanie?",
    v=["Da quanto abiti a Milano?", "Da quanto tempo vivi a Milano?", "Da quanto tempo abiti qui a Milano?"],
    hint="Koleżanka już tam mieszka. Liczysz czas do przodu czy wstecz?", th="miasto"))
A(I("CT", "q.fra", "___ quanto arriva Paolo? Devo ancora preparare la cena.\n___ quanto tempo resta Paolo? Devo preparare il letto per lui.",
    "Fra | Per",
    "Kiedy przyjedzie → *Fra quanto?* Jak długo zostanie → *Per quanto tempo?* (albo bez przyimka).",
    "Za ile przyjedzie Paolo? Muszę jeszcze przygotować kolację. / Na jak długo zostaje Paolo? Muszę mu przygotować łóżko.",
    v=["Fra | Ø"], hint="W pierwszym zdaniu Paola jeszcze nie ma, w drugim pytasz o długość pobytu.", th="dom"))
