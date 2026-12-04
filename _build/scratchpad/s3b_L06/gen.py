# -*- coding: utf-8 -*-
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "banks", "grammar", "L06.jsonl")
CS = {"su.surface": ["ON"], "su.topic": ["TOPIC"], "su.media": ["MEDIA", "ON"], "su.ratio": ["QUANT"],
      "su.place": ["ON", "PLACE-INSIDE"], "su.road": ["ON"], "su.vehicle": ["VEHICLE"], "q.su": ["Q-PREP", "TOPIC"]}
I = []
def it(t, tg, prompt, ans, var=None, opts=None, ok=None, expl="", hint="", l1="", theme="dom", tr="", gloss=None):
    I.append(dict(type=t, target=tg, prompt=prompt, answer=ans, variants=var or [], options=opts, ok=ok, expl=expl,
                  hint=hint, mode="comp" if t in ("MC", "SI") else "prod", confusion_set=CS[tg], l1_contrast=l1,
                  theme=theme, gloss=gloss or {}, tr=tr, unlock=""))

# ---------- su.surface
it("GF","su.surface","Non hai perso le chiavi: sono ___ un cassetto in cucina, sotto i tovaglioli.","in",
   expl="Szufladę się otwiera, klucze leżą w środku → *in un cassetto*. *Su un cassetto* to na wierzchu szuflady.",
   hint="Klucze leżą pod serwetkami. Czy da się je zobaczyć bez otwierania czegokolwiek?",
   tr="Nie zgubiłeś kluczy: są w szufladzie w kuchni, pod serwetkami.")
it("MC","su.surface","Il gatto è salito ___ un armadio e adesso non vuole più scendere.","su",opts=["su","in","a"],
   expl="Kot jest na szafie, na jej wierzchu → *su un armadio*. *In un armadio* znaczy „w szafie”, w środku.",
   hint="Skąd kot nie chce zejść: z góry mebla czy z jego wnętrza?",
   l1="Po polsku „wszedł na szafę”, po włosku *è salito su un armadio*.", tr="Kot wszedł na szafę i teraz nie chce zejść.")
it("SF","su.surface","Tengo sempre le medicine su un cassetto in bagno.","Tengo sempre le medicine in un cassetto in bagno.",ok=False,
   expl="Leki są schowane w środku szuflady → *in un cassetto*. *Su* znaczyłoby, że leżą na jej wierzchu.",
   hint="Gdzie zwykle trzyma się leki: na meblu czy w nim?", theme="zdrowie",
   tr="Zawsze trzymam leki w szufladzie w łazience.")
it("SF","su.surface","Ho messo i fiori in un vaso e il vaso su un tavolo.","Ho messo i fiori in un vaso e il vaso su un tavolo.",ok=True,
   expl="Zdanie jest poprawne: kwiaty są w środku wazonu → *in un vaso*, wazon stoi na blacie → *su un tavolo*.",
   hint="Sprawdź oba przyimki osobno: co jest w środku, a co na wierzchu?",
   tr="Włożyłem kwiaty do wazonu, a wazon postawiłem na stole.")
it("PS","su.surface","Współlokator szuka swoich okularów. Powiedz mu, że leżą na krześle w twoim pokoju.\n(i tuoi occhiali / una sedia / camera mia)",
   "I tuoi occhiali sono su una sedia in camera mia.",
   var=["I tuoi occhiali sono sopra una sedia in camera mia.","I tuoi occhiali sono su una sedia nella mia camera.",
        "I tuoi occhiali sono sulla sedia in camera mia.","Gli occhiali sono su una sedia in camera mia.",
        "I tuoi occhiali stanno su una sedia in camera mia.","In camera mia, i tuoi occhiali sono su una sedia.",
        "I tuoi occhiali sono in camera mia su una sedia.","I tuoi occhiali sono in camera mia, su una sedia."],
   expl="Okulary leżą na wierzchu krzesła → *su una sedia*. Pokój to wnętrze → *in camera mia*.",
   hint="W zdaniu są dwa miejsca: mebel i pokój. Każde potrzebuje innego przyimka.",
   tr="Twoje okulary leżą na krześle w moim pokoju.")
it("CT","su.surface","Il passaporto è ___ un cassetto, sotto i documenti.\nIl passaporto è ___ un tavolo, vicino a una lampada.","in | su",
   var=["in | sopra"],
   expl="Pod dokumentami w szufladzie → *in un cassetto*. Obok lampy na blacie → *su un tavolo*.",
   hint="Porównaj: jedna rzecz jest schowana, druga leży na widoku.", theme="podróże",
   l1="Po polsku „w szufladzie” i „na stole”, po włosku *in* i *su*.",
   tr="Paszport jest w szufladzie, pod dokumentami. / Paszport leży na stole, obok lampy.")

