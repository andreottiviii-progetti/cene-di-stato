#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
esteri_danimarca.py  -  menu e vini dei banchetti della casa reale danese

FONTE
  kongehuset.dk (sito ufficiale della casa reale), pagine "Menu and music" /
  "Menu og musik" (e varianti: "Menu ved frokost", "Music and menu", ...).
  Fonti secondarie (stampa danese) solo per buchi: vanno aggiunte a mano nel
  file strumenti/danimarca_stampa.json (vedi sotto) e restano segnate
  tipo_fonte = "stampa".

METODO
  1. SCARICA: legge la sitemap (https://www.kongehuset.dk/sitemap.xml, copia in
     dati/esteri/grezzi/danimarca/_sitemap.xml), sceglie gli indirizzi il cui
     "slug" contiene "menu", e li scarica uno alla volta. Ogni pagina scaricata
     viene salvata com'e' in dati/esteri/grezzi/danimarca/. Alla riga
     "Vedi anche" di ogni pagina cerca altri indirizzi con "menu" non presenti
     in sitemap e li aggiunge alla coda. Se il programma si ferma, alla
     ripartenza salta cio' che e' gia' salvato (si riprende da dove era).
  2. ANALIZZA: nessuna richiesta di rete. Ogni pagina salvata e' stata riletta a
     mano; la trascrizione strutturata (ospite, occasione, piatti con traduzione
     italiana, vini come scritti) sta nel dizionario CURATO qui sotto. Il programma
     collega ogni evento alle pagine salvate (stessa data), controlla che ogni vino
     trascritto compaia davvero nel testo della pagina (se no avvisa) e scrive
     dati/esteri/danimarca.json. La cantina e' indicata solo se la pagina la scrive;
     le annate solo se scritte. Campo extra "categoria": visita_di_stato = banchetto di Stato,
     gala, capodanno, cena, pranzo, serata, ricevimento, concerto (buffet dopo concerto).

