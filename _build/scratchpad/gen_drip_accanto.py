import json
T="loc.accanto.a"; CS=["TS-SPACE"]
out=[]
def add(ty,prompt,answer="",variants=None,options=None,expl="",hint="",mode="prod",theme="miasto",tr="",unlock="ic",gloss=None,l1="",**x):
    d={"id":"D-%s-%03d"%(T,len(out)+1),"type":ty,"target":T,"prompt":prompt,"answer":answer or prompt,"variants":variants or [],
       "options":options,"ok":None,"expl":expl,"hint":hint,"mode":mode,"confusion_set":CS,"l1_contrast":l1,"theme":theme,"gloss":gloss or {},"unlock":unlock}
    if ty!="IC": d["tr"]=tr
    d.update(x); out.append(d)
add("IC","accanto a",mode="none",unlock="",it="accanto a",pl="obok, przy",ex={"it":"Il mio posto al cinema è accanto al corridoio.","pl":"Moje miejsce w kinie jest przy przejściu."},
    congruent="n",contrast="Po polsku „obok kogoś, czegoś” (dopełniacz, *kogo? czego?*) nie ma przyimka po „obok”, po włosku *accanto a* ma przyimek *a*.",
    forms=["accanto a","accanto al","accanto allo","accanto alla","accanto all'","accanto ai","accanto agli","accanto alle"])
add("PI","In questa foto Anna sta in piedi ___ Marco e lo tiene per il braccio. (obok)","accanto a",options=["accanto a","davanti a","dietro a","in cima a"],mode="comp",
    expl="Stoją tuż obok siebie → <b>accanto a</b> *Marco*. *Davanti a* i *dietro a* ustawiają ją przed nim albo za nim.",hint="Zdanie podaje, jak Anna trzyma Marca: *lo tiene per il braccio*.",theme="rodzina",tr="Na tym zdjęciu Anna stoi obok Marca i trzyma go pod ramię.")
add("PI","Sul divano c'era un solo posto libero e la nonna si è seduta ___ me. (obok)","accanto a",options=["accanto a","davanti a","dietro a","in cima a"],mode="comp",
    expl="Siedzą obok siebie na jednej kanapie → <b>accanto a</b> *me*. *Davanti a* i *dietro a* oznaczają przód i tył.",hint="Przeczytaj, co mówi zdanie o *posto libero* na *divano*.",theme="rodzina",tr="Na kanapie było tylko jedno wolne miejsce i babcia usiadła obok mnie.",variants=["vicino a"])
add("PC","obok (stacji)","accanto alla stazione",variants=["accanto a una stazione"],expl="Obok czegoś → *accanto a*: <b>accanto alla</b> *stazione*.",theme="podróże",tr="obok stacji")
add("PC","obok (mnie)","accanto a me",variants=["accanto a noi"],expl="Przed zaimkiem osobowym *accanto a* zostaje bez zmian: <b>accanto a</b> *me*.",theme="rodzina",tr="obok mnie")
add("GF","Alla riunione mi sono seduta ___ finestra, perché in sala faceva troppo caldo.","accanto alla",variants=["vicino alla"],
    expl="Obok okna → *accanto a* + rodzajnik: <b>accanto alla</b> *finestra*.",hint="Rzeczownik *finestra* jest rodzaju żeńskiego.",theme="biuro",tr="Na zebraniu usiadłam obok okna, bo w sali było zbyt gorąco.")
add("GF","La farmacia è ___ ospedale, quindi è aperta anche di notte.","accanto all'",variants=["vicino all'"],
    expl="Obok budynku → *accanto a* + rodzajnik; przed samogłoską <b>accanto all'</b>*ospedale*.",hint="Pierwsza głoska słowa *ospedale* ma znaczenie.",theme="zdrowie",tr="Apteka jest obok szpitala, więc jest otwarta także w nocy.")
add("PF","Turysta pyta, gdzie jest kino. Powiedz, że obok teatru.","Il cinema è accanto al teatro.",
    variants=["È accanto al teatro.","Il cinema si trova accanto al teatro.","Accanto al teatro.","È vicino al teatro, accanto al bar."],expl="Obok czegoś → *accanto a*: <b>accanto al</b> *teatro*.",theme="miasto",tr="Kino jest obok teatru.")
add("FX","Pamiętaj: accanto a qualcuno / qualcosa.\nMio zio abita accanto banca.","Mio zio abita accanto alla banca.",unlock="learned",
    expl="Po *accanto* potrzebny jest przyimek *a*: <b>accanto alla</b> *banca*.",hint="Po *accanto* brakuje elementu przed rzeczownikiem.",
    l1="Po polsku „obok banku” nie ma przyimka po „obok”, po włosku *accanto alla banca* ma przyimek *a*.",theme="miasto",tr="Mój wujek mieszka obok banku.")
with open("banks/drip/loc.accanto.a.jsonl","w",encoding="utf8") as f:
    for d in out: f.write(json.dumps(d,ensure_ascii=False)+"\n")