# ---------- su.topic
it("GF","su.topic","Ieri sera io e Paolo abbiamo parlato ___ politica fino a mezzanotte.","di",
   expl="*Parlare* łączy się z *di* → *parlare di politica*. *Su* stoi przy tematach tekstów i filmów, na przykład *un libro su*.",
   hint="To zwykła rozmowa przy kolacji, nie wykład. Jaki przyimek bierze *parlare*?",
   l1="Po polsku „rozmawiać o”, po włosku *parlare di*.", theme="wiadomości",
   tr="Wczoraj wieczorem rozmawialiśmy z Paolem o polityce do północy.")
it("MC","su.topic","Sto leggendo un libro ___ Maria Montessori, scritto da una giornalista inglese.","su",opts=["su","di","da"],
   expl="Książkę napisała dziennikarka, a Montessori jest jej tematem → *un libro su Maria Montessori*. *Di* oznaczałoby autorkę.",
   hint="Kto napisał tę książkę? Spójrz na koniec zdania.", theme="kultura",
   l1="Po polsku „książka o”, po włosku *un libro su*; *un libro di* to książka czyjegoś autorstwa.",
   tr="Czytam książkę o Marii Montessori, napisaną przez angielską dziennikarkę.")
it("SF","su.topic","Ho letto un articolo molto interessante di questo problema.","Ho letto un articolo molto interessante su questo problema.",ok=False,
   expl="Problem jest tematem artykułu → *un articolo su questo problema*. *Di* zostaje przy *parlare di*.",
   hint="Po polsku „artykuł o”. Czy tu ktoś rozmawia, czy chodzi o temat tekstu?",
   l1="Po polsku „artykuł o problemie”; polskie *o* kusi, żeby dać *di*.", theme="wiadomości",
   tr="Przeczytałem bardzo ciekawy artykuł o tym problemie.")
it("SF","su.topic","Non sono d'accordo con Paolo su questo punto.","Non sono d'accordo con Paolo su questo punto.",ok=True,
   expl="Zdanie jest poprawne: z kim się nie zgadzasz → *con Paolo*, w jakiej sprawie → *su questo punto*.",
   hint="Po polsku „w tej kwestii”. Sprawdź oba przyimki.", theme="praca",
   l1="Po polsku „zgadzam się z kimś w czymś”, po włosku *d'accordo con qualcuno su qualcosa*.",
   tr="Nie zgadzam się z Paolem w tej kwestii.")
it("SF","su.topic","Stasera guardo un film di guerra con mio padre.","Stasera guardo un film di guerra con mio padre.",ok=True,
   expl="Zdanie jest poprawne: *un film di guerra* to gatunek, film wojenny, a *un film su questa guerra* mówi o konkretnej wojnie.",
   hint="Po polsku „film wojenny”, nie „film o wojnie”.", theme="kultura",
   tr="Dziś wieczorem oglądam z tatą film wojenny.", gloss={"guerra": "wojna"})
it("PS","su.topic","Kolega pyta, czym zajmuje się twoja siostra na studiach. Powiedz, że pisze pracę dyplomową o Caravaggiu.\n(mia sorella / scrivere / una tesi / Caravaggio)",
   "Mia sorella scrive una tesi su Caravaggio.",
   var=["Mia sorella sta scrivendo una tesi su Caravaggio.","Mia sorella scrive la tesi su Caravaggio.",
        "Mia sorella sta scrivendo la tesi su Caravaggio.","Mia sorella scrive la sua tesi su Caravaggio."],
   expl="Caravaggio jest tematem pracy → *una tesi su Caravaggio*. *Di Caravaggio* znaczyłoby, że to on ją napisał.",
   hint="Po polsku „praca o”. Kto jest autorem, a kto tematem?", theme="szkoła",
   tr="Moja siostra pisze pracę dyplomową o Caravaggiu.")
it("PS","su.topic","Na zebraniu nie zgadzasz się z Lucą w jednej sprawie. Powiedz to.\n(non essere d'accordo / Luca / questo punto)",
   "Non sono d'accordo con Luca su questo punto.",
   var=["Su questo punto non sono d'accordo con Luca.","Non sono d'accordo su questo punto con Luca.",
        "Con Luca non sono d'accordo su questo punto."],
   expl="Z kim się nie zgadzasz → *con Luca*. W jakiej sprawie → *su questo punto*.",
   hint="Potrzebujesz dwóch różnych przyimków: przed osobą i przed sprawą.", theme="praca",
   l1="Po polsku „zgadzać się z kimś w czymś”, po włosku *d'accordo con qualcuno su qualcosa*.",
   tr="Nie zgadzam się z Lucą w tej kwestii.")
