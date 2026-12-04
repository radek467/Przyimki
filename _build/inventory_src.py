# -*- coding: utf-8 -*-
"""Single source of truth for the Stage 1 inventory (BUILD_PLAN.md §8).
Edit data here, then run make_inventory.py. Never edit the generated files by hand.

Formats (all '|'-separated, one record per line):
LESSONS : id | module | title_pl | kind | level | flags(comma) | needs(comma)
CASES   : case_id | lesson | label_pl | example_it | csets(comma) | flags(comma: si,pl) | gt(comma rule ids)
          csets = confusion sets (competitors that compete for the same slot, GRM-08); every cset needs >=2 cases
          across the course, or the case needs flag solo:<reason>.
PAIRS   : id | lesson | construction | type(v|adj|n|loc|phr) | slug(Treccani) | pl_gloss | pl_gov | congruent(y|n|p) | node | syn_group | csets
DRIP    : lesson | set | member
"""

MODULES = {
    "M1": "Podstawy: znaczenia prostych przyimków",
    "M2": "Przyimki zlane z rodzajnikiem",
    "M3": "Miejsce i kierunek",
    "M4": "Czas",
    "M5": "Inne znaczenia",
    "M6": "Czasowniki + przyimek",
    "M7": "Przymiotniki i rzeczowniki + przyimek",
    "M8": "Przyimek + bezokolicznik",
    "M9": "Zaimki z przyimkiem: ci, ne, cui",
    "M10": "Wyrażenia przyimkowe",
    "M11": "Polskie pułapki i całość",
}

LESSONS = """
L01|M1|Czym jest przyimek + di|rule|A1|ind|
L02|M1|a|rule|A1|si|L01
L03|M1|da|rule|A1|si|L01
L04|M1|in|rule|A1||L01
L05|M1|con|rule|A1||L01
L06|M1|su|rule|A2||L01
L07|M1|per|rule|A1||L01
L08|M1|tra / fra|rule|A2|si,W|L01
L09|M1|Powtórka M1: dziewięć przyimków razem|rule|A2|CP|L02,L03,L04,L05,L06,L07,L08
L10|M2|a i di zlane z rodzajnikiem|rule|A2|ind|L09
L11|M2|da i in zlane z rodzajnikiem|rule|A2|ind|L10
L12|M2|su, con i tabela zbiorcza|rule|A2||L11
L13|M2|Kiedy rodzajnik znika, a kiedy jest|rule|A2|CP,W|L12
L14|M3|Miasta, kraje, regiony i wyspy|rule|A2|ind|L13
L15|M3|Typowe miejsca: a casa, in ufficio, al bar|mixed|A2||L14
L16|M3|da + osoba, sklep, firma|rule|A2|si|L14
L17|M3|Pochodzenie i droga|rule|A2|si|L16
L18|M3|Stan, ruch i kierunek w jednym zdaniu|mixed|B1||L17,L15
L19|M3|Powtórka M3|rule|B1|CP,W|L18
L20|M4|Punkt w czasie|rule|A2|ind|L13
L21|M4|Trwanie, początek, termin|rule|B1|ind,si|L20
L22|M4|Od … do …|rule|A2||L21
L23|M4|Powtórka M4 i polskie za, od, do, przez, w|rule|B1|CP,W|L22
L24|M5|Sposób i środek|mixed|B1||L23
L25|M5|Stałe wyrażenia z przyimkiem: di solito, per fortuna, in ritardo|lexical|A2||L24
L26|M5|Przyczyna i cel|rule|B1|ind|L25
L27|M5|Materiał, zawartość, przeznaczenie|rule|B1|ind,si|L26
L28|M5|Sprawca, cecha, miara, cena|rule|B1||L27
L29|M5|Partytyw i porównanie|rule|B1|CP,W|L28
L30|M6|Gdzie polski ma przyimek, a włoski nie|lexical|A2||L29
L31|M6|Czasowniki + a (osoba)|lexical|A2||L30
L32|M6|Czasowniki + a (rzecz, czynność)|lexical|B1||L31
L33|M6|Czasowniki + di (I)|lexical|B1||L32
L34|M6|Czasowniki + di (II): uczucia i stany|lexical|B1||L33
L35|M6|Czasowniki + da, in, su, con|lexical|B1||L34
L36|M6|Ten sam czasownik, różne przyimki|lexical|B1||L35
L37|M6|Czasowniki ruchu i przyimki|lexical|B1||L36
L38|M6|Powtórka M6|lexical|B1|CP,W|L37
L39|M7|Przymiotniki + di|lexical|B1||L38
L40|M7|Przymiotniki + a, da, con, in|lexical|B1||L39
L41|M7|Rzeczowniki + przyimek|lexical|B1||L40
L42|M7|Powtórka M7|lexical|B1|CP,W|L41
L43|M8|Bezokolicznik bez przyimka|lexical|B1||L42
L44|M8|a + bezokolicznik|lexical|B1||L43
L45|M8|di + bezokolicznik|lexical|B1||L44
L46|M8|a, di i bez przyimka razem|lexical|B1||L45
L47|M8|per, da, senza, prima di, dopo + bezokolicznik|rule|B1|CP,W|L46
L48|M9|ci zamiast a / in / su + miejsce lub rzecz|rule|B1|ind,si|L47
L49|M9|ne zamiast di / da + coś|rule|B1|si|L48
L50|M9|Zaimek względny z przyimkiem: a cui, di cui, in cui, con cui|rule|B1|ind|L49
L51|M9|il quale z przyimkiem, dove czy in cui, powtórka M9|rule|B1|CP,W|L50
L52|M10|Przyczyna, temat, podstawa, wyjątek (I)|lexical|B1||L51
L53|M10|Odniesienia i porównania (II)|lexical|B1||L52
L54|M10|Formalne i abstrakcyjne (III)|lexical|B1|CP,W|L53
L55|M11|Polskie do, z, u, od, dla|rule|B1||L54
L56|M11|Polskie w, na, o, za, przez|rule|B1||L55
L57|M11|Polskie bez, według, mimo, dzięki, podczas, z powodu|rule|B1||L56
L58|M11|Całość I: wszystkie moduły razem|rule|B1|W|L57
L59|M11|Całość II: błędy, które ci zostały|rule|B1||L58
L60|M11|Test końcowy, część 1|test|B1|FINAL|L59
L61|M11|Test końcowy, część 2 i plan dalszej nauki|test|B1|FINAL|L60
""".strip().splitlines()