REGOLE DI CORTESIA
  - robots.txt di kongehuset.dk: blocca solo /umbraco/ (controllato a ogni avvio).
  - Una richiesta ogni 3-5 secondi, User-Agent generico (senza nomi o email).
  - Su 429/403/5xx: pausa lunga e nuovo tentativo piu' tardi; non si aggira
    nessun blocco (dopo 3 rifiuti di fila il programma si ferma e si puo'
    rilanciare piu' tardi).

USO
  python -I esteri_danimarca.py scarica
  python -I esteri_danimarca.py analizza

Fonti stampa (stampa danese per anni prima del 2011): non ne sono state trovate con
menu e vini; se ne arrivano, metterle in strumenti/danimarca_stampa.json (lista di
eventi con tipo_fonte "stampa").
"""
import html
import json
import os
import random
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://www.kongehuset.dk"
RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DIR_GREZZI = os.path.join(RADICE, "dati", "esteri", "grezzi", "danimarca")
FILE_INDICE = os.path.join(DIR_GREZZI, "_indice.json")
FILE_SITEMAP = os.path.join(DIR_GREZZI, "_sitemap.xml")
FILE_USCITA = os.path.join(RADICE, "dati", "esteri", "danimarca.json")
FILE_CORREZIONI = os.path.join(RADICE, "strumenti", "danimarca_correzioni.json")
FILE_STAMPA = os.path.join(RADICE, "strumenti", "danimarca_stampa.json")
UA = "Mozilla/5.0 (compatible; ricerca-privata-menu)"

# slug che indicano una pagina di menu
RE_SLUG_MENU = re.compile(r"^menu-|-menu-|-menu$|^musik-og-menu|^music-and-menu", re.I)
RE_SLUG_VISITA = re.compile(
    r"statsbes[oø]g[e]?t?-fra|state-visit-from|indgaende|gallataffel|gala-banquet|gala-dinner|state-banquet|"
    r"officielt-bes[oø]g-fra|official-visit-from|official-visit-to-denmark|officielt-bes[oø]g-i-danmark|"
    r"frankrigs-praesident|frances-president|statsbesoeg-3|aflaegger-officielt-bes[oø]g-i-danmark|"
    r"pay-an-official-visit-to-denmark|pa-officielt-besog-i-danmark|statsbes[oø]get-fra", re.I)
RE_SLUG_ESCLUDI = re.compile(
    r"gasteliste|gaesteliste|gastelisten|guest|tale|speech|blomster|floral|karetrute|coach|akkreditering|"
    r"accreditation|pressem|ordensudveksling|aflys|cancel|udsaet|udskyd|postpone", re.I)
# pagine extra (nessun "menu" nello slug) trovate a mano: da aggiungere qui
EXTRA = []


# ----------------------------------------------------------------- rete
def scarica_url(url, tentativi=3):
    """Scarica una pagina. Ritorna (codice, testo). Non aggira i blocchi."""
    url = urllib.parse.quote(url, safe=":/%?&=#+~@!$'()*,;[]")
    for t in range(tentativi):
        try:
            rq = urllib.request.Request(
                url, headers={"User-Agent": UA, "Accept-Language": "en,da;q=0.8"}
            )
            with urllib.request.urlopen(rq, timeout=40) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 403, 500, 502, 503, 504):
                pausa = 120 * (t + 1)
                print(f"  HTTP {e.code} su {url}: pausa {pausa}s", flush=True)
                time.sleep(pausa)
                continue
            return e.code, ""
        except Exception as e:  # rete
            print(f"  errore {e} su {url}: pausa 60s", flush=True)
            time.sleep(60)
    return 0, ""


def ritmo():
    time.sleep(random.uniform(3.0, 5.0))


def nome_file(url):
    p = urllib.parse.unquote(urllib.parse.urlparse(url).path).strip("/")
    p = re.sub(r"[^A-Za-z0-9._-]+", "__", p)
    return p[:150] + ".html"


def carica_indice():
    if os.path.exists(FILE_INDICE):
        with open(FILE_INDICE, encoding="utf-8") as f:
            return json.load(f)
    return {}


def salva_indice(ind):
    with open(FILE_INDICE, "w", encoding="utf-8") as f:
        json.dump(ind, f, ensure_ascii=False, indent=1)


def controlla_robots():
    s, t = scarica_url(BASE + "/robots.txt", 1)
    vietati = re.findall(r"(?im)^disallow:\s*(\S+)", t)
    print("robots.txt, Disallow:", vietati, flush=True)
    return vietati


def candidati_da_sitemap():
    if not os.path.exists(FILE_SITEMAP):
        s, t = scarica_url(BASE + "/sitemap.xml")
        if s != 200:
            sys.exit("sitemap non scaricata")
        with open(FILE_SITEMAP, "w", encoding="utf-8") as f:
            f.write(t)
        ritmo()
    with open(FILE_SITEMAP, encoding="utf-8") as f:
        t = f.read()
    urls = re.findall(r"<loc>(.*?)</loc>", t)
    out = []
    for u in urls:
        slug = urllib.parse.unquote(u.rstrip("/").split("/")[-1])
        if RE_SLUG_MENU.search(slug):
            out.append(u)
    # seconda passata: pagine di notizie sulle visite di Stato e sui banchetti (il menu
    # a volte e' dentro la pagina della visita, non in una pagina a parte)
    for u in urls:
        path = urllib.parse.unquote(urllib.parse.urlparse(u).path).lower()
        if not re.match(r"^/(menu/)?nyheder/|^/en/(menu/)?news/", path):
            continue
        slug = path.rstrip("/").split("/")[-1]
        if RE_SLUG_VISITA.search(slug) and not RE_SLUG_ESCLUDI.search(slug) and u not in out:
            out.append(u)
    return out


def link_menu_in_pagina(testo):
    trov = set()
    for h in re.findall(r'href="(/[^"#?]+)"', testo):
        slug = urllib.parse.unquote(h.rstrip("/").split("/")[-1])
        if RE_SLUG_MENU.search(slug) and "/umbraco/" not in h:
            trov.add(BASE + h)
    return trov


def comando_scarica():
    os.makedirs(DIR_GREZZI, exist_ok=True)
    vietati = controlla_robots()
    ind = carica_indice()
    coda = list(dict.fromkeys(candidati_da_sitemap() + EXTRA + list(ind.keys())))
    visti = set()
    rifiuti = 0
    while coda:
        u = coda.pop(0)
        if u in visti:
            continue
        visti.add(u)
        if any(urllib.parse.urlparse(u).path.startswith(v) for v in vietati if v != "/"):
            continue
        f = os.path.join(DIR_GREZZI, nome_file(u))
        if u in ind and ind[u].get("stato") == 200 and os.path.exists(f):
            testo = open(f, encoding="utf-8").read()
        else:
            print("scarico", u, flush=True)
            s, testo = scarica_url(u)
            ind[u] = {"stato": s, "file": os.path.basename(f)}
            if s == 200:
                with open(f, "w", encoding="utf-8") as fo:
                    fo.write(testo)
                rifiuti = 0
            elif s in (0, 403, 429):
                rifiuti += 1
                if rifiuti >= 3:
                    salva_indice(ind)
                    sys.exit("troppi rifiuti di fila: mi fermo, riprovare piu' tardi")
            salva_indice(ind)
            ritmo()
        for n in link_menu_in_pagina(testo):
            if n not in visti and n not in coda:
                coda.append(n)
                print("  nuovo da 'vedi anche':", n, flush=True)
    salva_indice(ind)
    print("fine scaricamento:", sum(1 for v in ind.values() if v["stato"] == 200), "pagine")


# ----------------------------------------------------------------- analisi
MESI = {
    "januar": 1, "februar": 2, "marts": 3, "april": 4, "maj": 5, "juni": 6, "juli": 7,
    "august": 8, "september": 9, "oktober": 10, "november": 11, "december": 12,
    "january": 1, "february": 2, "march": 3, "may": 5, "june": 6, "july": 7,
    "october": 10,
}
RE_DATA = re.compile(r"(\d{1,2})\.?(?:st|nd|rd|th)?\s+([A-Za-zæøå]+)\s+(\d{4})")
RE_SEP = re.compile(r"^([\s\*\.\-–—…?•~_=]{1,}|v{1,4}|V{1,4})$")
RE_TITOLO_VINO = re.compile(r"^(vin|vine|vinene|wine|wines|drikkevarer|beverages)\W*$", re.I)
RE_TITOLO_MUSICA = re.compile(r"^(music|musik|musique)\b[:/ ]?", re.I)
RE_TITOLO_MENU = re.compile(r"^(menu|menuen|meny)\b[:/ ]*$", re.I)
RE_ANNO = re.compile(r"\b(1[89]\d\d|20[0-3]\d)\b")
RE_VINO = re.compile(
    r"cahors|champagne|cayx|ca[iï]x|cigaral|cigarel|rosenborg|\bvin\b|wine|vino|sekt|cava|riesling|"
    r"chardonnay|bordeaux|bourgogne|burgundy|sauternes|porto|port\b|madeira|sherry|jerez|rioja|"
    r"mercier|moët|moet|piper|heidsieck|taittinger|pommery|bollinger|ruinart|krug|veuve|"
    r"cuv[ée]e|brut|demi-sec|magnum|\bmg\b|ch[aâ]teau|domaine|chablis|sancerre|chianti|barolo|"
    r"prosecco|cr[ée]mant|calvados|cognac|armagnac|likør|liqueur|whisky|akvavit|snaps",
    re.I,
)


def pulisci(h):
    h = re.sub(r"<br\s*/?>", "\n", h)
    h = re.sub(r"</p>|</div>|</li>|</h\d>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h).replace("\xa0", " ")
    return [re.sub(r"\s+", " ", l).strip() for l in h.split("\n") if l.strip()]


def estrai_pagina(b):
    def uno(rx):
        m = re.search(rx, b, re.S)
        return " ".join(pulisci(m.group(1))) if m else ""

    titolo = uno(r'<h1 class="article-header__content__title">(.*?)</h1>')
    meta = uno(r'article-header__content__meta">(.*?)</div>')
    intro = uno(r'introduction__container__text">(.*?)</p>')
    blocchi = re.findall(r'rich-text__container__content">(.*?)</div>\s*</div>\s*</div>', b, re.S)
    righe = []
    for x in blocchi:
        righe += pulisci(x)
    return titolo, meta, intro, righe


def data_da_testo(t):
    for g, m, a in RE_DATA.findall(t):
        mm = MESI.get(m.lower())
        if mm:
            return "%s-%02d-%02d" % (a, mm, int(g))
    return None


# ----------------------------------------------------------------- dati curati
# Ogni evento e' stato riletto a mano sulla pagina ufficiale. Qui sta la trascrizione
# strutturata: piatti (testo originale + italiano tra parentesi) e vini COME SCRITTI
# sulla pagina. Il programma poi controlla che ogni vino trascritto compaia davvero nel
# testo della pagina scaricata (se no avvisa).
#
# Note valide per tutti gli eventi:
# - "La Cigaralle/Cigarelle du Prince" e "Château de Cayx" sono vini di Cahors (Francia)
#   della tenuta legata al principe consorte Henrik (la pagina scrive solo "Cahors").
# - "Rosenborgvin" e' scritto senza cantina, annata o regione: tipo "non_noto".
# - La cantina e' indicata solo quando la pagina la scrive (Château de Cayx; case di
#   champagne). Per La Cigaralle, Rosenborgvin ecc. e' null.


def V(testo, tipo, cantina=None, annata=None, pv=None, rv=None, nota=None):
    d = {"vino": testo, "cantina": cantina, "annata": annata, "tipo": tipo,
         "paese_vino": pv, "regione_vino": rv}
    if nota:
        d["nota"] = nota
    return d


def CAH(testo, y=None, cantina=None, nota=None):
    return V(testo, "rosso", cantina, y, "Francia", "Cahors", nota)


def CIG(testo, y=None, nota=None):
    return CAH(testo, y, None, nota)


def CAY(testo, y=None, nota=None):
    return CAH(testo, y, "Château de Cayx", nota)


def CHA(testo, cantina, nota=None):
    return V(testo, "bollicine", cantina, None, "Francia", "Champagne", nota)


def MOET(testo="Moët & Chandon Cuvée Spéciale M&H", nota=None):
    return CHA(testo, "Moët & Chandon", nota)


def MERC(testo="Champagne Mercier Cuvée Spéciale M&H", nota=None):
    return CHA(testo, "Mercier", nota)


def PIPER(testo="Piper-Heidsieck Demi-Sec"):
    return CHA(testo, "Piper-Heidsieck", "demi-sec = semisecco")


def ROSEN(testo="Rosenborgvin"):
    return V(testo, "non_noto", nota="Rosenborgvin: nome del vino di casa; la pagina non scrive cantina, annata né regione")


# categoria: visita_di_stato = cena di gala per visita di Stato; gala = altra cena di gala;
# capodanno; cena; pranzo; concerto = cena a buffet dopo il concerto di Fredensborg;
# ricevimento; serata
CURATO = {}


def E(data, categoria, ospite, occasione, luogo, piatti, vini, note="", pagine=None):
    CURATO[data] = {"categoria": categoria, "ospite": ospite, "occasione": occasione,
                    "luogo": luogo, "piatti": piatti, "vini": vini, "note": note,
                    "pagine": pagine or []}


AMA = "Christian VII's Palæ, Amalienborg (Copenaghen)"
CHR = "Christiansborg Slot (Copenaghen)"
FRE = "Fredensborg Slot (Fredensborg)"

E("2011-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale",
  "Nytårskur e -taffel (ricevimento e cena di Capodanno) della regina, ore 19.30", AMA,
  ["Crème vichyssoise (vellutata di porri e patate)",
   "Terrin af vildtlever, salat af rødbede og æble (terrina di fegato di selvaggina, insalata di barbabietola e mela)",
   "Farseret svinebryst, pommes archiduchesse, ærter (petto di maiale ripieno, patate, piselli)",
   "Marcel chokoladekage (torta al cioccolato)"],
  [ROSEN("Rosenborgvin"), CAY("Château de Caïx 1985, Cahors", 1985), MOET("Champagne Moët & Chandon Cuvée Speciale M&H")])

E("2011-10-12", "concerto", "Ospiti del concerto di Fredensborg",
  "Cena a buffet dopo il Fredensborg Slotskoncert (concerto degli allievi del conservatorio ritmico)", FRE,
  ["Græskarflan med rimet torsk (sformato di zucca con merluzzo marinato)",
   "Tigerrejer, muslinger og krydderurtesalat (gamberoni, cozze, insalata di erbe)",
   "Rissalat med muslinger (insalata di riso con cozze)", "Semulje med kylling (semolino con pollo)",
   "Æg mimosa, salat med bønner og kartofler, filopakker med rillette, frikadeller (uova mimosa, insalata di fagioli, pasta fillo, polpette)",
   "Venaison bourguignon, puré af porre og kartoffel (stufato di cacciagione alla borgognona)",
   "Æblefromage, tiramisu, små tærter med solbær i rom, frugtfade (dolci e frutta)"],
  [CIG("La Cigaralle du Prince 2008", 2008), CAY("Château de Cayx 1999", 1999)],
  "La pagina non indica champagne.")

E("2012-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale",
  "Nytårskur e -taffel della regina", AMA,
  ["Kartoffelsuppe med persille (zuppa di patate al prezzemolo)",
   "Fasan à la Bourguignonne, puré di sedano e porro (fagiano alla borgognona)",
   "Profiteroles med blå ost (profiteroles al formaggio erborinato)",
   "Marcelkage med pomerans (torta con arancia amara)"],
  [ROSEN("Rosenborgvin"), CAY("Chateau de Cayx 1995 Magnum", 1995), MOET("Champagne Moët & Chandon Cuvee Special M&H")])

E("2012-01-14", "ricevimento", "Pubblico della serata di gala", "Spuntino 'souper' nell'intervallo della festforestilling (serata di gala) alla DR Koncerthus per i 40 anni di regno", "DR Koncerthuset (Copenaghen)",
  ["Rimmed laks, radise, rygeost, peberrod og karse (salmone, ravanello, ricotta affumicata, rafano)",
   "Kalveterrin, brændt hø, trøffelcreme, tyttebær og urter (terrina di vitello, fieno bruciato, crema di tartufo, mirtilli rossi)",
   "Dehydreret rødbede, solbær og pulveriseret gran (barbabietola disidratata, ribes nero, polvere di abete)",
   "Agurk, stenbiderrogn og creme fraiche (cetriolo, uova di lompo, panna acida)",
   "Sprød croquette af 'klipfisk' (crocchetta di baccalà)", "Karamelliseret løg, ostestøv og timian (cipolla caramellata, polvere di formaggio, timo)",
   "72% chokolade, kaffe og tørret frugt (cioccolato 72%, caffè, frutta secca)"],
  [CIG("La Cigarelle du Prince, Cahors 2008", 2008), CAY("Château de Cayx, Cahors 2008", 2008)])

E("2012-01-15", "gala", "Corte e invitati", "Gallataffel (cena di gala) per i 40 anni di regno della regina Margrethe II", CHR,
  ["Fisketerrin (terrina di pesce)", "Æg mimosa og julesalat (uova mimosa, insalata)",
   "Oksemørbrad, pommes Anna, grønne ærter, sauce bordelaise (filetto di manzo, patate Anna, piselli, salsa bordolese)",
   "Ostetærte (torta al formaggio)", "Jubilæumskage (torta del giubileo)"],
  [CIG("La Cigaralle du Prince 2009 Cahors", 2009), CAY("Chateau de Cayx 2007", 2007, "Accompagnata dalla dicitura 'en l'honneur du 40ème anniversaire du règne'"),
   MERC("Champagne Mercier Cuvée Speciale M&H")])

E("2012-02-01", "cena", "Corpo diplomatico", "Cena della coppia reale per il corpo diplomatico (40 anni di regno)", CHR,
  ["Terrine med vildt og gås (terrina di selvaggina e oca)", "Rosenkål og humus (cavolini e hummus)",
   "Dådyrfilet, sauterede kartofler, rosmarinbagte æbler, pebersauce (filetto di daino, patate, mele al rosmarino, salsa al pepe)",
   "Ostefromage (mousse di formaggio)", "Dadelkage (torta ai datteri)"],
  [CIG("La Cigaralle du Prince 2008 Cahors", 2008), CAY("Chateau de Cayx Cuvée Royale Prestige 1998", 1998), MERC("Champagne Mercier Cuvée Speciale M&H")])

E("2012-03-26", "cena", "Carlo, Principe di Galles, e Camilla, Duchessa di Cornovaglia (visita ufficiale)",
  "Cena della coppia reale per il Principe di Galles e la Duchessa di Cornovaglia", AMA,
  ["Hummerbisque med ravioli (bisque di astice con ravioli)", "Farseret andebryst, kartoffelsoufflé, rosenkål (petto d'anatra ripieno, soufflé di patate, cavolini)",
   "Champignontærte (torta di funghi)", "Dadelkage (torta ai datteri)"],
  [CIG("La Cigaralle du Prince 2008 Cahors", 2008),
   CAY("Chateau de Cayx 2008", 2008, "Accompagnato da 'En l'honneur du 40ème anniversaire du règne (Jubilæumsvin)'"),
   MOET("Moët et Chandon (Champagne) Cuvée spéciale M&H")])

E("2012-06-14", "cena", "Organizzazioni imprenditoriali europee (BusinessEurope)", "Cena della regina e del principe consorte per le organizzazioni europee di imprese (riunione del Council of Presidents)", CHR,
  ["Bagt laks med rygeost, stenbiderrogn og saltet agurk (salmone al forno, ricotta affumicata, uova di lompo, cetriolo)",
   "Himmerlands okseryg, gratinerede kartofler, gulerødder, portvinssky (manzo, patate gratinate, carote, salsa al porto)",
   "Roquefort tourte (torta al Roquefort)", "Mandelbund med citroncreme, rabarberkompot (base di mandorle, crema al limone, rabarbaro)"],
  [CIG("La Cigaralle du Prince 2007 Cahors", 2007), CAY("Chateau de Cayx 1986 Cahors, magnum", 1986), MERC("Champagne Mercier Cuvée Special M&H")])

E("2012-06-15", "visita_di_stato", "Hu Jintao, presidente della Cina, e la moglie (visita di Stato 14-16 giugno 2012)", "Banchetto di Stato (Gallataffel) per la visita di Stato della Cina", CHR,
  ["Dampet sandartfilet, risret med Rømørejer, sauce pistou (filetto di lucioperca, riso con gamberi, salsa al pesto)",
   "Kyllingfrikassé (fricassea di pollo)", "Langtidsstegt svinekam med ingefær (arrosto di maiale con zenzero)",
   "Ærteparisienne, pommes archiduchesse (piselli, patate)", "Dansk ostetærte (torta di formaggio danese)", "Fragilité med friske danske jordbær (dolce alle fragole danesi)"],
  [CIG("La Cigaralle du Prince 2007 Cahors", 2007), CAY("Chateau de Cayx 2007", 2007, "Accompagnato da 'En L'honneur du 40e Anniversaire du Règne'"),
   MERC("Champagne Mercier Cuvée special M&H")],
  "Il nome del presidente non è scritto sulla pagina ('il presidente della Cina e la moglie').")

E("2012-06-19", "ricevimento", "Volontari ('Det Frivillige Danmark')", "Garden party della coppia reale per i volontari, ore 15.30", FRE,
  ["Sandwich con formaggio fresco e cetriolo", "Blinis con crème fraîche, senape, erba cipollina, crescione e uova di trota",
   "Knækbrød med laks affumicato a freddo, rafano, ravanelli, aneto", "Nøddebund med jordbærmousse (dolce alle nocciole e fragole)", "Browniebund med mousse og sommerbær (brownie e frutti di bosco)"],
  [CIG("La Cigarelle du Prince Cahors 2008", 2008), CAY("Chateau de Cayx Cahors 2008", 2008)])

E("2012-10-23", "visita_di_stato", "Ivan Gašparovič, presidente della Slovacchia (visita di Stato)", "Banchetto di Stato (Gallataffel) per la visita di Stato dalla Slovacchia", FRE,
  ["Farserede artiskokker (carciofi ripieni)", "Fyldt fjerkræ, stegte kartofler, ærteparisienne, sauce bordelaise (pollame ripieno, patate, piselli, salsa bordolese)",
   "Salat mimosa", "Roulade med pomerans (rotolo all'arancia amara)"],
  [CIG("La Cigaralle du Prince 2007 Cahors", 2007), CAY("Chateau de Cayx 1989 Cahors Magnum Cuvee des Noces d'Argent", 1989, "Magnum, 'Cuvée des Noces d'Argent' (nozze d'argento)"),
   MOET("Champagne Moet & Chandon Cuvée special M&H")],
  "Il nome del presidente non è scritto sulla pagina.")

E("2012-11-06", "concerto", "Ospiti del concerto di Fredensborg", "Cena dopo il concerto di Fredensborg (giovani musicisti dell'Accademia Reale di Musica di Aarhus/Aalborg)", FRE,
  ["Fish tureen with mild chilli custard (terrina di pesce)", "Salmon with crispy herbs and rice salad with shrimps (salmone, insalata di riso e gamberi)",
   "Gullasch of fallow deer with potato/scallion purée au gratin (gulasch di daino)", "Quiche Lorraine, flan al crescione e ai funghi, tart al formaggio",
   "Pumpkin pie, apple soufflé, roulade with pomerans (dolci)"],
  [CIG("La Cigaralle Du Prince 2007 Cahors", 2007), CAY("Chateau de Cayx 1989 Cahors Magnum Cuvee des Noces d'Argent", 1989, "Magnum, 'Cuvée des Noces d'Argent'")],
  "Il menu è presente solo nella pagina inglese (quella danese ha solo la musica).")

E("2013-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Fasan consommé (consommé di fagiano)", "Glaseret benskinke, glaserede løg, gulerodsflan, stegte kartofler (prosciutto glassato, cipolle, sformato di carote, patate)",
   "Ost i butterdej (formaggio in pasta sfoglia)", "Risrand (corona di riso)"],
  [ROSEN("Rosenborgvin"), CAY("Chateau de Cayx 1999 Cahors", 1999), MOET("Champagne Moët & Chandon Cuvée special M&H")])

E("2013-04-04", "visita_di_stato", "Sauli Niinistö, presidente della Finlandia, e la moglie (visita di Stato 4-5 aprile 2013)", "Cena di gala (Gallataffel) per la visita di Stato dalla Finlandia", FRE,
  ["Klipfiskmousse med jomfruhummer (mousse di baccalà con scampi)", "Spydstegt muflon, selleripuré, stegte kartofler, sauce bordelaise (muflone allo spiedo, purè di sedano, patate)",
   "Ostetærte (torta al formaggio)", "Æblekage med vaniljecreme (torta di mele con crema alla vaniglia)"],
  [CIG("La Cigaralle du Prince 2009 Cahors", 2009), CAY("Chateau de Cayx 1999 Cahors", 1999), MOET("Champagne Moet & Chandon Cuvee Speciale M&H")],
  "Il nome del presidente non è scritto sulla pagina ('il presidente della Finlandia e la moglie'). La pagina danese ha un refuso: 'den 4. april 2012'.")

E("2013-06-25", "pranzo", "Re Willem-Alexander e regina Máxima dei Paesi Bassi (visita ufficiale, un giorno)", "Pranzo per la visita ufficiale dei Paesi Bassi", FRE,
  ["Indbagt laks med beurre blanc (salmone in crosta, burro bianco)", "Spydstegt dyrekølle, soufflerede kartofler og kålroe (cosciotto di cervo allo spiedo, patate soufflé e rape)",
   "Salade mimosa", "Vandbakkelseskrans med pomerans (corona di pasta choux all'arancia amara)"],
  [CIG("La Cigarelle du Prince 2011 Cahors", 2011), CAY("Chateau de Cayx 1986 Cahors", 1986),
   V("Domaine Chaupe Jurancon 2009", "bianco", "Domaine Chaupe", 2009, "Francia", "Jurançon", "La pagina non dice se secco o dolce")])

E("2013-09-18", "visita_di_stato", "Trương Tấn Sang, presidente del Vietnam, e la moglie Mai Thi Hanh (visita di Stato 18-20 settembre 2013)", "Banchetto di Stato (Gallataffel) per la visita di Stato dal Vietnam", FRE,
  ["Klipfiskemousse med lakserogn (mousse di baccalà con uova di salmone)", "Kylling i citron med carotter og majs (pollo al limone, carote, mais)",
   "Svinenakke med bladbeder, selleri, ærter og ingefærsauce (collo di maiale, bietole, sedano, piselli, salsa di zenzero)",
   "Rissalat med rejer (insalata di riso con gamberi)", "Vandbakkelseskrans med pomerans (corona di pasta choux all'arancia amara)"],
  [CIG("La Cigaralle du Prince 2011 Cahors", 2011), CAY("Chateau de Cayx 1989, MG Cahors", 1989, "MG = magnum"),
   CHA("Champagne Charles Heidsieck Brut", "Charles Heidsieck")],
  "Il nome del presidente non è scritto sulla pagina (solo 'First Lady Mai Thi Hanh').")

E("2014-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Fasan consommé (consommé di fagiano)", "Skaldyr ballotine, hummerbisque, endivie in vinaigrette (ballottina di crostacei, bisque di astice, indivia)",
   "Ovnstegt vildt, haricots verts, pommes Anna (selvaggina al forno, fagiolini, patate Anna)", "Chokoladekage med crème anglaise (torta al cioccolato)"],
  [ROSEN("Rosenborgvin"), CIG("La Cigaralle 2011", 2011), CAY("Chateau de Cayx 1989 Magnum", 1989),
   V("Rogomme de Cayx 2012", "non_noto", None, 2012, None, None, "Rogomme: liquore/vino liquoroso della tenuta; la pagina non lo classifica")])

E("2014-03-12", "serata", "Governo, Folketing e deputati europei danesi", "Aftenselskab (serata con cena) della coppia reale per governo, Folketing e europarlamentari danesi, ore 19.30", CHR,
  ["Grillet tun, fisketerrine, æg mimosa, fennikel (tonno alla griglia, terrina di pesce)", "Oksemørbrad, pommes Anna, græskarpuré, peber sauce (filetto di manzo, patate, purè di zucca, salsa al pepe)",
   "Æblefromage (mousse di mele)"],
  [CIG("La Cigaralle du Prince 2011 Cahors", 2011), CAH("Les Marches de Cayx 1991 Cahors", 1991, None, "Cuvée della tenuta; la pagina non scrive la cantina"),
   V("Caprice 2005 Sauternes", "dolce", None, 2005, "Francia", "Sauternes", "Cantina non indicata")])

E("2014-03-17", "visita_di_stato", "Abdullah Gül, presidente della Turchia, e la moglie (visita di Stato 17-19 marzo 2014)", "Banchetto di Stato (Gallataffel) per la visita di Stato dalla Turchia, ore 20.00", AMA,
  ["Terrine af Vesterhavsfisk med græskar- og fennikelflan (terrina di pesci del Mare del Nord, sformato di zucca e finocchio)",
   "Oksefilet med gulerod- og kartoffelkage, champignons à la crème (filetto di manzo, torta di carote e patate, funghi)",
   "Indbagt Reblochon-ost (Reblochon in crosta)", "Pavlova med pære og granatæble (pavlova con pera e melograno)"],
  [CIG("La Cigaralle du Prince 2011", 2011), CAY("La Royale Cuvee Prestige Chateau de Cayx 1997 Cahors", 1997, "La pagina scrive 'La Royale Cuvée Prestige Château de Cayx 1997'"),
   MOET("Champagne Möet & Chandon Cuvee Speciale M&H")],
  "Il nome del presidente non è scritto sulla pagina ('Repubblica di Turchia').")

E("2015-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Fiskecreme (crema di pesce)", "Indbagt oksemørbrad, glaserede skorzonerrødder, kartoffelkage, sauce bordelaise (filetto di manzo in crosta, scorzonera glassata)",
   "Svampetærte (torta di funghi)", "Paris-Brest med pomerans (Paris-Brest all'arancia amara)"],
  [ROSEN("Rosenborgvin"), CAY("Chateau de Cayx 1998", 1998), CAH("La Royale Prestige, Cahors", None, None, "Senza annata né cantina sulla pagina"),
   MOET("Champagne Moet et Chandon, Cuvee Speciale M/H")])

E("2015-03-17", "visita_di_stato", "Re Willem-Alexander e regina Máxima dei Paesi Bassi (visita di Stato 17-19 marzo 2015)", "Banchetto di Stato (Gallataffel) per la visita di Stato dai Paesi Bassi, ore 20.00", CHR,
  ["Feuilleté med kammusling og jomfruhummer (sfoglia con capesante e scampi)", "Fennikel crudité", "Dyreryg med pommes sautées og vildtsauce (sella di selvaggina, patate, salsa)",
   "Roquefort-tærte, radiser og selleri (torta al Roquefort)", "Stikkelsbærkage med crème anglaise (torta all'uva spina)"],
  [CIG("La Cigaralle du Prince 2012 Cahors", 2012), CAY("Chateau de Cayx 1999 Cahors", 1999), MOET("Champagne Moët & Chandon Cuvee Special M&H")])

E("2015-04-15", "gala", "Famiglia reale e invitati", "Cena di gala (Gallataffel) per i 75 anni della regina Margrethe II, ore 20.00", CHR,
  ["Helleflynder, urtesalat, kammuslinger og stenbiderrogn (halibut, insalata di erbe, capesante, uova di lompo)",
   "Oksemørbrad, pommes rösti, hvide asparges, perleløg, sauce af morkler (filetto di manzo, rösti, asparagi bianchi, spugnole)",
   "Friskost flan, vårsalater, pærer og trøffelvinaigrette (flan di formaggio fresco, pere, tartufo)", "Fødselsdagskage (torta di compleanno)"],
  [CIG("La Cigaralle du Prince 2012", 2012), CAY("Chateau de Cayx Cuvée Majesté 2012 en l'honneur de la Reine", 2012, "Cuvée speciale 'in onore della Regina' (la pagina non scrive 'Cahors' su questa riga)"),
   MOET("Môet et Chandon Cuvée Special M&H")])

E("2015-04-16", "gala", "Famiglia reale e invitati", "Cena a Fredensborg per i 75 anni della regina Margrethe II, ore 20.00", FRE,
  ["Taskekrabbe timbale, krabbe bisque (timballo di granchio, bisque)", "Farseret kalkunbryst, pommes sautées, bagte løg, hvidvinssauce (petto di tacchino ripieno)",
   "Feuilleté au camembert", "Succés kage (torta succès)"],
  [CIG("La Cigaralle du Prince 2012 Cahors", 2012), CAY("Chateau de Cayx Cuvée de Majesté 2012 en l'honneur de la Reine", 2012, "Cuvée speciale 'in onore della Regina'"),
   CHA("Laurent-Perrier Champagne", "Laurent-Perrier")])

E("2015-11-10", "concerto", "Settore del turismo", "Cena a buffet dopo il concerto di Fredensborg per il settore turistico", FRE,
  ["Fisketerrin på helleflynder fra Grønland (terrina di halibut della Groenlandia)", "Rissalat med chorizo og rejer, grønne bønner og kartofler, majssalat, æg mimosa (insalate)",
   "Terrin af indmad, grønkålsflan, græskartærte, udvalg af oste (terrina di frattaglie, flan di cavolo nero, torta di zucca, formaggi)",
   "Vildt ragout med selleripuré (ragù di selvaggina)", "Dadelkage, æblefromage, roulade med pomerans (dolci)"],
  [CIG("La Cigaralle du Prince 2012 Cahors", 2012), CAY("Chateau de Cayx 2000 Cahors", 2000)])

E("2016-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Fisketerrin med gele af grønne tomater, fennikel og selleri (terrina di pesce, gelatina di pomodori verdi)", "Dyreryg med vildtsauce, sauteret majs og pommes Anna (sella di selvaggina, mais, patate Anna)",
   "Grøn salat med rødbede og vinaigrette (insalata verde con barbabietola)", "Roulade med pomerans (rotolo all'arancia amara)"],
  [ROSEN("Rosenborgvin"), CAY("Chateau de Cayx 1999 Cahors", 1999), MOET("Champagne Moet et Chandon, Cuvée speciale M/H")])

E("2016-03-15", "serata", "Mondo dell'arte e della cultura", "Aftenselskab for kunst og kultur (serata della regina per arte e cultura), ore 19.30", CHR,
  ["Brandade af saltet torsk, marinerede rejer, krydderurtesalat (brandade di baccalà, gamberi marinati)", "Oksemørbrad, pommes Macaire, ærter à la parisienne, sauce bordelaise (filetto di manzo, patate, piselli)",
   "Pomeransfromage på biscuitbund (mousse all'arancia amara su base di biscotto)"],
  [CIG("La Cigaralle du Prince 2013 Cahors", 2013), CAY("Chateau de Cayx 2011 Cahors", 2011), MOET("Moët et Chandon Cuvée Special M&H")])

E("2016-04-13", "visita_di_stato", "Enrique Peña Nieto, presidente del Messico, e la moglie (visita di Stato 13-14 aprile 2016)", "Banchetto di Stato (Gallataffel) per la visita di Stato dal Messico, ore 20.00", FRE,
  ["Gedde soufflé, grønne asparges, ramsløg, ørrederogn (soufflé di luccio, asparagi verdi, aglio orsino, uova di trota)",
   "Glaceret frilandsgris, jordskokker, majroe, morkler (maiale glassato, topinambur, rape, spugnole)", "Roquefort-tærte (torta al Roquefort)", "Baba au rhum, syltet kumquat (babà al rum, kumquat sciroppati)"],
  [CIG("La Cigaralle du Prince 2013 Cahors", 2013), CAY("Chateau de Cayx 1989 Cahors - Jeroboam", 1989, "Formato Jéroboam (3 litri)"),
   MOET("Moët et Chandon Cuvée Special M&H")],
  "Il nome del presidente non è scritto sulla pagina ('Stati Uniti Messicani').")

E("2016-10-14", "ricevimento", "Atleti danesi dei Giochi Olimpici e Paralimpici di Rio", "Ricevimento della regina per gli atleti danesi di Rio 2016, ore 12.30 (menu brasiliano)", CHR,
  ["Salgado (stuzzichini brasiliani in pasta), pirogger", "Ristet hvedebrød med brandade (crostino con brandade)", "Ceviche af tun med lime, mynte, chili (ceviche di tonno)",
   "Kyllingespyd med chipotlemayo (spiedino di pollo)", "Wrap med laks, koriander og avocado", "Sliders med pulled beef og mangosalsa", "Hjertesalat med fermenteret hvidløgscreme",
   "Passionsfrugtmousse med chokolade, pærekage med kokos (dolci)"],
  [CIG("LA CIGARELLE DU PRINCE 2013 CAHORS", 2013), CAY("CHÂTEAU DE CAYX 2010 CAHORS", 2010)],
  "Anche succo di frutta fresco di Gråsten Slot (analcolico).")

E("2017-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Fasan consommé, kød- og melboller (consommé di fagiano, polpettine)", "Lammeryg, pommes noisette, spinatflan, rosmarin sky (schiena d'agnello, patate, sformato di spinaci)",
   "Ostetærte (torta al formaggio)", "Kumquatkage med marengs (torta di kumquat con meringa)"],
  [ROSEN("Rosenborgvin"), CAY("Château de Cayx 2010 Cahors", 2010), MOET("Moët et Chandon Cuvée M&H Special")])

E("2017-01-24", "visita_di_stato", "Guðni Th. Jóhannesson, presidente dell'Islanda, e la moglie Eliza Reid (visita di Stato 24-26 gennaio 2017)", "Banchetto di Stato (Gallataffel) per la visita di Stato dall'Islanda, ore 20.00", AMA,
  ["Terrine de turbot et langoustine, crudités de fenouil, raifort à la crème, huile d'aneth (menu in francese: terrina di rombo e scampi, finocchio, rafano, olio d'aneto)",
   "Cuissot et selle de chevreuil, pommes Macaire, chou frisé, jus de venaison (cosciotto e sella di capriolo, patate, cavolo riccio)",
   "Tourte aux champignons (torta di funghi)", "Dur-Mou"],
  [CIG("La Cigaralle du Prince 2012 Cahors", 2012), CAY("Chateau de Cayx 2010 Cahors", 2010), MOET("Champagne Möet et Chandon Cuvée Special M&H")],
  "Il nome del presidente non è scritto sulla pagina del menu (compare solo nel titolo del calendario ufficiale: 'presidente dell'Islanda e Eliza Jean Reid').")

E("2017-03-28", "visita_di_stato", "Re Filippo e regina Mathilde del Belgio (visita di Stato 28-30 marzo 2017)", "Banchetto di Stato (Gallataffel) per la visita di Stato dal Belgio, ore 20.00", CHR,
  ["Rokkevinge roulade med ramsløg (rotolo di razza all'aglio orsino)", "Oksemørbrad en croute, pommes soufflé, saltbagt selleri, sauce bordelaise (filetto di manzo in crosta, sedano al sale)",
   "Svampetærte (torta di funghi)", "Kumquat fromage (mousse di kumquat)"],
  [CIG("La Cigaralle du Prince 2013 Cahors", 2013), CAY("Château de Cayx 1993 Magnum Cahors", 1993, "Magnum"),
   MOET("Champagne Moët & Chandon Cuvée Spéciale des Souverains", "Cuvée dedicata ai sovrani (dicitura della pagina)")])

E("2017-10-24", "concerto", "Settore ambiente e alimentazione", "Cena a buffet dopo il concerto di Fredensborg per il settore ambiente e alimentazione", FRE,
  ["Friteret svampe duxelle med svampemayonnaise (funghi fritti, maionese ai funghi)", "Marselisborg skinke med bagte jordskokker (prosciutto, topinambur al forno)", "Havtaske og syltede grønne tomater (coda di rospo, pomodori verdi)",
   "Farseret gråand, græskar og sauce på sure kirsebær (anatra ripiena, zucca, salsa di amarene)", "Kåldolmer med tunge, ris og tørret frugt (involtini di cavolo)", "Kaninterrin med sort dansk hummer (terrina di coniglio)",
   "Udvalg af danske oste med hyben- og æblekompot (formaggi danesi)", "Blommekage, tærte med kumquats og marengs, æblefromage (dolci)"],
  [CIG("LA CIGARALLE DU PRINCE 2013 CAHORS", 2013), CAY("CHATEAU DE CAYX 2011 CAHORS", 2011)])

E("2018-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Kammuslingterrine, glaserede jordskokker (terrina di capesante)", "Farseret vagtel, bagt selleri, ærter française, trøffelsauce (quaglia ripiena, sedano, piselli, salsa al tartufo)",
   "Reblochon-tærte (torta al Reblochon)", "Rubinsteinkage (torta Rubinstein)"],
  [ROSEN("ROSENBORGVIN"), CAH("CUVEE MAJESTE 2012 CAHORS", 2012, None, "Cantina non indicata sulla pagina"), MOET("MOËT ET CHANDON CUVEE M & H SPECIAL")])

E("2018-05-26", "gala", "Famiglia reale e invitati", "Cena di gala (Gallataffel) per i 50 anni del principe ereditario Frederik", CHR,
  ["Aspargesflan med vild brøndkarse og fjordrejer (flan di asparagi, crescione, gamberetti di fiordo)", "Ryg af dansk sommerbuk, spidskål, nye kartofler, morkelsauce (capriolo, cavolo a punta, patate novelle, spugnole)",
   "Roqueforttærte (torta al Roquefort)", "Rabarber- og citronmousse (mousse di rabarbaro e limone)"],
  [CIG("LA CIGARALLE DU PRINCE 2014 CAHORS", 2014), CAY("CHÂTEAU DE CAYX 2015 CAHORS", 2015, "Con etichetta 'S.A.R. Le Prince Héritier Frederik 50 ans - 26.05.2018'"),
   MOET("MOËT ET CHANDON CUVÉE M&H SPECIAL")])

E("2018-08-28", "visita_di_stato", "Emmanuel Macron, presidente della Francia, e Brigitte Macron (visita di Stato 28-29 agosto 2018)", "Banchetto di Stato (Gallataffel) per la visita di Stato dalla Francia, nella Sala dei Cavalieri", CHR,
  ["Fisketerrine med sort hummer (terrina di pesce con astice nero)", "Krogmodnet kalvekam, skorzonerrødder, græskarpuré, stegt majs, kalvesauce med æble (lombata di vitello frollata, scorzonera, purè di zucca, mais)",
   "Roqueforttærte med crudité (torta al Roquefort)", "Brombærfromage på bisquitbund (mousse di more)"],
  [CIG("LA CIGARALLE DU PRINCE 2014 CAHORS", 2014), CAY("CHÂTEAU DE CAYX 2015 CAHORS", 2015, "Con etichetta 'S.A.R. Le Prince Héritier Frederik 50 ans - 26.05.2018'"),
   MOET("MOËT ET CHANDON CUVÉE M&H SPECIAL")])

E("2018-10-19", "cena", "Partecipanti al vertice P4G (Partnering for Green Growth) di Copenaghen", "Banchetto per il vertice P4G 2018 (taffel)", CHR,
  ["Pestobagt helleflynderfilet (filetto di halibut al pesto)", "Pighvarterrine, salat af Limfjordshummer og rejer (terrina di rombo, insalata di astice e gamberi)",
   "Dansk kalvemørbrad, kartoffelrösti, svampe, kastanjer, sauce Madeira (filetto di vitello, rösti, funghi, castagne)", "Bagt æblekage med vaniljecrème fraîche (torta di mele)"],
  [CIG("La Cigarelle du Prince 2014 Cahors", 2014), CAY("Château de Cayx 2014 Cahors", 2014)],
  "La pagina non indica champagne.")

E("2018-10-24", "serata", "Governo, Folketing e europarlamentari danesi", "Aftenselskab (serata con cena) della regina", CHR,
  ["Klipfisk timbale med jomfruhummer (timballo di baccalà e scampi)", "Farseret gråand, pommes fondant, selleri, sauce bigarade (anatra ripiena, patate, sedano, salsa all'arancia)",
   "Svampetærte (torta di funghi)", "Succeskage (torta succès)"],
  [CIG("La Cigaralle du Prince 2014 Cahors", 2014), CAY("Chateau de Cayx 2015 Cahors", 2015, "Con etichetta 'S.A.R. Le Prince Héritier Frederik 50 ans - 26.05.2018'"),
   MOET("MOËT et CHANDON CUVÉE M&H SPECIALE")])

E("2019-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina, ore 19.30", AMA,
  ["Hummersoufflé (soufflé di astice)", "Savoykål og skorzonerødder (verza e scorzonera)", "Lammekrone, saltbagt selleri og porrer, madeirasauce (corona d'agnello, sedano al sale, porri)",
   "Svampeflan (flan di funghi)", "Dur Mou med syltede kumquats (dolce con kumquat sciroppati)"],
  [ROSEN("ROSENBORGVIN"), CAY("CHATEAU DE CAYX 2015 LES AQUARELLES DE SA MAJESTE LA REINE DE DANEMARK, MAGNUM", 2015, "Magnum con etichetta 'Les aquarelles de Sa Majesté la Reine de Danemark' (acquerelli della regina)"),
   MOET("MOËT ET CHANDON CUVEE M & H SPECIAL")])

E("2019-04-29", "gala", "Famiglia reale e invitati", "Cena della regina per i 75 anni della principessa Benedikte", AMA,
  ["Kongekrabbemosaik, crudité og krabbebisque (mosaico di granchio reale, bisque)", "Hvide danske asparges, ramsløgsmousseline (asparagi bianchi danesi)",
   "Duebrystkrebinet, blomkål vadouvan, sauce mystère (petto di piccione, cavolfiore al vadouvan)", "Gâteau Benedikte (torta Benedikte)"],
  [CIG("La Cigaralle du Prince 2014 Cahors", 2014), CAY("Chateau de Cayx 2016 Cahors Les aquarelles de Sa Majeste la reine de Danemark", 2016, "L'etichetta 'Les aquarelles...' (acquerelli della regina) segue il Cayx: la pagina non chiarisce se riguardi il Cayx o lo champagne"),
   MOET("Moët et Chandon Cuvée M&H Speciale")])

E("2019-06-07", "gala", "Famiglia reale e invitati", "Cena della regina per i 50 anni del principe Joachim", AMA,
  ["Hvide og grønne danske asparges, fjordrejer og sauce mousseline (asparagi, gamberetti di fiordo)", "Ryg af forårsbuk, nye løg, spidskål og morkelsauce (capriolo, cipolline, cavolo a punta, spugnole)",
   "Tærte med Beaufort d'Alpage Réserve, radisecrudité (torta al Beaufort)", "Dur Mou med jordbærkompot og chokoladeglaze (dolce, fragole, cioccolato)"],
  [CIG("La Cigaralle du Prince 2014 Cahors", 2014), CAY("Chateau de Cayx 2014 Cahors Les aquarelles de Sa Majesté la Reine de Danemark", 2014, "L'etichetta 'Les aquarelles...' (acquerelli della regina) segue il Cayx: la pagina non chiarisce se riguardi il Cayx o lo champagne"),
   MOET("Moët et Chandon Cuvée M&H speciale")])

E("2019-10-10", "cena", "Partecipanti al C40 World Mayors Summit", "Cena dei principi ereditari per il C40 World Mayors Summit", CHR,
  ["Saumon gravlax à la betterave, herbes du potager de Fredensborg, sauce raifort (salmone marinato alla barbabietola)", "Lapin farci aux champignons de la forêt de Gribskov, flan à la citrouille, scorsonères (coniglio farcito ai funghi)",
   "Mousse de cerises du château de Gråsten confites au miel, sauce au Cherry Heering (mousse di ciliegie)"],
  [], "La pagina del menu (in francese) non elenca i vini.")

E("2019-10-29", "concerto", "Rappresentanti del Regno (Groenlandia, Isole Fær Øer)", "Cena a buffet dopo il concerto di Fredensborg per i rappresentanti del Rigsfællesskab", FRE,
  ["Selleriflan med jomfruhummer (flan di sedano e scampi)", "Krogmodnet kalvekam, skorzonerødder, græskarpuré, kalvesauce med æble (lombata di vitello, scorzonera, zucca)",
   "Chokoladekage med brombærcrème, citronmousse (dolci)"],
  [CIG("La Cigarelle du Prince Cahors 2015", 2015), CAY("Chateau de Cayx Cahors 2016 Les aquarelles de Sa Majeste la Reine de Danemark", 2016, "Con etichetta 'Les aquarelles de Sa Majesté la Reine de Danemark'")],
  "La pagina non indica champagne.")

E("2020-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina, ore 20.15", AMA,
  ["Fasanterrin, æble og syltede svampe (terrina di fagiano)", "Rådyrfilet 'Crépine', kål, pommes presse, pebersauce (filetto di capriolo in rete)",
   "Indbagt Brillat-Savarin, trøffel og frisée (formaggio in crosta, tartufo)", "Charlotte à la russe med solbær fra Marselisborg (charlotte, ribes nero)"],
  [ROSEN("ROSENBORGVIN"), CAY("CHATEAU DE CAYX 2014 CAHORS", 2014), MOET("MOËT ET CHANDON CUVÉE M & H SPECIAL")])

E("2021-10-26", "concerto", "Settore cinematografico danese", "Cena a buffet dopo il concerto di Fredensborg per il cinema danese", FRE,
  ["Terrin af grønt fra den kgl. køkkenhave, jomfruhummer (terrina di verdure del giardino reale, scampi)", "Dyrefilet grand veneur, Quercy kartoffel (filetto di selvaggina)", "Gâteau succès, mini appelsiner fra Orangeriet (torta succès, mini arance)"],
  [CIG("La Cigaralle du Prince 2017 Cahors", 2017), CAY("Château de Cayx cuvée 80 ans de la reine 2017, Cahors", 2017, "Cuvée per gli 80 anni della regina (dicitura della pagina)"),
   MOET("Moët & Chandon Cuvée m&h special")])

E("2022-05-03", "cena", "Ospiti non indicati", "Cena ufficiale (menu con alternativa vegana e bevande analcoliche), occasione non indicata", AMA,
  ["Hvide danske asparges, morkler i morkelessens, mille-feuille og sauce mousseline (asparagi bianchi, spugnole)", "Letsprængt poussin 'ballotine', peberrod, kompot af nye kartofler, sauce suprême (galletto, rafano, patate novelle)",
   "Rabarber bavarois (bavarese al rabarbaro)", "Alternativa vegana: timbale di cavolo grigliato, sedano, cavolfiore"],
  [CIG("La Cigarelle Du Prince 2019 Cahors", 2019), CAY("Chateau de Cayx 2016 Cahors Malbec", 2016)],
  "Bevande analcoliche: succo d'arancia, tè frizzante ('sparkling tea').")

E("2022-09-10", "ricevimento", "Pubblico della serata di gala al Teatro Reale", "Spuntini durante la 'command performance' al Teatro Reale per i 50 anni di regno", "Det Kongelige Teater (Copenaghen)",
  ["Sandwich canapés: tartare di manzo con funghi sott'aceto; salmone islandese affumicato; torta di cipolle con Lihmskovost; éclairs con gamberetti; formaggio Knøs con cotogne",
   "Dolci per l'intervallo: bignè al moka"],
  [V("Le Rosé Malbec du Prince 2021", "rosato", None, 2021, "Francia", "Cahors", "Regione dedotta: la pagina scrive solo 'Malbec du Prince'"),
   V("Moscato d'Asti 'Sourgal', Elio Perrone", "dolce", "Elio Perrone", None, "Italia", "Piemonte", "Moscato d'Asti 'Sourgal'; la regione non è scritta sulla pagina (è quella della denominazione)")],
  "Unico vino italiano trovato nei menù reali danesi di questa raccolta.")

E("2022-09-11", "gala", "Capi di Stato e famiglie reali nordiche e invitati", "Cena di gala (Gallataffel) per i 50 anni di regno della regina Margrethe II", CHR,
  ["Timbale af færøske kammuslinger, dansk jomfruhummer, græskarsauce med ingefær (timballo di capesante delle Fær Øer, astice danese)", "Moskusokse fra Grønland, tartelet med grøntsager, sauce med kvan og saltede ramsløgsknopper (bue muschiato della Groenlandia)",
   "Regentkage (torta del giubileo)"],
  [CIG("La Cigaralle du Prince 2019 Cahors", 2019), CAY("Chateau de Cayx 2018 Cahors", 2018, "Accompagnato da 'Cuvée spéciale en l'honneur des 50 ans de règne de S.M. la Reine'"),
   MOET("MOËT et CHANDON CUVÉE M&H SPECIALE", "Cuvée speciale per i 50 anni di regno (dicitura della pagina)")])

E("2022-09-23", "serata", "Governo, Folketing e europarlamentari danesi", "Aftenselskab (serata con cena) per i 50 anni di regno della regina", CHR,
  ["Ballotine af rødtunge, courgetter, sauce hollandaise (ballottina di sogliola limanda)", "Hanekylling, stuvede svampe, jordskokker og urtesalat (galletto, funghi, topinambur)",
   "Tarte aux pommes, kanel- og vaniljecreme (torta di mele)"],
  [CIG("La Cigaralle du Prince 2019 Cahors", 2019), CAY("Chateau de Cayx 2018 Cahors", 2018, "Accompagnato da 'Cuvée spéciale en l'honneur des 50 ans de règne de S.M. la Reine'"),
   MOET("Moët et Chandon CuvÉe M&H speciale")])

E("2023-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Nytårstorsk, spinat, rødbeder, ventrèche, dijon blanquette (merluzzo di Capodanno, spinaci, barbabietole)", "Kronhjort kotelet, stegt pære, morkelmousse, pebersauce (costoletta di cervo, pera, spugnole)",
   "Indbagt Brillat-Savarin (formaggio in crosta)", "Citruskage med frugter fra Orangeriet (torta agli agrumi)"],
  [ROSEN("Rosenborgvin"), CAY("Chateau de Cayx 2018", 2018, "Accompagnato da 'Cuvée spéciale en l'honneur des 50 ans de règne de S.M. la Reine'"),
   MOET("Moët et Chandon Cuvee speciale M&H")])

E("2023-06-15", "cena", "Re Harald V e regina Sonja di Norvegia (visita ufficiale)", "Cena di gala (festmiddag) per la visita ufficiale dalla Norvegia", AMA,
  ["Jomfruhummer i vingelé (scampi in gelatina di vino)", "Sommerbuk med friske grøntsager fra Fredensborg (capriolo estivo con verdure del giardino)", "Sommerkage med danske jordbær (torta estiva con fragole danesi)"],
  [CIG("La Cigaralle du Prince, 2019, Cahors", 2019), CAY("Chateau de Cayx, 2018, Cahors", 2018, "Accompagnato da 'Cuvée spéciale en l'honneur des 50 ans de règne de S.M. la Reine'"),
   MOET("Moët et Chandon Cuvee M&H speciale")],
  "La pagina danese ha nell'indirizzo 'norge-2025' ma la data è il 15 giugno 2023.")

E("2023-08-21", "pranzo", "Volodymyr Zelensky, presidente dell'Ucraina, e Olena Zelenska (visita ufficiale)", "Pranzo per la visita ufficiale del presidente ucraino", CHR,
  ["Roasted halibut, lobster, chanterelles, beurre blanc (halibut arrosto, astice, gallinacci)", "Coffee & cream buns, passion fruit - mocca (bignè al caffè, frutto della passione)"],
  [V("Rosé du Prince, Chateau de Cayx - Cahors", "rosato", "Château de Cayx", None, "Francia", "Cahors")])

E("2023-10-15", "gala", "Famiglia reale e invitati", "Cena di gala (Gallataffel) per i 18 anni del principe Christian", CHR,
  ["Pighvar, fennikel, jordskokker og danske trøfler (rombo, finocchio, topinambur, tartufo danese)", "Farseret Gråsten unghane, grøntsager fra Fredensborg, Karl Johan-sauce (galletto ripieno, salsa ai porcini)",
   "Fødselsdagskage 'Prins Christian 18 år', ferskner fra Fredensborg (torta di compleanno, pesche)"],
  [CIG("La Cigaralle du Prince, 2021, Cahors", 2021), CAY("Chateau de Cayx, 2018, Cahors", 2018), MOET("Moët et Chandon Cuvée M&H speciale")])

E("2023-11-06", "visita_di_stato", "Re Felipe VI e regina Letizia di Spagna (visita di Stato 6-8 novembre 2023)", "Banchetto di Stato (Gallataffel) per la visita di Stato dalla Spagna", CHR,
  ["Søtunge soufflé, grøntsager à la barigoule (soufflé di sogliola, carciofi alla barigoule)", "Dådyrkølle fra Trend, kåltimbale, kirsebær fra Gråsten, sauce grand veneur (cosciotto di daino, cavolo, ciliegie)",
   "Svampetærte, brøndkarse fra Esrum Sø (torta di funghi, crescione)", "Concorde-kage (torta Concorde)"],
  [CIG("La Cigaralle du Prince, 2021, Cahors", 2021), CAY("Chateau de Cayx, 2018, Cahors", 2018), MOET("Moët et Chandon Cuvée M&H speciale")])

E("2024-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel della regina", AMA,
  ["Vildt consommé Célestine, trøffelfarseret crêpes (consommé di selvaggina, crêpe al tartufo)", "Dansk kalv, sauce calvados (vitello danese)", "Blåskimmel flan (flan di erborinato)", "Saint-Honoré (torta Saint-Honoré)"],
  [ROSEN("Rosenborgvin"), CAY("Château de Cayx, 2019, Cahors Malbec", 2019), MOET("Moët et Chandon Cuvée M&H speciale")])

E("2024-10-08", "visita_di_stato", "Halla Tómasdóttir, presidente dell'Islanda (visita di Stato 8-9 ottobre 2024)", "Banchetto di Stato (Gallataffel) per la visita di Stato dall'Islanda", CHR,
  ["Vesterhavstorsk med Isefjordtang, syltede beder, kålmayonnaise, rygeost-blanquette (merluzzo del Mare del Nord, alghe, barbabietole sott'aceto)",
   "Ballotine af Gråstenkylling med kantareller, croquettes af selleri og kartoffel, hønsesauce (ballottina di pollo, gallinacci, crocchette)", "Bavarois af yoghurt med frangipane og syltede abrikoser (bavarese di yogurt, albicocche)"],
  [CIG("La Cigarelle 2022 Cahors", 2022), CAY("Château de Cayx 2018 Cahors", 2018), PIPER("Piper-Heidsieck Demi-Sec Champagne")])

E("2024-12-06", "visita_di_stato", "Abdel Fattah al-Sisi, presidente dell'Egitto (visita di Stato)", "Banchetto di Stato (Gallataffel) per la visita di Stato dall'Egitto", CHR,
  ["Porre terrin på bund af sorte trompetsvampe, sennepsemulsion (terrina di porri, trombette nere)", "Stegt marsklam med urter, rødbedeflan, presset kål, lammesky med havtorn (agnello di marea, barbabietola, olivello spinoso)",
   "Kage med kompot af mandarin fra Orangeriet, rugbrødscrumble, kardemommesauce (torta con mandarino, pane di segale, cardamomo)"],
  [CIG("La Cigarelle 2022 Cahors", 2022), CAY("Château de Cayx 2018 Cahors", 2018), PIPER("Piper-Heidsieck Demi-Sec Champagne")],
  "Bevande analcoliche: 'sparkling tea' e tè all'ibisco (paese a maggioranza musulmana).")

E("2025-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel del re", AMA,
  ["Hønseconsommé danoise, friske grøntsager og hønsekødsboller (consommé di pollo)", "Bagt selleri med spinatpuré, citrongelé, jordskokkechips, fumé af Vesterhavsost (sedano al forno, formaggio affumicato)",
   "Kronkalv fra Trend Skov som Wellington med danske trøfler, portvinssauce med svesker (vitello Wellington, tartufo, salsa al porto e prugne)", "Champagnemousse på bund af pistacie, vaniljefromage, syltede bær (mousse allo champagne, pistacchio)"],
  [ROSEN("Rosenborgvin"), CIG("La Cigaralle 2022 Cahors", 2022), CAY("Château de Cayx 2018 Cahors", 2018), PIPER("Piper-Heidsieck Demi-Sec Champagne")])

E("2025-02-28", "serata", "Mondo dell'arte e della cultura", "Aftenselskab for kunst og kultur (serata del re per arte e cultura)", CHR,
  ["Bagt blomkål på bund af vinterkål, kapersemulsion (cavolfiore al forno)", "Timbale af kejserhat, ratatouille og confit af tomat; perlehøne farseret med krydderurter og danske trøfler, svampesky (faraona ripiena, tartufo danese)",
   "Vanilje panna cotta på chokoladebund med karamelmousse og syltede bær (panna cotta alla vaniglia)"],
  [CIG("La Cigaralle 2022 Cahors", 2022), CAY("Château de Cayx 2018 Cahors", 2018), PIPER("Piper-Heidsieck Demi-Sec Champagne")])

E("2025-05-07", "cena", "Partecipanti alla riunione del Chief Executives Board dell'ONU", "Cena al castello di Kronborg per la riunione del Chief Executives Board delle Nazioni Unite", "Kronborg Slot (Helsingør)",
  ["Grønne asparges fra Fredensborg Slotshave med grønlandsk snekrabbe og vagtelæg, urtecreme (asparagi, granchio delle nevi della Groenlandia, uova di quaglia)",
   "Frilandskalv med variation af løg, selleripuré, gulerødder og svampesauce (vitello, cipolle, sedano, carote)", "Minitærte med rabarber, macarons med lakrids, choux au craquelin med syltede kirsebær (dolcetti)"],
  [CIG("La Cigaralle 2022 Cahors", 2022), CAY("Château de Cayx 2018 Cahors", 2018)],
  "La pagina non indica champagne.")

E("2025-10-01", "cena", "Capi di Stato e di governo della Comunità politica europea (vertice EPC di Copenaghen)", "Cena in occasione della riunione della Comunità politica europea (EPC)", AMA,
  ["Mosaik af grønlandsk torsk, tang fra Kattegat, hummeremulsion og kyllingeskind; syltede beder; lime- og kærnemælkssauce (merluzzo della Groenlandia, alghe, astice)",
   "Marsklam fra vestkysten og kantareller, croquette af braiseret lammebov, puré af græskar, selleri og palmekål, urtesky (agnello di marea, gallinacci)",
   "Chokoladenøddebund med yoghurtganache, æble- og havtornkompot, karamel (dolce al cioccolato e nocciole)"],
  [CIG("La Cigaralle 2023 Cahors", 2023), CAY("Chateau de Cayx 2020 Cahors", 2020), PIPER("Piper-Heidsieck Demi-Sec Champagne")])

E("2026-01-01", "capodanno", "Governo, Folketing e rappresentanti del Danimarca ufficiale", "Nytårskur e -taffel del re", AMA,
  ["Cremet blomkålssuppe med parisienne-urter og jyske trøfler (crema di cavolfiore, tartufo dello Jutland)", "Suppli af grønlandsk snekrabbe med tomatchutney på plukket salat, muslingecreme (supplì di granchio della Groenlandia)",
   "Vildandebryst og confiterede lår, rødbede, skorzonerrødder, brændt porre, sennep- og peberrodssauce (anatra selvatica, barbabietola)", "Nøddekage med syltede citroner, skyrfromage og mandarin, Grand Marnier-sauce (torta di noci, limoni, skyr)"],
  [ROSEN("Rosenborgvin"), CIG("La Cigaralle 2023 Cahors", 2023), CAY("Château de Cayx 2020 Cahors", 2020), PIPER("Piper-Heidsieck Demi-Sec Champagne")],
  "Il menu è scritto anche in francese (tradizione della casa reale).")

E("2026-10-19", "visita_di_stato", "Tô Lâm, presidente del Vietnam, e la moglie Ngô Phương Ly (visita di Stato 19-21 ottobre 2026)", "Banchetto di Stato (Gallataffel) per la visita di Stato dal Vietnam", CHR,
  ["Grønlandsk torsk rullet med tang fra Kattegat, rødbedemousse, peberrodscreme, vagtelæg og friterede kapers (merluzzo della Groenlandia, alghe, barbabietola)",
   "Braiseret og stegt frilandskalv med artiskokker, puré af hokkaido og svampe fra Gribskov, pebersauce (vitello brasato e arrosto, carciofi, zucca)",
   "Makronkage med æble, kvæder og ribs fra Fredensborg Slotshave, portvinssauce (torta di macaron, mela, cotogna, ribes)"],
  [CIG("La Cigaralle 2023 Cahors", 2023), CAY("Château de Cayx 2020 Cahors", 2020), PIPER("Piper-Heidsieck Demi-Sec Champagne")],
  "Il nome del presidente viene dalla stampa (la pagina del menu dice solo 'statsbesøg fra Vietnam'). Il menu è scritto anche in francese.")

E("2011-05-11", "visita_di_stato", "Lee Myung-bak, presidente della Corea del Sud, e la moglie Kim Yoon-ok (visita di Stato, maggio 2011)", "Banchetto di Stato (Gallataffel) per la visita di Stato dalla Corea del Sud", FRE,
  ["Fisketerrine med dampede muslinger, peberfrugtmousse (terrina di pesce con cozze al vapore, mousse di peperoni)",
   "Farseret andebryst, ærter og stegte kartofler, sauce Rouennaise (petto d'anatra ripieno, piselli, patate, salsa alla rouennaise)",
   "Ostetærte (torta al formaggio)", "Vandbakkelseskrans med rabarber (corona di pasta choux al rabarbaro)"],
  [CIG("La Cigaralle du Prince 2008", 2008, "La pagina non scrive 'Cahors' su questa riga"),
   CAY("Chateau de Cayx 1999, Cahors", 1999), MOET("Champagne Moët & Chandon M&H Cuvée Speciale")],
  "Il menu è dentro la pagina della visita di Stato (pubblicata il 4 maggio 2011); la data della cena (11 maggio) è scritta nel testo. I nomi del presidente e della moglie non sono sulla pagina.",
  pagine=["indgaende-statsbesog-fra-sydkorea-maj-2011", "state-visit-from-the-republic-of-korea-may-2011"])


# ----------------------------------------------------------------- analisi finale
def norm(t):
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def pagine_con_menu():
    """Per ogni pagina scaricata: (url, file, data_meta, testo_riche)."""
    ind = carica_indice()
    out = []
    for url, info in sorted(ind.items()):
        if info.get("stato") != 200:
            continue
        b = open(os.path.join(DIR_GREZZI, info["file"]), encoding="utf-8").read()
        titolo, meta, intro, righe = estrai_pagina(b)
        testo = " ".join(righe)
        out.append({"url": url, "file": info["file"], "data": data_da_testo(meta) or data_da_testo(titolo + " " + intro),
                    "testo": testo, "titolo": titolo})
    return out


def comando_analizza():
    pag = pagine_con_menu()
    eventi = []
    usate = set()
    for data, c in sorted(CURATO.items()):
        cand = []
        for p in pag:
            if c["pagine"]:
                ok = any(s in p["file"] for s in c["pagine"])
            else:
                ok = p["data"] == data
            if ok and re.search(r"menu", p["testo"] + " " + p["titolo"], re.I) and len(p["testo"]) > 100:
                if "Menu/" in p["url"] and any(q["url"] == p["url"].replace("Menu/", "menu/") for q in pag):
                    continue  # doppione con M maiuscola
                cand.append(p)
        if not cand:
            print("ATTENZIONE: nessuna pagina per", data)
        if c["vini"]:
            chiavi = [norm(v["vino"]) for v in c["vini"]]
            cand = [p for p in cand if any(k in norm(p["testo"]) for k in chiavi)]
        # stesso indirizzo scritto con e senza codifica (apostrofo tipografico): tieni quello codificato
        cand = [p for p in cand if p["url"].isascii() or
                not any(q["url"] == urllib.parse.quote(p["url"], safe=":/%?&=#+~@!$'()*,;[]") for q in cand)]
        testo_tot = norm(" ".join(p["testo"] for p in cand))
        for v in c["vini"]:
            chiave = norm(v["vino"])
            if chiave not in testo_tot:
                print("ATTENZIONE: vino non trovato nella pagina:", data, "|", v["vino"])
        for p in cand:
            usate.add(p["url"])
        fonti = []
        for p in sorted(cand, key=lambda q: (q["url"].startswith(BASE + "/en/"), q["url"])):
            u = p["url"]
            if u not in fonti:
                fonti.append(u)
        eventi.append({
            "paese": "Danimarca",
            "data": data,
            "ospite": c["ospite"],
            "occasione": c["occasione"],
            "luogo": c["luogo"],
            "categoria": c["categoria"],
            "piatti": c["piatti"],
            "vini": c["vini"],
            "fonti": fonti,
            "tipo_fonte": "ufficiale",
            "affidabilita": "alta",
            "note": c["note"],
        })
    # pagine con vini che non sono finite in nessun evento
    for p in pag:
        if p["url"] not in usate and re.search(r"cigaral|cigarel|cayx|ca[iï]x", p["testo"], re.I) \
                and re.search(r"menu", p["testo"], re.I) and len(p["testo"]) > 250:
            f = p["file"]
            if "Menu__" in f:
                continue
            print("PAGINA NON USATA (da controllare):", p["url"], p["data"])
    # fonti stampa aggiunte a mano (vedi FILE_STAMPA), se presenti
    if os.path.exists(FILE_STAMPA):
        for x in json.load(open(FILE_STAMPA, encoding="utf-8")):
            eventi.append(x)
    eventi.sort(key=lambda e: e["data"])
    os.makedirs(os.path.dirname(FILE_USCITA), exist_ok=True)
    with open(FILE_USCITA, "w", encoding="utf-8") as f:
        json.dump(eventi, f, ensure_ascii=False, indent=1)
    n_vini = sum(1 for e in eventi if e["vini"])
    n_ann = sum(1 for e in eventi if any(v["annata"] for v in e["vini"]))
    print("eventi:", len(eventi), "| con vini:", n_vini, "| con annate:", n_ann, "->", FILE_USCITA)



if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "scarica"
    if cmd == "scarica":
        comando_scarica()
    elif cmd == "analizza":
        comando_analizza()
    else:
        print(__doc__)