it("CT","su.topic","Ho comprato un libro ___ Umberto Eco: l'ha scritto lui da giovane.\nHo comprato un libro ___ Umberto Eco: l'ha scritto un suo studente.","di | su",
   expl="Eco jest autorem → *un libro di Umberto Eco*. Napisał go student, a Eco jest tematem → *un libro su Umberto Eco*.",
   hint="Przeczytaj, kto napisał książkę w każdym zdaniu.", theme="kultura",
   l1="Po polsku „książka Eco” i „książka o Eco”, po włosku *di* i *su*.",
   tr="Kupiłem książkę Umberta Eco: napisał ją za młodu. / Kupiłem książkę o Umbercie Eco: napisał ją jego student.")

# ---------- su.media
it("GF","su.media","Ho scritto ___ Giulia su WhatsApp, ma non ha ancora risposto.","a",
   expl="Giulia dostaje wiadomość → *ho scritto a Giulia*. *Su WhatsApp* mówi, gdzie ją wysłano.",
   hint="Po polsku „pisać do Giulii”. Giulia nie jest miejscem, tylko osobą.",
   l1="Po polsku „pisać do kogoś”, po włosku *scrivere a qualcuno*.", theme="technologia",
   tr="Napisałem do Giulii na WhatsAppie, ale jeszcze nie odpisała.")
it("MC","su.media","Cerco sempre le parole nuove ___ Google prima di chiedere a mio fratello.","su",opts=["su","in","da"],
   expl="Wyszukiwarka i portal to miejsce w sieci → *su Google*, tak jak *su internet*.",
   hint="Po polsku „w Google”, ale włoski traktuje strony jak powierzchnię.",
   l1="Po polsku „w Google”, „w internecie”, po włosku *su Google*, *su internet*.", theme="technologia",
   tr="Zawsze szukam nowych słów w Google, zanim zapytam brata.")
it("SF","su.media","Ho letto questa notizia in Facebook, ma forse non è vera.","Ho letto questa notizia su Facebook, ma forse non è vera.",ok=False,
   expl="Portal społecznościowy → *su Facebook*. *In* pasuje tylko do *in internet*, i to rzadziej niż *su*.",
   hint="Po polsku „na Facebooku”. Czy polski przyimek tu prowadzi dobrze?", theme="wiadomości",
   l1="Po polsku „w internecie”, ale „na Facebooku”; po włosku w obu razach najczęściej *su*.",
   tr="Przeczytałem tę wiadomość na Facebooku, ale może nie jest prawdziwa.")
it("SF","su.media","Ti mando le foto su WhatsApp stasera.","Ti mando le foto su WhatsApp stasera.",ok=True,
   expl="Zdanie jest poprawne: wysyłasz zdjęcia w aplikacji → *su WhatsApp*.",
   hint="Po polsku „przez WhatsAppa”. Czy włoski też potrzebuje tu „przez”?", theme="technologia",
   l1="Po polsku „przez WhatsAppa”, po włosku *su WhatsApp*.",
   tr="Wyślę ci zdjęcia na WhatsAppie wieczorem.")
it("PS","su.media","Opowiadasz o koleżance z liceum, Annie. Powiedz, że widzisz jej zdjęcia na Instagramie.\n(vedere / le foto / Anna / Instagram)",
   "Vedo le foto di Anna su Instagram.",
   var=["Su Instagram vedo le foto di Anna.","Ho visto le foto di Anna su Instagram.","Su Instagram ho visto le foto di Anna."],
   expl="Zdjęcia należą do Anny → *le foto di Anna*. Portal → *su Instagram*.",
   hint="W zdaniu są dwa przyimki: przed imieniem i przed nazwą portalu.", theme="technologia",
   tr="Widzę zdjęcia Anny na Instagramie.")
it("PS","su.media","Znajomy pyta, gdzie kupujesz książki. Powiedz, że kupujesz je tylko w internecie.\n(comprare / libri / solo / internet)",
   "Compro libri solo su internet.",
   var=["Compro i libri solo su internet.","Compro libri solo in internet.","Compro i libri solo in internet.",
        "Compro libri soltanto su internet.","Compro i libri soltanto su internet.","I libri li compro solo su internet."],
   expl="Internet → *su internet*. *In internet* też się zdarza, ale *su* jest częstsze.",
   hint="Po polsku „w internecie”. Który przyimek wybiera włoski przy sieci?", theme="zakupy",
   l1="Po polsku „w internecie”, po włosku zwykle *su internet*.",
   tr="Kupuję książki tylko w internecie.")