# case_id | lesson | label | example | csets | flags | gt
CASES = """
di.poss|L01|di: posiadanie i należenie|la macchina di Luca|DI-SPEC|pl|R-DI
di.spec|L01|di: określenie (rzeczownik + di + rzeczownik)|la porta di casa|DI-SPEC|pl|R-DI
di.pron|L01|di + zaimek: o kim jest zdjęcie, opowieść (una foto di lui)|una foto di lui|DI-SPEC|pl|R-DI
di.org|L01|essere di + miasto (skąd jestem)|Sono di Cracovia.|ORIGIN||R-DI
di.q|L01|Di dove sei? (pytanie o pochodzenie)|Di dove è Marta?|ORIGIN||R-DI
di.mat|L01|di + materiał|una borsa di pelle|MAT|pl|R-DI
di.cont|L01|di + zawartość i ilość|un bicchiere d'acqua|CONT|pl|R-DI
di.elis|L01|elizja: d' przed samogłoską|un po' d'acqua|EUPH||R-DI
q.di.chi|L01|pytanie: Di chi è? (czyje to jest?)|Di chi è questa borsa?|Q-PREP,DI-SPEC|pl|R-DI,R-Q
a.city|L02|a + miasto (kierunek)|Vado a Roma.|PLACE-GEO,DIR|pl|R-A
a.stay|L02|a + miasto (stan: gdzie jestem)|Abito a Torino.|PLACE-GEO|pl|R-A
a.fixed|L02|a casa, a scuola, a letto|Sono a casa.|HOME-PLACE||R-A
a.io|L02|a + osoba (dopełnienie dalsze)|Scrivo a Marta.|INDIRECT|pl|R-A
a.hour|L02|a + godzina|Mi alzo alle sette.|TIME-PT||R-A
a.age|L02|a + wiek|a vent'anni|TIME-PT||R-A
a.ed|L02|ad przed a- (ad Alberto); a Alberto też poprawne|ad Alberto|EUPH||R-A
a.meal|L02|a colazione, a pranzo, a cena|a pranzo|TIME-PT||R-A
q.a|L02|pytania: A che ora? A chi?|A che ora parte il treno? / A chi scrivi?|Q-PREP,TIME-PT,INDIRECT|pl|R-A,R-Q
da.org|L03|venire da (pochodzenie)|Vengo da Milano.|ORIGIN|pl,si|R-DA
da.pers|L03|da + osoba (gdzie / dokąd: u kogoś)|Vado da Marco.|PERSON|pl,si|R-DA
da.pers.pron|L03|da me, da te, da noi|Vieni da me?|PERSON|pl|R-DA
da.since.dur|L03|da + czas trwania (od dwóch lat)|Abito qui da due anni.|TIME-DUR|pl,si|R-DA
da.since.date|L03|da + punkt początku (od poniedziałku)|Lavoro qui da lunedì scorso.|TIME-DUR|pl,si|R-DA
da.adv|L03|da qui, da lì, da dove|Da dove vieni?|ADV-LOC,ORIGIN||R-DA
da.quando|L03|da quando? (od kiedy)|Da quando studi italiano?|TIME-DUR|pl|R-DA
da.bambino|L03|da bambino, da piccolo|Da piccola vivevo a Roma.|TIME-DUR||R-DA
q.da|L03|pytania: Da dove? Da quanto tempo?|Da quanto tempo abiti qui?|Q-PREP,TIME-DUR,ORIGIN|pl|R-DA,R-Q
in.country|L04|in + kraj|Vivo in Italia.|PLACE-GEO|pl|R-IN
in.region|L04|in + region|Vado in Toscana.|PLACE-GEO|pl|R-IN
in.room|L04|in + pomieszczenie (in cucina)|È in cucina.|PLACE-INSIDE|pl|R-IN
in.vehicle|L04|in treno, in macchina, in bici|Viaggio in treno.|VEHICLE|pl|R-IN
in.month|L04|in + miesiąc (in maggio, też a maggio)|Parto in maggio. / Parto a maggio.|TIME-PT|pl|R-IN
in.season|L04|in + pora roku|in estate|TIME-PT||R-IN
in.within|L04|in + czas wykonania (w dwie godziny)|Finisco in due ore.|TIME-DUR|pl|R-IN
in.lang|L04|in + język|Scrivo in italiano.|LANG|pl|R-IN
q.in|L04|pytania: In che anno? In quale città?|In che anno sei nato?|Q-PREP,TIME-PT|pl|R-IN,R-Q
con.comp|L05|con + osoba (towarzystwo)|Esco con Marta.|COMP|pl|R-CON
con.pron|L05|con me, con te, con lui|Vieni con me?|COMP||R-CON
con.instr|L05|con + narzędzie|Scrivo con la penna.|INSTR|pl|R-CON
con.manner|L05|con + sposób (con calma)|con piacere|MANNER||R-CON
con.food|L05|con + składnik (pasta con il pesto)|la pasta con il pesto|FOOD|pl|R-CON
con.circ|L05|con + okoliczność (con questo caldo)|Con questo caldo non esco.|CAUSE||R-CON
con.quant|L05|con + kwota lub środek (con dieci euro)|Con dieci euro compro il pane.|INSTR||R-CON
con.help|L05|con + pomoc (con l'aiuto di)|con l'aiuto di un amico|INSTR||R-CON
q.con|L05|pytania: Con chi? Con che cosa?|Con chi vai al cinema?|Q-PREP,COMP|pl|R-CON,R-Q
su.surface|L06|su + powierzchnia (sul tavolo)|Il libro è sul tavolo.|ON|pl|R-SU
su.topic|L06|su + temat (un libro su Verdi)|un film sulla guerra|TOPIC|pl|R-SU
su.media|L06|su internet, su Instagram, sul giornale|L'ho letto su internet.|MEDIA,ON|pl|R-SU
su.ratio|L06|su + ułamek (tre su cinque)|Tre su cinque sono d'accordo.|QUANT||R-SU
su.place|L06|su + miejsce (sul balcone, sulla spiaggia)|Siamo sulla spiaggia.|ON,PLACE-INSIDE|pl|R-SU
su.road|L06|su + droga lub planeta jako powierzchnia (sulla strada, sulla Terra)|C'è ghiaccio sulla strada.|ON||R-SU
su.vehicle|L06|su + pojazd (sull'autobus)|Sono sull'autobus.|VEHICLE|pl|R-SU
q.su|L06|pytanie: Su che cosa? (o czym jest książka?)|Su quale argomento scrivi la tesi?|Q-PREP,TOPIC||R-SU,R-Q
per.dest|L07|per + kierunek (un treno per Roma)|Parto per Milano.|DIR|pl|R-PER
per.rec|L07|per + odbiorca (un regalo per te)|un regalo per te|INDIRECT|pl|R-PER
per.dur|L07|per + czas trwania (per tre ore)|Studio per tre ore.|TIME-DUR|pl|R-PER
per.thank|L07|grazie per…|Grazie per l'aiuto.|CAUSE|pl|R-PER
per.opin|L07|per me, per te (moim zdaniem)|Per me ha ragione Marco.|OPINION||R-PER
per.chan|L07|per telefono, per email, per posta|Ti scrivo per email.|MEANS|pl|R-PER
per.cent|L07|per cento|dieci per cento|QUANT||R-PER
q.per|L07|pytania: Per chi? Per quanto tempo?|Per quanto tempo resti a Roma?|Q-PREP,TIME-DUR,INDIRECT|pl|R-PER,R-Q
tra.pos|L08|tra/fra + położenie|tra le due case|BETWEEN||R-TRA
tra.fut|L08|fra due giorni (za dwa dni)|Parto fra due giorni.|TIME-DUR|pl,si|R-TRA
tra.group|L08|fra amici, tra noi|Resta fra noi.|BETWEEN||R-TRA
tra.range|L08|tra le otto e le nove|Vengo tra le otto e le nove.|BETWEEN,RANGE||R-TRA
tra.pron|L08|tra me e te|Tra me e te c'è un accordo.|BETWEEN||R-TRA
tra.choice|L08|tra czy fra? (to samo, dbaj o brzmienie)|fra tre anni / tra fratelli|BETWEEN||R-TRA
q.fra|L08|pytanie: Fra quanto? (za ile?)|Fra quanto arriva l'autobus?|Q-PREP,TIME-DUR|pl|R-TRA,R-Q
art.choice|L10|wybór rodzajnika (il, lo, l', la, i, gli, le)|lo zaino, l'amico, gli studenti|ART||R-ART
a.art.sg.m|L10|a + il, lo, l' → al, allo, all'|Vado al mare.|ART|pl,si|R-ART
a.art.sg.f|L10|a + la, l' → alla, all'|Vado alla stazione.|ART|pl|R-ART
a.art.pl|L10|a + i, gli, le → ai, agli, alle|Telefono agli amici.|ART|pl|R-ART
di.art.sg.m|L10|di + il, lo, l' → del, dello, dell'|il libro del professore|ART|pl|R-ART
di.art.sg.f|L10|di + la, l' → della, dell'|la casa della nonna|ART|pl|R-ART
di.art.pl|L10|di + i, gli, le → dei, degli, delle|i figli dei vicini|ART|pl|R-ART
da.art.sg.m|L11|da + il, lo, l' → dal, dallo, dall'|Torno dal lavoro.|ART|pl|R-ART
da.art.sg.f|L11|da + la, l' → dalla, dall'|Vengo dalla Polonia.|ART|pl|R-ART
da.art.pl|L11|da + i, gli, le → dai, dagli, dalle|Vado dai nonni.|ART|pl|R-ART
in.art.sg.m|L11|in + il, lo, l' → nel, nello, nell'|nel giardino|ART|pl|R-ART
in.art.sg.f|L11|in + la, l' → nella, nell'|nella borsa|ART|pl|R-ART
in.art.pl|L11|in + i, gli, le → nei, negli, nelle|negli Stati Uniti|ART|pl|R-ART
in.art.year|L11|nel 2024, nel mese di maggio|Sono nato nel 1990.|ART||R-ART
su.art.sg.m|L12|su + il, lo, l' → sul, sullo, sull'|sul tavolo|ART|pl|R-ART
su.art.sg.f|L12|su + la, l' → sulla, sull'|sulla sedia|ART|pl|R-ART
su.art.pl|L12|su + i, gli, le → sui, sugli, sulle|sugli scaffali|ART|pl|R-ART
con.art|L12|con il / col, con i / coi (obie formy są częste)|con il cane|ART||R-ART
art.mix|L12|tabela zbiorcza: 5 przyimków × rodzajniki|dal medico / nel cassetto / sul treno|ART|pl|R-ART
art.mix.contrast|L12|del / dal / nel: który przyimek tu?|le chiavi della macchina / scendo dalla macchina / nella macchina|ART||R-ART
art.place.nopart|L13|bez rodzajnika: in Italia, in casa, a scuola|Vivo in Italia.|ART-USE||R-ART-USE
art.place.part|L13|z rodzajnikiem: negli Stati Uniti, nella Roma antica|Vado negli Stati Uniti.|ART-USE|pl|R-ART-USE
art.poss|L13|a mia madre / alla mia amica|Scrivo a mia madre.|ART-USE|pl|R-ART-USE
art.partitive|L13|del pane, dello zucchero, degli amici|Vorrei del pane.|ART-USE,PART||R-ART-USE
art.lang|L13|in italiano / nell'italiano di Roma|Parlo in italiano.|ART-USE,LANG||R-ART-USE
art.person|L13|da Marco / dal medico|Vado da Marco, dal dentista.|ART-USE||R-ART-USE
art.date|L13|il 5 maggio, dal 5 al 10|Parto il 5 maggio.|ART-USE||R-ART-USE
geo.city.country|L14|a + miasto, in + kraj|Vivo a Napoli, in Italia.|PLACE-GEO,GEO-ISLAND|pl|R-GEO
geo.region|L14|in + region; na północy → nel Nord / al Nord|in Toscana, nel Nord|PLACE-GEO|pl|R-GEO
geo.continent|L14|in + kontynent|in Europa|PLACE-GEO||R-GEO
geo.plural|L14|kraje w liczbie mnogiej (negli Stati Uniti)|Vado nelle Filippine.|PLACE-GEO,ART-USE|pl|R-GEO
geo.island.small|L14|a + wiele wysp, zwłaszcza małych (a Capri, a Cuba): tendencja, nie reguła|Vado a Capri.|GEO-ISLAND|pl|R-GEO
geo.island.big|L14|in + duża wyspa (in Sicilia)|Vivo in Sardegna.|GEO-ISLAND|pl|R-GEO
geo.modified|L14|miasto z określeniem (nella Roma antica)|nella Parigi del 1900|PLACE-GEO,ART-USE||R-GEO
geo.origin|L14|vengo da + kraj|Vengo dalla Germania.|ORIGIN|pl|R-GEO
place.a.pattern|L15|a casa, a scuola, a lezione, a letto|Sono a scuola.|HOME-PLACE||R-PLACE
place.in.pattern|L15|in ufficio, in banca, in campagna|Lavoro in banca.|PLACE-INSIDE||R-PLACE
place.art.pattern|L15|al bar, al cinema, alla stazione|Sono al bar.|PLACE-ART||R-PLACE
place.a.in.contrast|L18|a scuola / in classe, al bar / in biblioteca|Sono a scuola, in classe.|HOME-PLACE,PLACE-INSIDE,PLACE-ART|pl|R-PLACE
place.street|L15|ulica i plac: in via Roma, in piazza|Abito in via Garibaldi, vicino a piazza Duomo.|PLACE-INSIDE,ON|pl|R-PLACE
da.pers.name|L16|da + imię (da Marco)|Vado da Marco.|PERSON|pl|R-DA
da.pers.prof|L16|dal medico, dalla dentista|Vado dal medico.|PERSON|pl|R-DA
da.pers.shop|L16|dal panettiere, dal parrucchiere|Compro il pane dal panettiere.|PERSON|pl|R-DA
da.pers.family|L16|dai nonni, dai miei genitori|Sto dai miei genitori.|PERSON|pl|R-DA
da.pers.at|L16|sto da Marco (jestem u Marka)|Questa sera sto da Marco.|PERSON|pl|R-DA
da.vs.a|L16|da Marco / a casa di Marco|Vado da Marco / a casa di Marco.|PERSON,DIR||R-DA
da.pers.come|L16|venire da + osoba (przyjdę do ciebie)|Vengo da te alle otto.|PERSON|pl|R-DA
di.vs.da.org|L17|sono di Roma / vengo da Roma|Sono di Roma, vengo da Roma.|ORIGIN|pl|R-DI,R-DA
da.a.range|L17|da Roma a Milano|Da Roma a Milano ci vogliono tre ore.|RANGE||R-DA
per.pass|L17|passare per Firenze, per la strada|Il treno passa per Firenze.|PATH|pl|R-PER
attraverso|L17|attraverso il parco|Passo attraverso il parco.|PATH||R-PATH
lungo|L17|lungo il fiume|Cammino lungo il fiume.|PATH||R-PATH
motion.state|L18|essere a / in oraz andare a / in|Sono a Roma, vado a Roma.|PLACE-GEO,DIR,STATE-MOTION|pl|R-GEO
arrivare.ain|L18|arrivare a Roma, arrivare in Italia|Arrivo a Roma domani.|DIR,PLACE-GEO||R-GEO
q.place.mix|L18|Dove? Di dove? Da dove? (gdzie, skąd jesteś, skąd przychodzisz)|Di dove sei? / Da dove vieni adesso?|Q-PREP,ORIGIN,STATE-MOTION|pl|R-GEO,R-Q
a.pass.time|L20|a Natale, a Pasqua, a mezzanotte|A Natale vado dai nonni.|TIME-PT||R-TIME
in.year|L20|nel 2024, nel Novecento|Sono nato nel 1990.|TIME-PT|pl|R-TIME
di.parts|L20|di mattina, di sera, di notte (zwyczajowo)|Di sera studio.|TIME-PT|pl|R-TIME
in.part|L20|nel pomeriggio (dziś) / il pomeriggio, di pomeriggio (zwykle)|Nel pomeriggio ho una lezione.|TIME-PT|pl|R-TIME
a.hour.rev|L20|alle otto, a mezzogiorno|Alle otto parto.|TIME-PT||R-TIME
art.date.time|L20|il 5 maggio, nel mese di maggio|Il 5 maggio parto.|TIME-PT||R-TIME
in.season.rev|L20|in primavera, in estate|In estate vado al mare.|TIME-PT||R-TIME
day.noprep|L20|dni tygodnia bez przyimka: lunedì (w ten poniedziałek) / il lunedì (w poniedziałki)|Lunedì vado dal dentista. / Il lunedì lavoro a casa.|TIME-PT,PL-W|pl|R-TIME
da.dur.rev|L21|da due anni|Studio italiano da due anni.|TIME-DUR|pl,si|R-TIME
per.dur.rev|L21|per due anni|Ho vissuto a Roma per due anni.|TIME-DUR|pl,si|R-TIME
in.dur.rev|L21|in due ore (w ciągu)|Finisco in due ore.|TIME-DUR|pl|R-TIME
fra.fut.rev|L21|fra due ore (za dwie godziny)|Arrivo fra due ore.|TIME-DUR|pl,si|R-TIME
fa.ago|L21|due anni fa (temu)|Sono arrivato due anni fa.|TIME-DUR|pl|R-TIME
per.plan|L21|per + planowany czas (prenotare per due notti)|Ho prenotato per due notti.|TIME-DUR|pl|R-TIME
q.time.mix|L21|Da quanto tempo? Per quanto tempo? Fra quanto? Quanto tempo fa?|Da quanto tempo lavori qui?|Q-PREP,TIME-DUR|pl|R-TIME,R-Q
dalle.alle|L22|dalle nove alle cinque|Lavoro dalle nove alle cinque.|RANGE|pl|R-TIME
dal.al|L22|dal lunedì al venerdì, dal 1° al 10 agosto|Apre dal lunedì al venerdì.|RANGE|pl|R-TIME
da.ora.a|L22|a + godzina vs da + godzina|Parto alle otto / Lavoro dalle otto.|RANGE,TIME-PT||R-TIME
tra.e|L22|tra le nove e le dieci|Vengo tra le nove e le dieci.|RANGE,BETWEEN||R-TIME
merge.time|L22|alle / delle / dalle w wyrażeniach czasu|dalle sette alle otto|ART||R-TIME
pl.za|L23|polskie za: za dwa dni, za tydzień|za dwa dni = fra due giorni|PL-ZA|pl,si|R-TIME
pl.od|L23|polskie od: od poniedziałku, od dwóch lat|od dwóch lat = da due anni|PL-OD|pl,si|R-TIME
pl.do|L23|polskie do: do piątku, do ósmej|do piątku = fino a venerdì|PL-DO|pl|R-TIME
pl.przez|L23|polskie przez: przez dwa lata|przez dwa lata = per due anni|PL-PRZEZ|pl|R-TIME
pl.w|L23|polskie w: w poniedziałek, w maju|w maju = in maggio / a maggio; w poniedziałek = lunedì|PL-W|pl|R-TIME
manner.a.piedi|L24|a piedi, a cavallo|Vado al lavoro a piedi.|VEHICLE,MANNER||R-MEANS
manner.in.mezzo|L24|in treno, in aereo, in bici|Viaggio in aereo.|VEHICLE|pl|R-MEANS
manner.a.mano|L24|a mano, a macchina (o sposobie wykonania)|Lavo i piatti a mano.|MANNER||R-MEANS
manner.a.voce|L24|a voce alta, a voce bassa|Parla a voce bassa.|MANNER||R-MEANS
manner.in.fretta|L24|in fretta, in silenzio, in pace|Mangio in fretta.|MANNER||R-MEANS
manner.di.corsa|L24|di corsa, di nascosto|Esco di corsa.|MANNER||R-MEANS
manner.con.calma|L24|con calma, con attenzione, con piacere|Rispondo con calma.|MANNER||R-MEANS
manner.per|L24|per telefono, per posta (kanał)|Ti chiamo per telefono.|MEANS|pl|R-MEANS
cause.per|L26|per + przyczyna (per il freddo)|Resto a casa per il freddo.|CAUSE|pl|R-CAUSE
cause.di|L26|di + przyczyna emocjonalna (morire di fame)|Piange di gioia.|CAUSE|pl|R-CAUSE
cause.da|L26|da + przyczyna (tremare dal freddo)|Tremo dal freddo.|CAUSE|pl|R-CAUSE
cause.vs|L26|per / di / da: przyczyna|Piange di gioia. / Trema dal freddo. / Resto a casa per la pioggia.|CAUSE||R-CAUSE
purpose.person|L26|per + osoba lub cel (lo faccio per te)|Lo faccio per te.|PURPOSE,INDIRECT|pl|R-CAUSE
purpose.noun|L26|per + rzeczownik (per lavoro, per studio)|Sono a Roma per lavoro.|PURPOSE|pl|R-CAUSE
mat.di|L27|di + materiał (di legno)|un tavolo di legno|MAT||R-MAT
mat.in|L27|in + materiał (in cotone)|una camicia in cotone|MAT||R-MAT
cont.di|L27|di + zawartość (una tazza di tè)|una tazza di tè|CONT||R-MAT
purpose.da|L27|da + przeznaczenie (una tazza da tè)|occhiali da sole|CONT,PURPOSE|pl,si|R-MAT
pattern.a|L27|a righe, a quadri, a pois|una camicia a righe|MANNER||R-MAT
taste.a|L27|al limone, alla fragola, al cioccolato|un gelato al limone|FOOD||R-MAT
style.alla|L27|alla griglia, alla milanese, alla carbonara|pollo alla griglia|FOOD||R-MAT
cont.vs.purpose|L27|di czy da: zawartość czy przeznaczenie|una tazza di tè / da tè|CONT,PURPOSE|pl|R-MAT
agent.da|L28|da + sprawca (scritto da, dipinto da)|Il romanzo è stato scritto da Eco.|AGENT|pl,si|R-DA
quality.da|L28|da + cecha (una ragazza dai capelli biondi)|una ragazza dai capelli biondi|QUALITY|pl|R-QUAL
quality.con|L28|con + cecha (un uomo con la barba)|un uomo con la barba|QUALITY|pl|R-QUAL
age.di|L28|di + wiek (una donna di trent'anni)|una donna di trent'anni|QUALITY||R-QUAL
measure.di|L28|di + miara (un pacco di due chili)|un pacco di due chili|QUALITY||R-QUAL
price.a|L28|a + cena (a tre euro al chilo)|Costano tre euro al chilo.|PRICE||R-QUAL
speed.a|L28|a + prędkość (a cento all'ora)|Va a cento all'ora.|PRICE||R-QUAL
freq.a|L28|a + częstotliwość (due volte alla settimana, też a settimana)|Vado in palestra due volte alla settimana.|PRICE|pl|R-QUAL
part.di|L29|di + partytyw (del pane, un po' di)|Vorrei un po' di zucchero.|PART||R-PART
cmp.di|L29|più alto di me (di w porównaniu)|Marco è più alto di me.|CMP|pl|R-PART
cmp.che|L29|che w porównaniu (più bello che utile)|È più bello che utile.|CMP|pl|R-PART
cmp.vs|L29|di czy che?|Più di dieci / più bello che utile|CMP|pl|R-PART
sup.di|L29|il più alto della classe / tra tutti|il più alto della classe|CMP,QUANT||R-PART
quant.di|L29|uno di noi, molti di loro|Uno di noi parte domani.|QUANT||R-PART
num.di|L29|più di dieci, meno di venti|più di dieci euro|CMP,QUANT||R-PART
per.inf|L47|per + bezokolicznik (cel)|Studio per imparare.|INF-PREP,PURPOSE|pl|R-INF
da.inf|L47|da + bezokolicznik (qualcosa da bere)|Ho qualcosa da fare.|INF-PREP,PURPOSE|pl|R-INF
senza.inf|L47|senza + bezokolicznik|Esco senza mangiare.|INF-PREP|pl|R-INF
prima.inf|L47|prima di + bezokolicznik|Prima di uscire, chiamami.|INF-PREP|pl|R-INF
dopo.inf|L47|dopo + aver / essere + imiesłów|Dopo aver mangiato, esco.|INF-PREP|pl|R-INF
da.inf.pass|L47|essere da + bezokolicznik (to trzeba zrobić)|Questo lavoro è da finire entro lunedì.|INF-PREP||R-INF
ci.place|L48|ci = a / in + miejsce (Ci vado domani.)|Vai a Roma? Sì, ci vado domani.|CI-NE,CI-USE|pl,si|R-CI
ci.place.state|L48|ci = tam (stan: ci abito, ci sono stato)|Conosci Napoli? Sì, ci ho abitato per due anni.|CI-NE,CI-USE|pl|R-CI
ci.a.thing|L48|ci = a + rzecz (ci penso, ci credo, ci provo)|Pensi all'esame? Sì, ci penso spesso.|CI-NE,CI-USE|pl,si|R-CI
ci.riuscire|L48|ci = a + bezokolicznik (ci riesco, ci provo)|Riesci a finire? No, non ci riesco.|CI-NE,CI-USE|pl|R-CI
ci.su|L48|ci = su + coś (ci conto, puoi contarci)|Posso contare su di te? Sì, ci puoi contare.|CI-NE,CI-USE|pl|R-CI
ci.pos|L48|miejsce ci w zdaniu (ci vado / devo andarci / ci sono andato)|Devo andarci domani. / Ci devo andare domani.|CI-USE||R-CI
ci.vs.lo|L48|ci (a + coś) czy lo (bez przyimka)?|Ci penso. / Lo vedo.|CI-NE|pl|R-CI
ne.di.topic|L49|ne = di + coś (ne parliamo)|Parliamo del viaggio? Sì, ne parliamo stasera.|CI-NE,NE-USE|pl,si|R-NE
ne.di.need|L49|ne = di + coś po czasowniku (ne ho bisogno, ne ho paura)|Hai bisogno della macchina? Sì, ne ho bisogno.|CI-NE,NE-USE|pl|R-NE
ne.di.adj|L49|ne = di + coś po przymiotniku (ne sono contento)|Sei contento del lavoro? Sì, ne sono contento.|CI-NE,NE-USE|pl|R-NE
ne.da|L49|ne = da + miejsce (ne esco, ne vengo)|È entrato in banca e ne è uscito subito.|CI-NE,NE-USE|pl|R-NE
ne.part|L49|ne = di + ilość (ne voglio due)|Quante mele vuoi? Ne voglio due.|NE-USE,QUANT,PART|pl,si|R-NE
ne.vs.ci|L49|ci czy ne? (ci penso / ne parlo)|Ci penso spesso. / Ne parlo con Anna.|CI-NE|pl|R-CI,R-NE
cui.a|L50|a cui (la persona a cui scrivo)|La ragazza a cui scrivo vive a Torino.|REL-PREP,REL-CHE|pl|R-CUI
cui.di|L50|di cui (il libro di cui parlo)|Il libro di cui ti ho parlato è qui.|REL-PREP,REL-CHE|pl,si|R-CUI
cui.in|L50|in cui (la città in cui vivo)|La città in cui vivo è piccola.|REL-PREP,REL-DOVE|pl|R-CUI
cui.con|L50|con cui (l'amica con cui esco)|L'amica con cui esco si chiama Giulia.|REL-PREP|pl|R-CUI
cui.per|L50|per cui (il motivo per cui)|Il motivo per cui ti chiamo è semplice.|REL-PREP|pl|R-CUI
cui.da|L50|da cui (la città da cui vengo)|Il paese da cui vengo è in Calabria.|REL-PREP|pl|R-CUI
che.vs.cui|L50|che (bez przyimka) czy przyimek + cui?|Il film che ho visto / il film di cui parlo|REL-CHE,REL-PREP|pl,si|R-CUI
cui.gov|L51|cui z czasownikiem z przyimkiem (pensare a → a cui penso)|È una cosa a cui penso spesso.|REL-PREP|pl|R-CUI
cui.su.tra|L51|su cui, tra cui|Il tavolo su cui lavoro è vecchio. / Molti amici, tra cui Marco|REL-PREP||R-CUI
quale.art|L51|il quale z przyimkiem zlanym (al quale, della quale, nel quale)|La signora alla quale ho scritto è gentile.|REL-QUALE,ART|pl|R-CUI
quale.vs.cui|L51|cui = il quale / la quale z przyimkiem (per cui = per la quale)|la ditta per cui lavoro = la ditta per la quale lavoro|REL-QUALE,REL-PREP||R-CUI
dove.vs.in.cui|L51|in cui czy dove?|la casa in cui abito = la casa dove abito|REL-DOVE|pl|R-CUI
pl.do.map|L55|polskie do → a, in, da, per, fino a, entro|do Rzymu / do lekarza / do piątku|PL-DO,PL-MAP|pl|R-PL
pl.z.map|L55|polskie z → con, di, da|z Anią / z drewna / z Polski|PL-Z,PL-MAP|pl|R-PL
pl.u.map|L55|polskie u → da, presso|u lekarza / u mnie|PL-U,PL-MAP|pl|R-PL
pl.od.map|L55|polskie od → da|od poniedziałku / od Marka|PL-OD,PL-MAP|pl|R-PL
pl.dla.map|L55|polskie dla → per|prezent dla ciebie|PL-DLA,PL-MAP|pl|R-PL
pl.w.map|L56|polskie w → in, a, su, da|w domu / w maju / w pociągu|PL-W,PL-MAP|pl|R-PL
pl.na.map|L56|polskie na → su, a, in, di|na stole / na dworcu / na Sycylii|PL-NA,PL-MAP|pl|R-PL
pl.o.map|L56|polskie o → di, su, a|rozmawiać o / książka o|PL-O,PL-MAP|pl|R-PL
pl.za.map|L56|polskie za → per, fra, dietro albo bez przyimka (pagare il caffè)|dziękuję za pomoc / za dwa dni / za domem / zapłacić za kawę = pagare il caffè|PL-ZA,PL-MAP|pl|R-PL
pl.przez.map|L56|polskie przez → per, attraverso, da|przez park / przez dwa lata|PL-PRZEZ,PL-MAP,AGENT|pl|R-PL
pl.bez.map|L57|polskie bez → senza|bez cukru|PL-BEZ,PL-MAP|pl|R-PL
pl.wedlug.map|L57|polskie według → secondo|według mnie|PL-WEDLUG,PL-MAP|pl|R-PL
pl.mimo.map|L57|polskie mimo → nonostante|mimo deszczu|PL-MIMO,PL-MAP|pl|R-PL
pl.dzieki.map|L57|polskie dzięki → grazie a|dzięki tobie|PL-DZIEKI,PL-MAP|pl|R-PL
pl.podczas.map|L57|polskie podczas → durante|podczas podróży|PL-PODCZAS,PL-MAP|pl|R-PL
pl.powod.map|L57|polskie z powodu → a causa di, per via di|z powodu deszczu|PL-POWOD,PL-MAP|pl|R-PL
pl.przeciw.map|L57|polskie przeciw, przeciwko → contro|Sono contro questa idea.|PL-MAP,OPINION|pl|R-PL
""".strip().splitlines()