it("CT","su.media","Ho visto Marco ___ Instagram: era in vacanza con la famiglia.\nHo visto Marco ___ Roma: era in vacanza con la famiglia.","su | a",
   expl="Zdjęcie w aplikacji → *su Instagram*. Miasto → *a Roma*.",
   hint="W jednym zdaniu spotykasz Marca naprawdę, w drugim tylko na ekranie.", theme="czas wolny",
   tr="Widziałem Marca na Instagramie: był na wakacjach z rodziną. / Widziałem Marca w Rzymie: był na wakacjach z rodziną.")

# ---------- su.ratio
it("MC","su.ratio","In Italia quattro persone ___ dieci leggono almeno un libro ogni anno.","su",opts=["su","di","da"],
   expl="Proporcja „ile z ilu” → *quattro su dieci*.",
   hint="Po polsku „czterech z dziesięciu”. Czy ktoś tu skądś przychodzi albo coś w czymś jest?",
   l1="Po polsku „czterech z dziesięciu”, po włosku *quattro su dieci*.", theme="kultura",
   tr="We Włoszech cztery osoby na dziesięć czytają co najmniej jedną książkę rocznie.")
it("SF","su.ratio","Otto di dieci clienti pagano con la carta.","Otto su dieci clienti pagano con la carta.",ok=False,
   expl="Proporcja „ile z ilu” → *otto su dieci*. *Di* nie wyraża proporcji.",
   hint="Po polsku „ośmiu z dziesięciu”. Jak włoski mówi o proporcji?", theme="zakupy",
   l1="Po polsku „z dziesięciu”, a *z* kusi, żeby dać *di* albo *da*.",
   tr="Ośmiu na dziesięciu klientów płaci kartą.")
it("SF","su.ratio","Due ragazzi da cinque hanno la febbre oggi.","Due ragazzi su cinque hanno la febbre oggi.",ok=False,
   expl="Proporcja → *due su cinque*. *Da* nie wyraża części z całości.",
   hint="Po polsku „dwóch z pięciu”. Czy ktoś tu skądś przychodzi?", theme="zdrowie",
   l1="Po polsku „z pięciu”; *z* kusi, żeby dać *da*.",
   tr="Dwóch chłopców na pięciu ma dziś gorączkę.")
it("SF","su.ratio","Solo uno studente su tre ha finito il compito in un'ora.","Solo uno studente su tre ha finito il compito in un'ora.",ok=True,
   expl="Zdanie jest poprawne: proporcja → *uno su tre*, czas wykonania → *in un'ora*.",
   hint="Sprawdź oba przyimki: przy liczbach i przy czasie.", theme="szkoła",
   tr="Tylko jeden uczeń na trzech skończył zadanie w godzinę.")
it("PS","su.ratio","Opowiadasz o zwyczajach w biurze. Powiedz, że siedmiu na dziesięciu kolegów pije kawę bez cukru.\n(sette / dieci / colleghi / bere / il caffè / senza zucchero)",
   "Sette colleghi su dieci bevono il caffè senza zucchero.",
   var=["Sette su dieci colleghi bevono il caffè senza zucchero.","Sette colleghi su dieci bevono caffè senza zucchero.",
        "Sette su dieci colleghi bevono caffè senza zucchero.","7 colleghi su 10 bevono il caffè senza zucchero.",
        "7 su 10 colleghi bevono il caffè senza zucchero."],
   expl="Proporcja → *sette su dieci*. Rzeczownik może stać przed *su* albo po liczbie.",
   hint="Po polsku „z dziesięciu”. Jak wyrazić proporcję?", theme="praca",
   tr="Siedmiu na dziesięciu kolegów pije kawę bez cukru.", gloss={"bevono": "piją"})
it("PS","su.ratio","Kolega pyta o wynik twojego egzaminu. Powiedz, jaki masz wynik: 27 punktów na 30.\n(prendere / ventisette / trenta)",
   "Ho preso ventisette su trenta.",
   var=["Ho preso 27 su 30.","Ho preso un ventisette su trenta.","Ho preso un 27 su 30."],
   expl="Ocena jako punkty z maksimum → *ventisette su trenta*.",
   hint="Polskie „na” tu akurat prowadzi dobrze.", theme="szkoła",
   tr="Dostałem 27 na 30.")
it("CT","su.ratio","Tre bicchieri ___ cinque sono rotti.\nTre bicchieri ___ vino, per favore.","su | di",
   expl="Ile z ilu → *tre su cinque*. Co jest w kieliszkach → *tre bicchieri di vino*.",
   hint="W jednym zdaniu liczysz część całości, w drugim zamawiasz napój.", theme="jedzenie",
   tr="Trzy szklanki na pięć są stłuczone. / Trzy kieliszki wina poproszę.")

# ---------- su.place
it("GF","su.place","D'estate passo tutte le domeniche ___ spiaggia con i bambini.","in",
   expl="Bez rodzajnika mówisz *in spiaggia*. *Su* potrzebuje *una* albo *questa*, na przykład *su una spiaggia*.",
   hint="Przed *spiaggia* nie ma *una* ani *questa*.",
   l1="Po polsku „na plaży”, po włosku *in spiaggia* albo *su una spiaggia*.", theme="czas wolny",
   tr="Latem spędzam wszystkie niedziele na plaży z dziećmi.")
it("GF","su.place","Stasera siamo ___ cena da Marco, torniamo tardi.","a",
   expl="Posiłek jako wydarzenie → *a cena*, jak *a pranzo*.",
   hint="Po polsku „na kolacji”. Czy kolacja jest powierzchnią?",
   l1="Po polsku „na kolacji”, po włosku *a cena*, nie *su*.", theme="rodzina",
   tr="Dziś wieczorem jesteśmy na kolacji u Marka, wrócimy późno.")
it("MC","su.place","Mia nonna vive ___ Sicilia, in un paese vicino a Palermo.","in",opts=["in","su","a"],
   expl="Duża wyspa jak region → *in Sicilia*.",
   hint="Po polsku „na Sycylii”. Sycylia to region Włoch.",
   l1="Po polsku „na Sycylii”, po włosku *in Sicilia*, nie *su*.", theme="rodzina",
   tr="Moja babcia mieszka na Sycylii, w miasteczku niedaleko Palermo.")
it("MC","su.place","Abbiamo mangiato un panino ___ una panchina, vicino a una fontana.","su",opts=["su","in","a"],
   expl="Ławka to powierzchnia, na której się siedzi → *su una panchina*.",
   hint="Gdzie się siedzi: w ławce czy na niej?", theme="miasto",
   tr="Zjedliśmy kanapkę na ławce, przy fontannie.")
it("SF","su.place","Quest'estate andiamo su Sardegna con i nostri amici.","Quest'estate andiamo in Sardegna con i nostri amici.",ok=False,
   expl="Duża wyspa jak region → *in Sardegna*.",
   hint="Po polsku „na Sardynię”. Czy polski przyimek tu prowadzi dobrze?", theme="podróże",
   l1="Po polsku „na Sardynię”, po włosku *in Sardegna*.",
   tr="Tego lata jedziemy na Sardynię z przyjaciółmi.")
it("SF","su.place","Domani Paolo va su Capri con la sua ragazza.","Domani Paolo va a Capri con la sua ragazza.",ok=False,
   expl="Mała wyspa jak miasto → *a Capri*.",
   hint="Po polsku „na Capri”. Capri traktuje się jak miasto.", theme="podróże",
   l1="Po polsku „na Capri”, po włosku *a Capri*.",
   tr="Jutro Paolo jedzie na Capri ze swoją dziewczyną.")
it("SF","su.place","Ci sono troppi turisti su quest'isola in agosto.","Ci sono troppi turisti su quest'isola in agosto.",ok=True,
   expl="Zdanie jest poprawne: wyspa bez nazwy, z *questa*, to powierzchnia → *su quest'isola*. Miesiąc → *in agosto*.",
   hint="Nie ma tu nazwy wyspy. Sprawdź też przyimek przy miesiącu.", theme="podróże",
   tr="W sierpniu na tej wyspie jest za dużo turystów.")
it("SF","su.place","Il gatto dorme in balcone tutto il pomeriggio.","Il gatto dorme in balcone tutto il pomeriggio.",ok=True,
   var=["Il gatto dorme sul balcone tutto il pomeriggio."],
   expl="Zdanie jest poprawne: bez rodzajnika mówisz *in balcone*, tak jak *in spiaggia*.",
   hint="Przed *balcone* nie ma *un* ani *questo*.", theme="dom",
   l1="Po polsku „na balkonie”, po włosku *in balcone* albo *su un balcone*.",
   tr="Kot śpi na balkonie całe popołudnie.")
it("PS","su.place","Marta pyta, gdzie jesteś. Powiedz, że czekasz na nią na ławce.\n(aspettare / te / una panchina)",
   "Ti aspetto su una panchina.",
   var=["Ti sto aspettando su una panchina.","Aspetto te su una panchina.","Ti aspetto seduto su una panchina.","Ti aspetto seduta su una panchina.",
        "Ti aspetto sopra una panchina."],
   expl="*Aspettare* bierze osobę bez przyimka → *ti aspetto*. Ławka → *su una panchina*.",
   hint="Po polsku „czekam na ciebie”. Ile tu naprawdę jest przyimków?", theme="miasto",
   l1="Po polsku „czekać na kogoś”, po włosku *aspettare qualcuno* bez przyimka.",
   tr="Czekam na ciebie na ławce.")