# id | lesson | construction | type | slug | pl_gloss | pl_gov | congruent | node | syn_group | csets
PAIRS = """
v.aspettare|L30|aspettare qualcuno / qualcosa|v|aspettare|czekać na|czekać na + biernik (na kogoś, na coś)|n|Ø||
v.guardare|L30|guardare qualcuno / qualcosa|v|guardare|patrzeć na, oglądać|patrzeć na + biernik|n|Ø||
v.pagare|L30|pagare qualcosa|v|pagare|płacić za|płacić za + biernik|n|Ø||
v.chiedere.qc|L30|chiedere qualcosa|v|chiedere|prosić o coś|prosić o + biernik|y|Ø||
v.ringraziare|L30|ringraziare qualcuno per / di qualcosa|v|ringraziare|dziękować komuś za|dziękować komuś za + biernik|n|Ø||
v.sposare|L30|sposare qualcuno|v|sposare|ożenić się z, wyjść za|ożenić się z + narzędnik|n|Ø||
v.frequentare|L30|frequentare la scuola|v|frequentare|uczęszczać do|uczęszczać do + dopełniacz|n|Ø||
v.raggiungere|L30|raggiungere un luogo|v|raggiungere|dotrzeć do|dotrzeć do + dopełniacz|n|Ø||
v.telefonare|L31|telefonare a qualcuno|v|telefonare|dzwonić do|dzwonić do + dopełniacz|y|a||IO
v.rispondere|L31|rispondere a qualcuno / a una domanda|v|rispondere|odpowiadać komuś, odpowiadać na|odpowiadać + celownik / na + biernik|p|a||IO
v.scrivere|L31|scrivere a qualcuno|v|scrivere|pisać do / komuś|pisać do + dopełniacz / komuś (celownik)|y|a||IO
v.dire|L31|dire qualcosa a qualcuno|v|dire|powiedzieć komuś|powiedzieć + celownik|y|a||IO
v.dare|L31|dare qualcosa a qualcuno|v|dare|dać komuś|dać + celownik|y|a||IO
v.regalare|L31|regalare qualcosa a qualcuno|v|regalare|podarować komuś|podarować + celownik|y|a||IO
v.piacere|L31|piacere a qualcuno|v|piacere|podobać się komuś|podobać się + celownik|y|a||IO
v.assomigliare|L31|assomigliare a qualcuno|v|assomigliare|być podobnym do|być podobnym do + dopełniacz|y|a||
v.mancare|L31|mancare a qualcuno (mi manchi)|v|mancare|brakować komuś, tęsknić|brakować + celownik (brakuje mi ciebie)|y|a#stative||IO
v.pensare.a|L32|pensare a qualcuno / qualcosa|v|pensare|myśleć o|myśleć o + miejscownik|n|a||THINK
v.partecipare|L32|partecipare a qualcosa|v|partecipare|uczestniczyć w|uczestniczyć w + miejscownik|n|a||
v.assistere|L32|assistere a qualcosa|v|assistere|być obecnym na, oglądać|być obecnym na + miejscownik|n|a||
v.rinunciare|L32|rinunciare a qualcosa|v|rinunciare|zrezygnować z|zrezygnować z + dopełniacz|n|a||
v.credere.a|L32|credere a qualcuno / a qualcosa|v|credere|wierzyć komuś, uwierzyć w|wierzyć + celownik|y|a||BELIEVE
v.giocare|L32|giocare a calcio, a carte|v|giocare|grać w|grać w + biernik|n|a||
v.servire|L32|servire a qualcosa|v|servire|służyć do, przydać się do|służyć do + dopełniacz|y|a||
v.abituarsi|L32|abituarsi a qualcosa|v|abituare|przyzwyczaić się do|przyzwyczaić się do + dopełniacz|y|a||
v.parlare.di|L33|parlare di qualcosa|v|parlare|mówić o|mówić o + miejscownik|n|di||SPEAK
v.ricordarsi|L33|ricordarsi di qualcosa|v|ricordare|pamiętać o, przypomnieć sobie|pamiętać o + miejscownik / biernik|p|di||
v.dimenticarsi|L33|dimenticarsi di qualcosa|v|dimenticare|zapomnieć o|zapomnieć o + miejscownik|p|di||
v.accorgersi|L33|accorgersi di qualcosa|v|accorgersi|zauważyć|zauważyć + biernik (bez przyimka)|n|di||
v.occuparsi|L33|occuparsi di qualcosa|v|occupare|zajmować się|zajmować się + narzędnik|n|di||
v.fidarsi|L33|fidarsi di qualcuno|v|fidare|ufać|ufać + celownik|n|di||
v.trattarsi|L33|si tratta di qualcosa|v|trattare|chodzić o, dotyczyć|chodzić o + biernik|n|di||
v.rendersi.conto|L33|rendersi conto di qualcosa|phr|conto|zdawać sobie sprawę z|zdawać sobie sprawę z + dopełniacz|n|di#mind||
v.innamorarsi|L34|innamorarsi di qualcuno|v|innamorare|zakochać się w|zakochać się w + miejscownik|n|di||
v.preoccuparsi|L34|preoccuparsi di qualcosa|v|preoccupare|martwić się o, przejmować się|martwić się o + biernik|n|di||
v.avere.bisogno|L34|avere bisogno di qualcosa|phr|bisogno|potrzebować|potrzebować + dopełniacz (bez przyimka)|n|di||
v.avere.paura|L34|avere paura di qualcosa|phr|paura|bać się|bać się + dopełniacz (bez przyimka)|n|di||
v.avere.voglia|L34|avere voglia di qualcosa|phr|voglia|mieć ochotę na|mieć ochotę na + biernik|n|di||
v.vivere.di|L34|vivere di qualcosa|v|vivere|żyć z, utrzymywać się z|żyć z + dopełniacz|p|di||
v.soffrire|L34|soffrire di qualcosa|v|soffrire|cierpieć na|cierpieć na + biernik|n|di||
v.ridere|L34|ridere di qualcosa|v|ridere|śmiać się z|śmiać się z + dopełniacz|n|di||
v.fare.a.meno|L34|fare a meno di qualcosa|phr|meno|obejść się bez|obejść się bez + dopełniacz|n|di#verb||
v.dipendere|L35|dipendere da qualcosa|v|dipendere|zależeć od|zależeć od + dopełniacz|y|da||
v.guarire|L35|guarire da una malattia|v|guarire|wyzdrowieć z|wyzdrowieć z + dopełniacz|p|da||
v.credere.in|L35|credere in qualcosa|v|credere|wierzyć w|wierzyć w + biernik|y|in||BELIEVE
v.consistere|L35|consistere in qualcosa|v|consistere|polegać na|polegać na + miejscownik|n|in||
v.contare.su|L35|contare su qualcuno|v|contare|liczyć na|liczyć na + biernik|y|su||
v.sposarsi|L35|sposarsi con qualcuno|v|sposare|ożenić się z, wyjść za|ożenić się z + narzędnik|y|con||
v.litigare|L35|litigare con qualcuno|v|litigare|kłócić się z|kłócić się z + narzędnik|y|con||
v.essere.accordo|L35|essere d'accordo con qualcuno|phr|accordo|zgadzać się z|zgadzać się z + narzędnik|y|con||
v.pensare.di|L36|pensare di + infinito|v|pensare|sądzić, zamierzać|sądzić / zamierzać + bezokolicznik|n|di||THINK
v.credere.di|L36|credere di + infinito|v|credere|wierzyć, że; sądzić|sądzić, że|n|di||BELIEVE
v.chiedere.a|L36|chiedere a qualcuno|v|chiedere|zapytać kogoś, poprosić kogoś|zapytać + biernik / poprosić + biernik|n|a||ASK
v.chiedere.di|L36|chiedere di qualcuno / di + infinito|v|chiedere|pytać o kogoś, prosić o|pytać o + biernik|n|di||ASK
v.parlare.con|L36|parlare con qualcuno|v|parlare|rozmawiać z|rozmawiać z + narzędnik|y|con||SPEAK
v.partire.per|L36|partire per + miejsce|v|partire|wyjechać do|wyjechać do + dopełniacz|n|per||
v.partire.da|L36|partire da + miejsce|v|partire|wyjechać z|wyjechać z + dopełniacz|y|da||
v.entrare.in|L37|entrare in un luogo|v|entrare|wejść do|wejść do + dopełniacz|n|in||
v.uscire.da|L37|uscire da un luogo|v|uscire|wyjść z|wyjść z + dopełniacz|y|da||
v.salire.su|L37|salire su un mezzo|v|salire|wsiąść do, wejść na|wsiąść do + dopełniacz|n|su||
v.scendere.da|L37|scendere da un mezzo|v|scendere|wysiąść z, zejść z|wysiąść z + dopełniacz|y|da||
v.passare.da|L37|passare da qualcuno / da un luogo|v|passare|wpaść do, przejść przez|wpaść do + dopełniacz|n|da||
v.tornare.a|L37|tornare a casa|v|tornare|wrócić do|wrócić do + dopełniacz|y|a||
v.tornare.da|L37|tornare da un luogo / da qualcuno|v|tornare|wrócić z, wrócić od|wrócić z + dopełniacz|y|da||
adj.contento|L39|contento di qualcosa|adj|contento|zadowolony z|zadowolony z + dopełniacz|n|di||
adj.pieno|L39|pieno di qualcosa|adj|pieno|pełen|pełen + dopełniacz (bez przyimka)|n|di||
adj.capace|L39|capace di + infinito|adj|capace|zdolny do|zdolny do + dopełniacz|n|di||
adj.stanco|L39|stanco di qualcosa|adj|stanco|zmęczony czymś, mieć dość|zmęczony + narzędnik|n|di||
adj.sicuro|L39|sicuro di qualcosa|adj|sicuro|pewny|pewny + dopełniacz (bez przyimka)|n|di||
adj.orgoglioso|L39|orgoglioso di qualcosa|adj|orgoglioso|dumny z|dumny z + dopełniacz|n|di||
adj.geloso|L39|geloso di qualcuno|adj|geloso|zazdrosny o|zazdrosny o + biernik|n|di||
adj.curioso|L39|curioso di + infinito|adj|curioso|ciekawy|ciekawy + dopełniacz (bez przyimka)|n|di||
adj.interessato|L40|interessato a qualcosa|adj|interessare|zainteresowany czymś|zainteresowany + narzędnik|n|a||
adj.abituato|L40|abituato a qualcosa|adj|abituare|przyzwyczajony do|przyzwyczajony do + dopełniacz|y|a||
adj.simile|L40|simile a qualcosa|adj|simile|podobny do|podobny do + dopełniacz|y|a||
adj.diverso|L40|diverso da qualcosa|adj|diverso|inny niż, różny od|inny niż / różny od|p|da||
adj.contrario|L40|contrario a qualcosa|adj|contrario|przeciwny czemuś|przeciwny + celownik|y|a||
adj.allergico|L40|allergico a qualcosa|adj|allergico|uczulony na|uczulony na + biernik|n|a||
adj.arrabbiato|L40|arrabbiato con qualcuno|adj|arrabbiato|zły na kogoś|zły na + biernik|n|con||
adj.bravo|L40|bravo in qualcosa|adj|bravo|dobry w|dobry w + miejscownik|y|in||
adj.pronto|L40|pronto a + infinito / pronto per qualcosa|adj|pronto|gotowy do, gotowy na|gotowy do + dopełniacz / na + biernik|p|a||
n.motivo|L41|il motivo di qualcosa|n|motivo|powód czegoś|powód + dopełniacz|n|di||
n.idea|L41|l'idea di + infinito|n|idea|pomysł na, myśl o|pomysł na + biernik|n|di||
n.possibilita|L41|la possibilità di + infinito|n|possibilità|możliwość + bezokolicznik|możliwość + dopełniacz|n|di||
n.occasione|L41|l'occasione di + infinito|n|occasione|okazja do|okazja do + dopełniacz|n|di||
n.risposta|L41|la risposta a qualcosa|n|risposta|odpowiedź na|odpowiedź na + biernik|n|a||
n.soluzione|L41|la soluzione a un problema|n|soluzione|rozwiązanie czegoś|rozwiązanie + dopełniacz|n|a||
n.differenza|L41|la differenza tra / fra due cose|n|differenza|różnica między|różnica między + narzędnik|y|tra||
n.richiesta|L41|la richiesta di qualcosa|n|richiesta|prośba o|prośba o + biernik|n|di||
v.volere|L43|volere + infinito|v|volere|chcieć|chcieć + bezokolicznik|y|Ø||
v.potere|L43|potere + infinito|v|potere|móc|móc + bezokolicznik|y|Ø||
v.dovere|L43|dovere + infinito|v|dovere|musieć|musieć + bezokolicznik|y|Ø||
v.sapere.inf|L43|sapere + infinito|v|sapere|umieć|umieć + bezokolicznik|y|Ø||
v.preferire|L43|preferire + infinito|v|preferire|woleć|woleć + bezokolicznik|y|Ø||
v.desiderare|L43|desiderare + infinito|v|desiderare|pragnąć|pragnąć + bezokolicznik|y|Ø||
v.lasciare|L43|lasciare + infinito|v|lasciare|pozwolić|pozwolić + bezokolicznik|y|Ø||
v.fare.caus|L43|fare + infinito (kauzatywne)|v|fare|kazać, sprawić, że|kazać + bezokolicznik|y|Ø||
v.cominciare|L44|cominciare a + infinito|v|cominciare|zacząć|zacząć + bezokolicznik|n|a||
v.continuare|L44|continuare a + infinito|v|continuare|dalej coś robić|nadal + czasownik|n|a||
v.riuscire|L44|riuscire a + infinito|v|riuscire|udać się, potrafić|udać się + bezokolicznik|n|a||
v.imparare|L44|imparare a + infinito|v|imparare|nauczyć się|nauczyć się + bezokolicznik|n|a||
v.andare.a|L44|andare a + infinito|v|andare|pójść zrobić coś|pójść + bezokolicznik|n|a||
v.aiutare|L44|aiutare qualcuno a + infinito|v|aiutare|pomóc w, pomóc zrobić|pomóc + bezokolicznik|n|a||
v.invitare|L44|invitare qualcuno a + infinito|v|invitare|zaprosić do|zaprosić do + dopełniacz|y|a||
v.provare|L44|provare a + infinito|v|provare|próbować|próbować + bezokolicznik|n|a||
v.finire.di|L45|finire di + infinito|v|finire|skończyć|skończyć + bezokolicznik|n|di||
v.smettere|L45|smettere di + infinito|v|smettere|przestać|przestać + bezokolicznik|n|di||
v.cercare.di|L45|cercare di + infinito|v|cercare|starać się, próbować|starać się + bezokolicznik|n|di||
v.decidere|L45|decidere di + infinito|v|decidere|zdecydować|zdecydować + bezokolicznik|n|di||
v.sperare|L45|sperare di + infinito|v|sperare|mieć nadzieję|mieć nadzieję, że|n|di||
v.dimenticare.di|L45|dimenticare di + infinito|v|dimenticare|zapomnieć|zapomnieć + bezokolicznik|n|di||
v.permettere|L45|permettere a qualcuno di + infinito|v|permettere|pozwolić komuś|pozwolić + bezokolicznik|n|di||
v.promettere|L45|promettere di + infinito|v|promettere|obiecać|obiecać + bezokolicznik|n|di||
v.dire.di|L45|dire a qualcuno di + infinito|v|dire|kazać komuś, powiedzieć komuś, żeby|powiedzieć komuś, żeby + czasownik|n|di#decide||
v.mettersi.a|L46|mettersi a + infinito|v|mettere|zabrać się do, zacząć|zacząć + bezokolicznik|n|a||
v.stare.per|L46|stare per + infinito|v|stare|zaraz (coś zrobić), właśnie ma|właśnie ma + bezokolicznik|n|per||
v.rifiutarsi|L46|rifiutarsi di + infinito|v|rifiutare|odmówić|odmówić + bezokolicznik|n|di||
v.avere.intenzione|L46|avere intenzione di + infinito|phr|intenzione|mieć zamiar|mieć zamiar + bezokolicznik|n|di||
fix.di.solito|L25|di solito|loc|solito|zwykle, zazwyczaj|zwykle (przysłówek, bez przyimka)|n|di#fix||
fix.di.nuovo|L25|di nuovo|loc|nuovo|znowu, ponownie|znowu (przysłówek)|n|di#fix||
fix.per.fortuna|L25|per fortuna|loc|fortuna|na szczęście|na szczęście (na + miejscownik)|n|per#fix|SG-LUCK|
fix.per.caso|L25|per caso|loc|caso|przypadkiem|przypadkiem (narzędnik)|n|per#fix||
fix.per.esempio|L25|per esempio|loc|esempio|na przykład|na przykład (na + biernik)|n|per#fix||
fix.a.volte|L25|a volte|loc|volta|czasami|czasami (przysłówek)|n|a#fix|SG-FREQ|
fix.a.lungo|L25|a lungo|loc|lungo|długo|długo (przysłówek)|n|a#fix||
fix.in.ritardo|L25|in ritardo|loc|ritardo|spóźniony, z opóźnieniem|spóźniony (bez przyimka)|n|in#fix|SG-PUNCT|
fix.in.anticipo|L49|in anticipo|loc|anticipo|wcześniej, przed czasem|przed czasem|n|Ø|SG-PUNCT|
fix.in.orario|L55|in orario|loc|orario|punktualnie, zgodnie z rozkładem|punktualnie (przysłówek)|n|Ø|SG-PUNCT|
fix.in.tempo|L57|in tempo|loc|tempo|na czas (fare in tempo = zdążyć)|na czas (na + biernik)|n|Ø|SG-PUNCT|
fix.da.solo|L48|da solo / da sola|loc|solo|sam, sama (bez pomocy)|sam (przymiotnik, bez przyimka)|n|Ø||
fix.di.sicuro|L50|di sicuro|loc|sicuro|na pewno|na pewno (na + biernik)|n|Ø|SG-SURE|
fix.per.sempre|L56|per sempre|loc|sempre|na zawsze|na zawsze (na + przysłówek)|n|Ø||
fix.in.realta|L58|in realtà|loc|realtà|w rzeczywistości, tak naprawdę|w rzeczywistości|y|Ø||
fix.al.massimo|L59|al massimo|loc|massimo|najwyżej, co najwyżej|najwyżej (przysłówek)|n|Ø||
loc.grazie.a|L52|grazie a|loc|grazie|dzięki|dzięki + celownik|y|Ø|SG-CAUSE|
loc.a.proposito.di|L52|a proposito di|loc|proposito|à propos, skoro mowa o|à propos + dopełniacz|n|Ø|SG-TOPIC|
loc.secondo|L52|secondo|loc|secondo|według|według + dopełniacz|y|Ø|SG-BASIS|OPINION
loc.tranne|L52|tranne|loc|tranne|oprócz, z wyjątkiem|oprócz + dopełniacz|y|Ø|SG-EXCEPT|
loc.in.caso.di|L52|in caso di|loc|caso|w razie|w razie + dopełniacz|n|Ø||
loc.a.seconda.di|L52|a seconda di|loc|seconda|zależnie od|zależnie od + dopełniacza|n|Ø||
loc.per.via.di|L53|per via di|loc|via|z powodu|z powodu + dopełniacza|n|Ø|SG-CAUSE|
loc.riguardo.a|L53|riguardo a|loc|riguardo|w sprawie, odnośnie do|odnośnie do + dopełniacza|y|Ø|SG-TOPIC|
loc.in.base.a|L53|in base a|loc|base|na podstawie|na podstawie + dopełniacza|n|Ø|SG-BASIS|
loc.eccetto|L53|eccetto|loc|eccetto|z wyjątkiem|z wyjątkiem + dopełniacza|y|Ø|SG-EXCEPT|
loc.invece.di|L53|invece di|loc|invece|zamiast|zamiast + dopełniacza|n|Ø|SG-INSTEAD|
loc.rispetto.a|L53|rispetto a|loc|rispetto|w porównaniu z|w porównaniu z + narzędnik|n|Ø||
loc.a.differenza.di|L53|a differenza di|loc|differenza|w odróżnieniu od|w odróżnieniu od + dopełniacza|n|Ø||
loc.in.seguito.a|L54|in seguito a|loc|seguito|w następstwie, po|w następstwie + dopełniacza|n|Ø|SG-CAUSE|
loc.a.parte|L54|a parte|loc|parte|poza, nie licząc|poza + narzędnik|y|Ø|SG-EXCEPT|
loc.al.posto.di|L54|al posto di|loc|posto|zamiast, w miejsce|w miejsce + dopełniacza|n|Ø|SG-INSTEAD|
loc.oltre.a|L54|oltre a|loc|oltre|oprócz, poza|oprócz + dopełniacz|n|Ø||
loc.nonostante|L54|nonostante|loc|nonostante|mimo|mimo + dopełniacz|y|Ø||
loc.tramite|L54|tramite|loc|tramite|za pośrednictwem|za pośrednictwem + dopełniacza|y|Ø||
loc.presso|L54|presso|loc|presso|u, w|u + dopełniacz|y|Ø||
loc.a.causa.di|L28|a causa di|loc|causa|z powodu|z powodu + dopełniacza|n|Ø|SG-CAUSE|
loc.sopra|L14|sopra|loc|sopra|nad, na|nad + narzędnik / na + miejscownik|y|Ø|TS-SPACE|
loc.davanti.a|L15|davanti a|loc|davanti|przed|przed + narzędnik|n|Ø|TS-SPACE|
loc.vicino.a|L16|vicino a|loc|vicino|blisko|blisko + dopełniacza|n|Ø|TS-SPACE|
loc.dentro|L17|dentro|loc|dentro|wewnątrz, w|wewnątrz + dopełniacza|y|Ø|TS-SPACE|
loc.in.cima.a|L18|in cima a|loc|cima|na szczycie|na szczycie + dopełniacza|n|Ø|TS-SPACE|
loc.sotto|L31|sotto|loc|sotto|pod|pod + narzędnik|y|Ø|TS-SPACE|
loc.dietro|L32|dietro|loc|dietro|za, z tyłu|za + narzędnik|y|Ø|TS-SPACE|
loc.lontano.da|L33|lontano da|loc|lontano|daleko od|daleko od + dopełniacza|y|Ø|TS-SPACE|
loc.fuori|L34|fuori|loc|fuori|na zewnątrz, poza|na zewnątrz + dopełniacza|y|Ø|TS-SPACE|
loc.accanto.a|L35|accanto a|loc|accanto|obok|obok + dopełniacza|n|Ø|TS-SPACE|
loc.di.fronte.a|L40|di fronte a|loc|fronte|naprzeciw|naprzeciw + dopełniacza|n|Ø|TS-SPACE|
loc.in.mezzo.a|L41|in mezzo a|loc|mezzo|pośrodku, w środku|pośród + dopełniacza|n|Ø|TS-SPACE|
loc.intorno.a|L43|intorno a|loc|intorno|wokół|wokół + dopełniacza|n|Ø|TS-SPACE|
loc.in.fondo.a|L44|in fondo a|loc|fondo|na końcu, na dnie|na końcu + dopełniacza|n|Ø|TS-SPACE|
loc.a.destra.di|L45|a destra di|loc|destra|na prawo od|na prawo od + dopełniacza|n|Ø|TS-SPACE|
loc.a.sinistra.di|L46|a sinistra di|loc|sinistra|na lewo od|na lewo od + dopełniacza|n|Ø|TS-SPACE|
loc.prima.di|L20|prima di|loc|prima|przed|przed + narzędnik|n|Ø|TS-TIME|
loc.dopo|L22|dopo|loc|dopo|po|po + miejscownik|y|Ø|TS-TIME|
loc.durante|L24|durante|loc|durante|podczas|podczas + dopełniacza|y|Ø|TS-TIME|
loc.fino.a|L30|fino a|loc|fino|aż do, do|do + dopełniacz|y|Ø|TS-TIME|
loc.entro|L37|entro|loc|entro|najpóźniej do, w ciągu|do + dopełniacz|n|Ø|TS-TIME|
loc.verso|L39|verso|loc|verso|około, ku|około + dopełniacz|y|Ø|TS-TIME|
""".strip().splitlines()