it("PS","su.place","Opowiadasz o niedzieli nad morzem. Powiedz, że byliście na plaży cały dzień.\n(domenica / essere / spiaggia / tutto il giorno)",
   "Domenica siamo stati in spiaggia tutto il giorno.",
   var=["Domenica siamo stati tutto il giorno in spiaggia.","Siamo stati in spiaggia tutto il giorno domenica.",
        "Domenica siamo state in spiaggia tutto il giorno.","Domenica siamo stati sulla spiaggia tutto il giorno.",
        "Domenica siamo rimasti in spiaggia tutto il giorno.","Domenica siamo stati al mare tutto il giorno."],
   expl="Bez rodzajnika → *in spiaggia*. *Su* potrzebuje *una*, na przykład *su una spiaggia*.",
   hint="W podpowiedzi *spiaggia* stoi bez *una*.", theme="czas wolny",
   l1="Po polsku „na plaży”, po włosku *in spiaggia*.",
   tr="W niedzielę byliśmy na plaży cały dzień.")
it("CT","su.place","Lavoro ___ Sicilia da tre anni.\nLavoro ___ un'isola molto piccola da tre anni.","in | su",
   expl="Sycylia to region → *in Sicilia*. Wyspa bez nazwy, z *una* → *su un'isola*.",
   hint="Porównaj: w jednym zdaniu jest nazwa regionu, w drugim *una*.", theme="praca",
   l1="Po polsku w obu zdaniach „na”, po włosku *in Sicilia*, ale *su un'isola*.",
   tr="Pracuję na Sycylii od trzech lat. / Pracuję na bardzo małej wyspie od trzech lat.")

# ---------- su.road
it("GF","su.road","Qui non passano macchine, quindi i bambini giocano ___ strada fino a sera.","in",var=["per"],
   expl="Ludzie przebywający na ulicy → *in strada* (albo *per strada*). *Su* zostaje dla rzeczy na nawierzchni.",
   hint="Kto tu jest na ulicy: dzieci czy coś, co leży na asfalcie?",
   l1="Po polsku „na ulicy”, po włosku *in strada*, nie *su strada*.", theme="miasto",
   tr="Tu nie jeżdżą samochody, więc dzieci bawią się na ulicy do wieczora.")
it("MC","su.road","Attenzione a quella curva: c'è olio ___ questa strada.","su",opts=["su","in","a"],
   expl="Olej leży na nawierzchni → *su questa strada*.",
   hint="Gdzie jest olej: na asfalcie czy w czymś?", theme="miasto",
   tr="Uważaj na ten zakręt: na tej drodze jest olej.")
it("SF","su.road","Ho incontrato Paolo su strada ieri sera.","Ho incontrato Paolo in strada ieri sera.",ok=False,
   var=["Ho incontrato Paolo per strada ieri sera."],
   expl="Osoba na ulicy → *in strada* albo *per strada*. *Su* bez rodzajnika tu nie pasuje.",
   hint="Po polsku „na ulicy”. Kto tu jest na ulicy: człowiek czy coś na asfalcie?", theme="miasto",
   l1="Po polsku „na ulicy”, po włosku *in strada* albo *per strada*.",
   tr="Spotkałem wczoraj wieczorem Paola na ulicy.")
it("SF","su.road","C'è ancora neve su quella strada di montagna.","C'è ancora neve su quella strada di montagna.",ok=True,
   expl="Zdanie jest poprawne: śnieg leży na nawierzchni → *su quella strada*. Rodzaj drogi → *strada di montagna*.",
   hint="Sprawdź oba przyimki: co leży na drodze i jaka to droga.", theme="pogoda",
   tr="Na tej górskiej drodze wciąż leży śnieg.")
it("PS","su.road","Ostrzeż kolegę przed wyjazdem: na tej drodze jest lód.\n(esserci / ghiaccio / questa strada)",
   "C'è ghiaccio su questa strada.",
   var=["Su questa strada c'è ghiaccio.","C'è del ghiaccio su questa strada.","Su questa strada c'è del ghiaccio.",
        "C'è ghiaccio sopra questa strada."],
   expl="Lód leży na nawierzchni → *su questa strada*.",
   hint="Co tu jest na drodze: ludzie czy coś na asfalcie?", theme="pogoda",
   tr="Na tej drodze jest lód.")
it("PS","su.road","Dzwonisz do znajomej z centrum miasta w sobotę. Powiedz, że na ulicy jest mnóstwo ludzi.\n(esserci / molta gente / strada)",
   "C'è molta gente in strada.",
   var=["C'è molta gente per strada.","In strada c'è molta gente.","Per strada c'è molta gente.",
        "C'è tanta gente in strada.","C'è tanta gente per strada."],
   expl="Ludzie na ulicy → *in strada* albo *per strada*. *Su* zostaje dla rzeczy na nawierzchni.",
   hint="Po polsku „na ulicy”. Kto tu jest: ludzie czy coś na asfalcie?", theme="miasto",
   l1="Po polsku „na ulicy”, po włosku *in strada*.",
   tr="Na ulicy jest mnóstwo ludzi.")

# ---------- su.vehicle
it("GF","su.vehicle","Ogni mattina vado in ufficio ___ autobus: ci metto venti minuti.","in",
   expl="Środek transportu bez rodzajnika → *in autobus*. *Su* potrzebuje *un* albo *questo*, na przykład *su un autobus*.",
   hint="Przed *autobus* nie ma *un* ani *questo*.", theme="praca",
   l1="Po polsku „autobusem”, po włosku *in autobus*.",
   tr="Każdego ranka jeżdżę do biura autobusem: zajmuje mi to dwadzieścia minut.")
it("MC","su.vehicle","Domani vado a Torino ___ treno o in macchina?","in",opts=["in","su","con"],
   expl="Sposób podróży bez rodzajnika → *in treno*, tak jak *in macchina*. *Su treno* bez rodzajnika nie istnieje.",
   hint="Spójrz na drugą część pytania: *in macchina*.", theme="podróże",
   tr="Jutro jadę do Turynu pociągiem czy samochodem?")
it("SF","su.vehicle","Domani vado a Bologna su treno, non in macchina.","Domani vado a Bologna in treno, non in macchina.",ok=False,
   var=["Domani vado a Bologna con il treno, non in macchina.","Domani vado a Bologna col treno, non in macchina."],
   expl="Środek transportu bez rodzajnika → *in treno*. *Su* stoi tylko z *un* albo *questo*, na przykład *su un treno*.",
   hint="Przed *treno* nie ma *un* ani *questo*.", theme="podróże",
   l1="Po polsku „pociągiem”, po włosku *in treno*.",
   tr="Jutro jadę do Bolonii pociągiem, nie samochodem.")
it("SF","su.vehicle","Ho dimenticato l'ombrello su un autobus.","Ho dimenticato l'ombrello su un autobus.",ok=True,
   expl="Zdanie jest poprawne: na pokładzie konkretnego pojazdu, z *un* → *su un autobus*.",
   hint="Po polsku „w autobusie”. Przed *autobus* stoi *un*.", theme="miasto",
   l1="Po polsku „w autobusie”, po włosku *su un autobus* albo *in autobus*.",
   tr="Zostawiłem parasol w autobusie.")
it("PS","su.vehicle","Piszesz SMS do Marty, która czeka na dworcu. Napisz, że już jesteś w pociągu.\n(essere / già / treno)",
   "Sono già in treno.",
   var=["Sono già sul treno.","Già sono in treno.","Sono in treno già."],
   expl="Pociąg bez rodzajnika → *in treno*. Z rodzajnikiem będzie *sul treno*, które poznasz później.",
   hint="W podpowiedzi *treno* stoi bez *un*.", theme="podróże",
   l1="Po polsku „w pociągu”, po włosku *in treno*.",
   tr="Jestem już w pociągu.")
it("PS","su.vehicle","Spóźniasz się na spotkanie. Wyjaśnij, że wsiadasz przez pomyłkę do złego autobusu.\n(salire / un autobus sbagliato)",
   "Sono salito su un autobus sbagliato.",
   var=["Sono salita su un autobus sbagliato.","Sono salito sull'autobus sbagliato.","Sono salita sull'autobus sbagliato.",
        "Sono salito in un autobus sbagliato.","Sono salita in un autobus sbagliato."],
   expl="Wsiadasz na pokład pojazdu z *un* → *salire su un autobus*.",
   hint="Po polsku „wsiąść do”. Czy włoski wsiada „do” czy „na”?", theme="miasto",
   l1="Po polsku „wsiąść do autobusu”, po włosku *salire su un autobus*.",
   tr="Wsiadłem do złego autobusu.")
it("CT","su.vehicle","Salgo ___ questo autobus, ti chiamo dopo.\nScendo ___ questo autobus, ti chiamo dopo.","su | da",
   var=["in | da"],
   expl="Wsiadasz → *salgo su questo autobus*. Wysiadasz, wychodzisz z pojazdu → *scendo da questo autobus*.",
   hint="Porównaj czasowniki: jeden znaczy „wejść”, drugi „wyjść”.", theme="miasto",
   l1="Po polsku „wsiadam do” i „wysiadam z”, po włosku *salire su* i *scendere da*.",
   tr="Wsiadam do tego autobusu, zadzwonię później. / Wysiadam z tego autobusu, zadzwonię później.")