# Drip schedule: one micro-card per lesson, never in checkpoint (CP) lessons or hard lessons L21, L26, L27, L36 (eng).
# Derived from PAIRS (type loc with syn_group in TS-*/SG-CAUSE a causa di).  Derived, not listed here.

# Polish preposition -> Italian: rows for pl_contrast.tsv
# pl | it options | typical error | lesson
PL_CONTRAST = """
do|a, in, da, fino a, entro|do Rzymu → a Roma; do Polski → in Polonia; do lekarza → dal medico; do piątku → fino a venerdì|*vado a medico, *vado a Polonia (zamiast dal medico, in Polonia)|L55
z|con, di, da|z Anią → con Anna; z drewna → di legno; z Polski → dalla Polonia; jestem z Krakowa → sono di Cracovia|*sono da Cracovia, *un tavolo con legno|L55
u|da, presso|u lekarza → dal medico; u mnie → da me / a casa mia|*sono a Marco (zamiast da Marco)|L55
od|da|od poniedziałku → da lunedì; od Marka → da Marco; od dwóch lat → da due anni|*di due anni, *studio italiano per due anni (gdy nadal trwa)|L55
dla|per|prezent dla ciebie → un regalo per te|*un regalo a te (przy rzeczowniku)|L55
w|in, a, su, Ø|w domu → a casa; w maju → in maggio / a maggio; w pociągu → in treno / sul treno; w poniedziałek → lunedì|*in casa mia jako stała forma, *in lunedì|L56
na|su, a, in, di|na stole → sul tavolo; na dworcu → alla stazione; na Sycylii → in Sicilia; na kolacji → a cena|*su stazione, *su Sicilia|L56
o|di, su, a, Ø|rozmawiać o → parlare di; książka o → un libro su; myśleć o → pensare a; prosić o → chiedere|*penso di te (zamiast a te), *chiedo per un caffè|L56
za|per, fra, dietro, Ø|dziękuję za → grazie per; za dwa dni → fra due giorni; za domem → dietro la casa; płacić za → pagare|*pago per il caffè (zamiast pago il caffè), *per due giorni (zamiast fra due giorni)|L56
przez|per, attraverso, da|przez park → attraverso il parco / per il parco; przez dwa lata → per due anni; napisane przez Annę → scritto da Anna|*scritto per Anna|L56
bez|senza|bez cukru → senza zucchero; bez ciebie → senza di te|*senza di zucchero (przed rzeczownikiem bez di; przed zaimkiem senza di te lub senza te)|L57
według|secondo|według mnie → secondo me|*secondo di me|L57
mimo|nonostante, malgrado|mimo deszczu → nonostante la pioggia|*nonostante di la pioggia|L57
dzięki|grazie a|dzięki tobie → grazie a te|*grazie te, *grazie di te w znaczeniu dzięki|L57
podczas|durante|podczas podróży → durante il viaggio|*durante di il viaggio|L57
z powodu|a causa di, per via di, per|z powodu deszczu → a causa della pioggia / per la pioggia|*a causa la pioggia (brak di)|L57
""".strip().splitlines()