# ---------- q.su
it("GF","q.su","___ che cosa parlate tu e Marco da un'ora?","Di",
   expl="*Parlare* łączy się z *di*, więc pytanie też → *Di che cosa parlate?*",
   hint="Spójrz na czasownik w pytaniu.",
   l1="Po polsku „o czym rozmawiacie?”, po włosku *Di che cosa parlate?*", theme="rodzina",
   tr="O czym rozmawiacie z Markiem od godziny?")
it("GF","q.su","___ quale argomento fai la presentazione di venerdì?","Su",
   expl="Temat prezentacji → *Su quale argomento?* Na początku pytania wielka litera.",
   hint="Po polsku „na jaki temat”. Tu nikt z nikim nie rozmawia.", theme="praca",
   tr="Na jaki temat robisz piątkową prezentację?", gloss={"argomento": "temat"})
it("MC","q.su","___ chi è questa borsa? Qualcuno l'ha lasciata su una sedia.","Di",opts=["Di","Su","Da"],
   expl="Pytanie o właściciela → *Di chi è?* *Su una sedia* mówi tylko, gdzie leży torba.",
   hint="Odpowiedź będzie brzmiała: „to torba Laury”.", theme="biuro",
   tr="Czyja jest ta torba? Ktoś zostawił ją na krześle.")
it("SF","q.su","Su che ora parte l'ultimo treno per Firenze?","A che ora parte l'ultimo treno per Firenze?",ok=False,
   expl="Pytanie o godzinę → *A che ora?* Polskie „o której” kusi, żeby dać *su* albo *di*.",
   hint="Po polsku „o której”. Jak włoski pyta o godzinę?", theme="podróże",
   l1="Po polsku „o której”, po włosku *A che ora?*",
   tr="O której odjeżdża ostatni pociąg do Florencji?")
it("SF","q.su","Di che cosa parla il film che hai visto ieri?","Di che cosa parla il film che hai visto ieri?",ok=True,
   expl="Zdanie jest poprawne: *parlare* łączy się z *di*, także gdy mówi film albo książka.",
   hint="Po polsku „o czym jest film?”. Jaki przyimek bierze *parlare*?", theme="kultura",
   l1="Po polsku „o czym”, po włosku przy *parlare* → *Di che cosa?*",
   tr="O czym jest film, który wczoraj widziałeś?")
it("PS","q.su","Koleżanka kończy studia. Zapytaj ją, na jaki temat pisze pracę dyplomową.\n(quale argomento / scrivere / la tesi)",
   "Su quale argomento scrivi la tesi?",
   var=["Su che argomento scrivi la tesi?","Su quale argomento scrivi la tua tesi?","Su che argomento scrivi la tua tesi?",
        "Su quale argomento stai scrivendo la tesi?","Su che argomento stai scrivendo la tesi?"],
   expl="Temat pracy → *Su quale argomento?*",
   hint="Po polsku „na jaki temat”. Polskie *na* tu akurat prowadzi dobrze.", theme="szkoła",
   tr="Na jaki temat piszesz pracę dyplomową?", gloss={"argomento": "temat"})
it("PS","q.su","Kolega wrócił z kina. Zapytaj go, o czym jest film.\n(che cosa / parlare / il film)",
   "Di che cosa parla il film?",
   var=["Di cosa parla il film?","Di che parla il film?","Il film di che cosa parla?","Il film di cosa parla?"],
   expl="*Parlare* łączy się z *di* → *Di che cosa parla il film?*",
   hint="Jaki przyimek bierze czasownik z podpowiedzi?", theme="kultura",
   l1="Po polsku „o czym jest film?”, po włosku *Di che cosa parla il film?*",
   tr="O czym jest ten film?")
it("CT","q.su","___ quale argomento fai la tesi?\n___ quale città sei?","Su | Di",
   expl="Temat → *Su quale argomento?* Pochodzenie → *Di quale città sei?*",
   hint="Jedno pytanie dotyczy pracy, drugie tego, skąd ktoś jest.", theme="szkoła",
   tr="Na jaki temat robisz pracę dyplomową? / Z jakiego miasta jesteś?", gloss={"argomento": "temat"})

with open(OUT, "w", encoding="utf-8") as f:
    for n, d in enumerate(I, 1):
        f.write(json.dumps(dict(id=f"L06-{n:03d}", **d), ensure_ascii=False) + "\n")
from collections import Counter
print(len(I), Counter(d["type"] for d in I), Counter(d["target"] for d in I))
sf = [d for d in I if d["type"] == "SF"]; print("SF ok", sum(d["ok"] for d in sf), len(sf))
g = [d["answer"].lower() for d in I if d["type"] in ("GF", "MC")]; print("su share", g.count("su"), len(g))
