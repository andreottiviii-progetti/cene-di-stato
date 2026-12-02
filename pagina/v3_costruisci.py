"""Costruisce le bozze del terzo giro (bozze/v3/): I "televideo", J "rulli", K "schedario", L "filo",
più K2 "schedario mondo" (lo Schedario con i menù degli altri paesi, vedi in fondo).

Fonte dei dati: dati/menu_tutti.json (50 menù) e dati/vini_classificazione.json (tipo, regione, certezza
di ogni coppia esatta vino + cantina). Metodo: i dati vengono arricchiti qui una volta sola e incollati
dentro ogni modello pagina/v3_<lettera>_<nome>.html al posto di /*DATI*/; il codice comune (date, fonti,
piede) va al posto di /*COMUNE*/. Ogni bozza è un file HTML che sta in piedi da solo.

Cosa aggiunge ai dati:
- ai vini: tipo, regione, certezza; "cb" = nome della cantina senza le parentesi, per raggruppare
  ("Livio Felluga (dedotta)" e "Livio Felluga" sono la stessa cantina); "Colterenzo" diventa "Colterenzio";
- "breve": etichetta corta dell'ospite o dell'occasione, scritta a mano qui sotto (BREVI), da far approvare;
  se manca si usa l'occasione intera;
- "seg": ogni piatto spezzato in pezzi, con la parola-chiave quando la parola torna in almeno 2 menù
  (serve alla bozza L per saltare da un menù all'altro).
Se un vino non trova la sua voce nella classificazione il programma si ferma e lo nomina.
Uso: python pagina/v3_costruisci.py   (si può rilanciare quante volte si vuole).
"""
import json, os, re, sys, collections

QUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(QUI)
OUT = os.path.join(BASE, 'bozze', 'v3')
os.makedirs(OUT, exist_ok=True)
sys.stdout.reconfigure(encoding='utf-8')

BOZZE = ['i_televideo', 'j_rulli', 'k_schedario', 'l_filo']

# etichette corte scritte a mano (chiave = data del menù): DA FAR APPROVARE prima di andare online
BREVI = {
 '2026-02-05': 'Milano-Cortina 2026', '2025-04-09': 'Re Carlo III e Camilla', '2024-06-13': 'I leader del G7',
 '2021-10-30': 'I leader del G20', '2019-03-22': 'Xi Jinping', '2017-11-30': 'Michel Aoun',
 '2014-12-29': 'Fine anno 2014', '2014-12-17': 'Governo Renzi', '2014-11-19': 'Felipe VI e Letizia',
 '2014-11-05': 'Sauli Niinistö', '2014-10-22': 'Governo Renzi', '2014-10-15': 'Vertice ASEM',
 '2014-09-10': 'Moncef Marzouki', '2014-07-14': 'Ilham Aliyev', '2014-07-06': 'Redipuglia e Slovenia',
 '2014-06-17': 'Governo Renzi', '2014-04-28': 'Bronisław Komorowski', '2014-04-03': 'Elisabetta II',
 '2014-03-27': 'Barack Obama', '2014-03-18': 'I nuovi cardinali', '2014-03-15': 'Cassino',
 '2014-03-14': 'Governo Renzi', '2014-02-25': 'Catania', '2014-02-19': 'I Reali del Belgio',
 '2013-12-28': 'Fine anno 2013', '2013-12-12': 'Governo Letta', '2013-10-22': 'Governo Letta',
 '2013-07-07': 'Verso Expo 2015', '2013-06-26': 'Governo Letta', '2013-06-09': 'Concerto per Abbado',
 '2013-03-24': "Sant'Anna di Stazzema", '2013-03-06': 'Thein Sein', '2013-02-06': 'San Vittore e ISPI',
 '2012-12-28': 'Fine anno 2012', '2012-11-19': 'Komorowski e Gauck', '2012-09-21': 'Convegno di Pontignano',
 '2012-06-07': 'Marina a Venezia', '2012-04-25': 'Liberazione a Pesaro', '2011-12-09': 'Accademie Nazionali',
 '2011-10-06': 'Aosta', '2011-06-10': 'Festa della Marina', '2011-05-11': 'Firenze',
 '2011-03-18': "150° dell'Unità d'Italia", '2011-01-31': 'Milano e Bergamo', '2011-01-26': 'Fondazione Italia-Cina',
 '2008-11-04': 'Unità nazionale a Padova', '2008-04-28': 'Galleria del Brennero', '2008-03-31': 'Aeronautica Militare',
 '2008-03-26': 'Cantiere di Monfalcone', '2008-03-02': 'Visita alle Marche',
}

# parole dei piatti che non fanno da filo (troppo generiche o solo di contorno)
STOP = set("""alla alle allo all'aneto vapore crema salsa forno arrosto erbe secchi fresca dolci dolce frutti fiori
aromatiche farciti pietro canditi mezze maniche bosco profumo sale crosta julienne cuori natalizi mezzi bianco
tagliata grano fondenti mare stagione novelle fours petits pasta polvere ripieni giudia brodo gragnano saraceno
mazzetti kamut marsala reggiano gialla guancia verde naturale vino senese composta croccante vaniglia riso rapa
sfoglia cinta filetti filetto verdure pesce con""".split())
# singolari, plurali e diminutivi da contare insieme
UNISCI = {'pomodorini': 'pomodori', 'pomodoro': 'pomodori', 'carciofo': 'carciofi', 'sformati': 'sformatini',
          'cialda': 'cialde', 'fragoline': 'fragole', 'tortino': 'torta'}
PAROLA = re.compile(r"[A-Za-zÀ-ÿ']+")


def chiave(w):
    w = w.lower()
    return UNISCI.get(w, w)


def carica():
    d = json.load(open(os.path.join(BASE, 'dati', 'menu_tutti.json'), encoding='utf-8'))
    classi = {}
    for x in json.load(open(os.path.join(BASE, 'dati', 'vini_classificazione.json'), encoding='utf-8'))['vini']:
        classi[(x['vino'], x.get('cantina') or '')] = x
    mancano = []
    for m in d:
        for v in m.get('vini') or []:
            x = classi.get((v['vino'], v.get('cantina') or ''))
            if x is None:
                mancano.append('%s | %s (menù del %s)' % (v['vino'], v.get('cantina') or 'senza cantina', m['data']))
                continue
            v['tipo'], v['regione'], v['certezza'] = x['tipo'], x['regione'], x['certezza']
            c = v.get('cantina') or None
            if c:
                c = c.replace('Colterenzo', 'Colterenzio')
            v['cantina'] = c
            v['cb'] = re.sub(r'\s*\(.*?\)\s*', '', c).strip() if c else None
    if mancano:
        sys.exit('ERRORE: vini senza voce in vini_classificazione.json:\n  ' + '\n  '.join(mancano))
    d.sort(key=lambda m: m['data'], reverse=True)
    # parole dei piatti che tornano in almeno 2 menù
    conta = collections.Counter()
    for m in d:
        viste = set()
        for p in m['piatti']:
            for w in PAROLA.findall(p):
                if len(w) >= 4 and w.lower() not in STOP:
                    viste.add(chiave(w))
        conta.update(viste)
    buone = {w for w, n in conta.items() if n >= 2}
    for m in d:
        m['breve'] = BREVI.get(m['data']) or m['occasione']
        seg = []
        for p in m['piatti']:
            pezzi, pos = [], 0
            for t in PAROLA.finditer(p):
                k = chiave(t.group())
                if len(t.group()) >= 4 and t.group().lower() not in STOP and k in buone:
                    if t.start() > pos:
                        pezzi.append([p[pos:t.start()], None])
                    pezzi.append([t.group(), k])
                    pos = t.end()
            if pos < len(p):
                pezzi.append([p[pos:], None])
            seg.append(pezzi)
        m['seg'] = seg
    senza = [m['data'] for m in d if m['data'] not in BREVI]
    if senza:
        print('Attenzione: menù senza etichetta corta (si usa l\'occasione):', senza)
    return d


COMUNE = r'''
const MESI=["gennaio","febbraio","marzo","aprile","maggio","giugno","luglio","agosto","settembre","ottobre","novembre","dicembre"];
const GIORNI=["domenica","lunedì","martedì","mercoledì","giovedì","venerdì","sabato"];
const TIPO_VINO={bollicine:"bollicine",bianco:"bianco",rosato:"rosato",rosso:"rosso",dolce:"dolce",marsala:"Marsala",non_noto:""};
const TIPO_EV={quirinale:"Al Quirinale",viaggio:"In viaggio",altri:"Offerto da altri"};
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function gg(m){return +m.data.slice(8,10)} function mm(m){return +m.data.slice(5,7)} function aa(m){return +m.data.slice(0,4)}
function dataLunga(m){return gg(m)+" "+MESI[mm(m)-1]+" "+aa(m)}
function dataCorta(m){return m.data.slice(8,10)+"."+m.data.slice(5,7)+"."+m.data.slice(2,4)}
function giorno(m){return GIORNI[new Date(m.data+"T12:00:00").getDay()]}
function dominio(u){try{return new URL(u).hostname.replace(/^www\./,"")}catch(e){return "fonte"}}
function fonti(m){return (m.fonti||[]).map(function(u){return {url:u,testo:m.origine==="diario"?"Diario storico del Quirinale":dominio(u)}})}
function fontiHtml(m){var f=fonti(m).map(function(x){return '<a href="'+esc(x.url)+'" target="_blank" rel="noopener">'+esc(x.testo)+' ↗</a>'}).join(", ");
  return (m.origine==="diario"?"Fonte: ":"Ricostruito dalla stampa: ")+f+(m.affidabilita?" · affidabilità "+m.affidabilita:"")}
function tipoVino(v){if(!v.tipo||v.tipo==="non_noto")return "";return (v.certezza==="bassa"?"forse ":"")+TIPO_VINO[v.tipo]}
function regioneVino(v){if(!v.regione)return "";return v.regione+(v.certezza==="bassa"?" (?)":"")}
function stato(){var o={};decodeURIComponent(location.hash.slice(1)).split("&").forEach(function(p){var i=p.indexOf("=");if(i>0)o[p.slice(0,i)]=p.slice(i+1)});return o}
function aCaso(n){return Math.floor(Math.random()*n)}
function senzaAccenti(s){return String(s||"").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"")}
function testoMenu(m){return senzaAccenti([m.breve,m.occasione,m.luogo,m.presidente,m.data.slice(0,4),m.piatti.join(" "),m.vini.map(function(v){return [v.vino,v.cantina,v.annata,v.regione,TIPO_VINO[v.tipo]].join(" ")}).join(" ")].join(" "))}
const PIEDE='Menù di Napolitano: <a href="https://archivio.quirinale.it/aspr/" target="_blank" rel="noopener">Archivio storico della Presidenza della Repubblica, Portale storico</a> — licenza <a href="https://creativecommons.org/licenses/by-nc/2.5/it/" target="_blank" rel="noopener">CC BY-NC 2.5 IT</a>. Menù di Mattarella: ricostruiti dalla stampa. Tipo e regione dei vini sono dedotti dal nome: dove c’è «forse» o «(?)» non sono certi. Questo sito non è collegato alla Presidenza della Repubblica.';
'''


# ---------------------------------------------------------------------------------------------
# K2 "schedario mondo": lo Schedario con i menù degli altri paesi (dati/esteri_tutti.json,
# fatto da strumenti/unisci_esteri.py). Italia e estero vengono portati allo stesso schema.
# Tre letture dei piatti sono fatte qui dal programma, con elenchi di parole scritti a mano
# (sono stime dal nome del piatto, non classificazioni verificate):
#  - "ing": ingredienti riconosciuti (INGREDIENTI: parola italiana -> come è scritta nelle varie lingue);
#  - "fr": quanti piatti hanno nel nome una parola di cucina francese (FRANCESE), contata solo
#    fuori dalle parentesi, perché tra parentesi c'è la traduzione italiana di chi ha raccolto i dati;
#  - "pit": piatti di un menù estero che nominano una specialità italiana (ITALIANI).

INGREDIENTI = [
 ('manzo', r"manzo|\bbeef|b[œo]e?uf|\brind|okse|filet mignon|tenderloin|sirloin|chianina|tournedos|chateaubriand|wagyu|entrec[oô]te|\bbue\b"),
 ('vitello', r"vitell|\bveal|\bkalv|\bkalb|\bveau"),
 ('agnello', r"agnell|\blamb|\blamme|\blamm|agneau|cordero|abbacchio"),
 ('maiale', r"maial|\bpork|svine|schwein|\bporc\b|cinta senese|suíno|\bham\b"),
 ('pollo e pollame', r"\bpoll[oi]\b|chicken|poulet|poularde|kylling|\bhuhn|faraona|guinea (fowl|hen)|cappone|capon\b|poussin|tacchin|turkey"),
 ('anatra', r"anatra|\bduck|canard|\bente\b|ducking|duckling"),
 ('selvaggina', r"selvaggina|\bcerv[oi]\b|capriol|cinghial|fagian|venison|pheasant|\bvildt|råbuk|krondyr|dyrer|\bfasan|\breh|hirsch|chevreuil|quail|quagli|pernice|partridge|patrijs|\belg\b|\balce\b|renna|reindeer"),
 ('salmone', r"salmon|\blaks|lachs|saumon"),
 ('spigola', r"spigol|branzin|sea bass|\bbass\b|bar de ligne|havbars"),
 ('rombo', r"\bromb[oi]\b|turbot|pighvar|steinbutt"),
 ('sogliola', r"sogliol|\bsole\b|søtunge|seezunge"),
 ('merluzzo e simili', r"merluzz|baccal|\bcod\b|torsk|kabeljau|cabillaud|halibut|helleflynder|nasello|\bhake\b"),
 ('astice e aragosta', r"astic|aragost|lobster|hummer|homard|langouste"),
 ('gamberi e scampi', r"gamber|scamp[io]|shrimp|prawn|\brejer?\b|crevette|langoustine|jomfruhummer"),
 ('granchio', r"granchi|\bcrab|krabbe|tourteau"),
 ('capesante', r"cape?sant|scallop|kammusling|saint[- ]jacques|jakobsmuschel|coquilles"),
 ('caviale', r"cavial|caviar|kaviar"),
 ('foie gras', r"foie gras|fegato grasso"),
 ('tartufo', r"tartuf|truffle|trøffel|truffe|trüffel"),
 ('funghi', r"fungh|porcin|mushroom|svampe?\b|champignon|\bpilz|morel|spugnol|finferl|kantarel|chanterelle|girolle|shiitake|paddenstoel"),
 ('asparagi', r"asparag|asperge|asparges|spargel"),
 ('carciofi', r"carciof|artichoke|artichaut|artiskok"),
 ('patate', r"patat|potato|kartof|pommes|kartoffel|\bpotet"),
 ('pomodori', r"pomodor|tomat"),
 ('spinaci', r"spinac|spinach|spinat|épinard"),
 ('zucca', r"\bzucc[ah]e?\b|pumpkin|squash|græskar|gresskar|kürbis|potiron"),
 ('barbabietola', r"barbabietol|beetroot|\bbeets?\b|rødbede|rote bete|gelbe bete|betterave"),
 ('riso', r"\bris[oi]\b|risott|\brice\b|\briz\b|\breis\b"),
 ('pasta', r"raviol|tortell|agnolott|gnocchi|lasagn|cannellon|spaghett|fettuccin|linguin|paccheri|pappardelle|fusilli|tonnarelli|cavatelli|maltagliati|cappelletti|mezze maniche|bottoncini|crespell"),
 ('formaggi', r"formagg|cheese|fromage|\boste?\b|käse|\bbrie\b|parmigian|parmesan|pecorino|ricotta|mozzarella|burrata|stilton|cheddar|gorgonzola|chèvre|caprino|port salut"),
 ('cioccolato', r"cioccolat|chocolat|chokolade|schokolade"),
 ('gelati e sorbetti', r"gelat[oi]\b|ice cream|\bglace\b|\beis\b|sorbet|parfait|\bbombe\b|semifredd"),
 ('fragole', r"fragol|strawberr|jordbær|fraise|erdbeer"),
 ('lamponi', r"lampon|raspberr|hindbær|framboise|himbeer"),
 ('mele', r"\bmel[ae]\b|\bapple|æble|\bapfel"),
 ('agrumi', r"limon|lemon|citron|aranc|\borange|mandarin|kumquat|yuzu|\bcedro|agrum|grapefruit|pompelm|\blime\b|bergamot"),
 ('frutta secca', r"mandorl|almond|\bnoc[ie]\b|walnut|nocciol|hazelnut|pecan|pistacch|pistachio|pinoli|macadamia|amandine"),
 ('zuppe e brodi', r"zupp[ae]|brodo|\bsoup|consomm|suppe|vellutata|velouté|bisque|bouillon|minestr|potage|vichyssoise|kraftbrühe"),
 ('insalata', r"insalat|\bsalad|\bsalat"),
 ('ostriche', r"ostric|oyster|østers|huître"),
]
INGREDIENTI = [(k, re.compile(r, re.I)) for k, r in INGREDIENTI]
FRANCESE = re.compile(r"cr[èe]me\b|\bsauce|\bà la\b|\bau\b|\baux\b|en cro[uû]te|mousse|souffl[ée]|consomm[ée]|velout[ée]|parfait|terrine|\bpommes\b|gratin|fromage|\bbombe\b|glac[ée]e?\b|b[ée]arnaise|bordelaise|hollandaise|julienne|pur[ée]e|roulade|quenelle|timbale|vol-au-vent|petits? fours?|florentine|amandine|meuni[èe]re|duchesse|saut[ée]e?s?\b|flamb[ée]|chantilly|bisque|mignon|m[ée]daillon|noisette|galantine|ballotine|confit|coulis|\bjus\b|beurre|bouqueti[èe]re|jardini[èe]re|croustade|feuillet[ée]|mille-?feuille|bavarois|charlotte|\btuile|sabayon|br[ûu]l[ée]e|\btarte\b|tartelette|vichyssoise|supr[êe]me|gel[ée]e|mac[ée]doine|printani[èe]re|parisienne|lyonnaise|ni[çc]oise|proven[çc]ale|financi[èe]re|royale|aspic|canap[ée]|p[âa]t[ée]\b|profiterole|[ée]clair|cr[êe]pe|pralin[ée]|ganache|dauphin|p[ée]rigueux|v[ée]ronique|bouillon|tournedos|chateaubriand|carr[ée] d|[ée]minc[ée]|fricass[ée]e|rago[ûu]t|blanquette|entrec[ôo]te|archiduchesse|\bflan\b|entremets|fine champagne|en gel|bavaresi", re.I)
ITALIANI = re.compile(r"risott|raviol|tortell|gnocchi|lasagn|agnolott|cannellon|spaghett|fettuccin|linguin|tiramis|panna ?cotta|parmigian|parmesan|mozzarella|burrata|prosciutto|carpaccio|polenta|\bpesto|mascarpone|ricotta|semifredd|zabaione|zabaglione|minestrone|osso ?buco|saltimbocca|bruschett|focaccia|cannol[oi]|amarett|balsamic|pecorino|gorgonzola|cassata|piccata|bresaola|mortadella|arancin|caponata|panettone|vitello tonnato|bolognese|milanese|\bpizza|limoncello|crostata|carnaroli|reggiano", re.I)
TRA_PARENTESI = re.compile(r"\([^)]*\)")
# paesi dove i piatti sono trascritti nella lingua del menù (non tradotti in italiano da chi ha raccolto i dati):
# solo per questi ha senso contare le parole di cucina francese
LINGUA_ORIGINALE = ['Italia', 'Stati Uniti', 'Danimarca', 'Regno Unito', 'Irlanda', 'Germania', 'Paesi Bassi', 'Finlandia']
BREVI_ESTERI = [  # (come comincia l'ospite, etichetta corta): casi che la regola non accorcia bene. DA FAR APPROVARE
 ('Carlo, Principe di Galles', 'Carlo e Camilla'), ('Governo, Folketing', 'Governo e Folketing'),
]


BREVI_PER_ID = {  # etichette corte scritte a mano per le schede in evidenza. DA FAR APPROVARE
    'iran-1971-10-14': 'Persepoli: i 2500 anni della monarchia',
}


def breve_estero(m):
    if m.get('id') in BREVI_PER_ID:
        return BREVI_PER_ID[m['id']]
    o = m.get('ospite')
    if speciale(m) == 'noospite':
        return breve_senza_ospite(m)
    if not o:
        n = re.search(r"esempio n\. (\d+)", m.get('occasione') or '')
        if (m.get('occasione') or '').startswith('Menù-tipo'):
            return 'Menù-tipo n. ' + (n.group(1) if n else '1')
        return re.split(r"[(,]", m.get('occasione') or 'Senza titolo')[0].strip()
    for inizio, corta in BREVI_ESTERI:
        if o.startswith(inizio):
            return corta
    s = TRA_PARENTESI.sub('', o)
    s = ' '.join(re.split(r"[,:;]| - ", s)[0].split())
    s = re.sub(r'^Presidente (?=[A-Z])', '', s)
    # ospiti scritti in francese come "Nome Cognome Président de ...": resta il nome
    x = re.match(r"^((?:M\.? |Mme |S\.E\. )?[A-ZÉ][\w'’.-]+(?: (?:[A-ZÉ][\w'’.-]+|de|van|von|bin|ben|al|el|da|di|du))+?) "
                 r"(?:Président|Présidente|Premier [Mm]inistre|Chancelier|Chancelière|chancelier|Ministre|Secrétaire|Vice-Président|Chef|Prince héritier)\b", s)
    if x:
        s = re.sub(r"^(M\.? |Mme |S\.E\. )", '', x.group(1))
    if len(s) > 64:      # etichette troppo lunghe: si tagliano all'ultima parola intera
        s = s[:62].rsplit(' ', 1)[0] + '…'
    return s


SEGNI_PER_ID = {   # segni decisi dal committente per singole voci (3/12/2026)
    'bangladesh-2024-01-11': 'nocena',    # ricevimento a buffet dopo il giuramento del governo
    'slovacchia-2026-01-13': 'nocena',    # pranzo di Capodanno con gli ex presidenti
}
OSPITI_ROTTI = ('Très',)          # ospiti letti male dal programma di raccolta: valgono come "non indicato"
OCCASIONI_NUDE = ('Pranzo ufficiale', 'Cena ufficiale', 'Pranzo', 'Cena')   # senza ospite e senza altro: non si sa se era un pasto di Stato
MESI_CORTI = ['gen', 'feb', 'mar', 'apr', 'mag', 'giu', 'lug', 'ago', 'set', 'ott', 'nov', 'dic']


def fuori_dai_conti(m, sp):
    """Le schede segnate non entrano nei conti dei riassunti; quelle senza ospite sì, ma solo se l'occasione
    dice che era un pasto ufficiale preciso (un vertice, una visita, un anniversario)."""
    if sp == 'noospite':
        return (m.get('occasione') or '').strip() in OCCASIONI_NUDE
    if sp == 'terr':
        return False      # banchetti ufficiali: contano, sotto il paese del luogo
    return bool(sp)


def breve_senza_ospite(m):
    """Etichetta per le schede senza ospite: luogo e data, per esempio 'Eliseo, 26 ott 1963'."""
    l = re.split(r"[(,]", m.get('luogo') or m['paese'])[0].strip()
    l = re.sub(r"^(Palazzo dell'|Palazzo di |Palazzo del |Castello di |Hôtel de )", '', l)
    d = (m.get('data') or '').split('-')
    quando = ('%d %s %s' % (int(d[2]), MESI_CORTI[int(d[1]) - 1], d[0])) if len(d) == 3 else ('%s %s' % (MESI_CORTI[int(d[1]) - 1], d[0]) if len(d) == 2 else (d[0] or 'senza data'))
    return '%s, %s' % (l[0].upper() + l[1:], quando)


def speciale(m):
    """Voci che restano nello schedario ma non sono cene di Stato del paese: vanno segnate sulla scheda
    e non entrano nei confronti tra paesi (decisione del committente, 2/12/2026).
    'tipo' = menù-tipo senza data né ospite; 'nocena' = non è una cena di Stato; 'fuori' = cena offerta all'estero;
    'terr' = banchetto in Algeria o Tunisia quando erano territori francesi (resta nei conti);
    'noospite' = la fonte non dice chi era l'ospite (quarto giro: 75 menù dell'archivio dell'Eliseo; vale anche
    per gli ospiti letti male, come 'Très')."""
    occ = m.get('occasione') or ''
    anno = int(m['data'][:4]) if m.get('data') else None
    if m.get('id') in SEGNI_PER_ID:
        return SEGNI_PER_ID[m['id']]
    # banchetti dell'Ottocento presi dalla raccolta di menù della New York Public Library: civici o privati
    if m.get('file') == 'giro5_americhe.json' and anno and anno < 1900:
        return 'nocena'
    # viaggi del presidente francese in Algeria e Tunisia quando erano territori francesi
    if anno and ((m['paese'] == 'Algeria' and anno < 1962) or (m['paese'] == 'Tunisia' and anno < 1956)):
        return 'terr'
    if occ.startswith('Menù-tipo'):
        return 'tipo'
    if m.get('ospite_non_indicato') or (m.get('ospite') or '').strip() in OSPITI_ROTTI:
        return 'noospite'
    if 'non è una cena di Stato' in occ:
        return 'nocena'
    if m['paese'] == 'Canada' and 'visita di Stato in Svezia' in occ:
        return 'fuori'
    return None


def paese_ospite(m):
    """Per le voci scritte 'Nome (carica, Paese)' restituisce il Paese."""
    x = re.search(r"\(([^()]*),\s*([A-Z][^(),]{2,30})\)\s*$", m.get('ospite') or '')
    return x.group(2) if x else None


def leggi_piatti(m):
    testo = ' | '.join(m['piatti'])
    m['ing'] = [k for k, rx in INGREDIENTI if rx.search(testo)]
    m['fr'] = sum(1 for p in m['piatti'] if FRANCESE.search(TRA_PARENTESI.sub('', p)))
    if m['paese'] != 'Italia':
        pit = []
        for i, p in enumerate(m['piatti']):
            fuori = TRA_PARENTESI.sub('', p)
            # se il piatto è scritto in un alfabeto non latino conta solo l'originale, non la traduzione
            if ITALIANI.search(fuori if re.search(r"\(", p) else p):
                pit.append(i)
        m['pit'] = pit


def snellisci(x):
    """Toglie le chiavi vuote per alleggerire i dati dentro la pagina."""
    if isinstance(x, dict):
        return {k: snellisci(v) for k, v in x.items() if v not in (None, '', [], False)}
    if isinstance(x, list):
        return [snellisci(v) for v in x]
    return x


# --- testi pubblici: sul sito non devono comparire appunti di lavoro ---
# Le note dei dati sono appunti di chi ha fatto la ricerca (fonti aperte o no, pagine bloccate, deduzioni).
# nota_pubblica() tiene solo le frasi che parlano della cena (chef, ospiti, bevande, musica...) e butta tutte
# quelle che parlano di fonti, ricerca o dubbi; se non resta niente la scheda non ha nota (resta, quando serve,
# il segno "da confermare"). campo_pubblico() toglie gli stessi appunti dagli altri testi (ospite, piatti, vini).
# controlla_testi() conta le parole vietate in tutto ciò che la pagina mostra: deve dare zero.
PROCESSO = re.compile(
    r"\b(ho|abbiamo|\w+iamo|metto|segnalo|includo|tengo|ritengo)\b|font[ei]\b|articol|pagin|\bsit[oi]\b|testat|giornal|quotidian|\bstampa|riassunt|"
    r"motor[ei]|ricerc|trovat|\blett[oaie]\b|verific|conferm|smentit|dedott|dedurr|deduz|trascri|\bocr\b|\blink\b|\burl\b|archivi|estratt|citat|"
    r"\bcita\b|citano|riport|\bsecondo\b|comunicat|cartoncin|\bpdf\b|document|wikipedia|menustory|\bvoce\b|\bvoci\b|\bnota\b|\bfile\b|agenz|"
    r"\bdat[oi]\b|ipotes|probabil|\bforse\b|potrebbe|non chiar|incert|da aprire|bloccat|\b40\d\b|\b429\b|scheda|catalog|collezion|\basta\b|\bfoto|"
    r"immagin|\bweb\b|online|\bblog|\bpost\b|social|video|youtube|twitter|facebook|instagram|\.com\b|\.it\b|\.org\b|\.uk\b|\.de\b|\.fr\b|\.nl\b|"
    r"\.dk\b|non indicat|non specificat|non nominat|non scritt|non dice|non d[aà]\b|manca|mancano|da confermare|attendibil|affidabil|ufficial|"
    r"\bcopia\b|illeggibil|grafia|refuso|tradott|traduzion|dicitura|elenc|\bidem\b|\bvedi\b|\bcfr\b|\bn\.\s?\d|\bp\.\s?\d|aperta|aperto|sintesi|"
    r"agente|\bgiro\b|record|dataset|\bfoi\b|stesso limite|stessi limiti|come sopra|inclus|utile|interessa|da cercare|da escludere|"
    r"lacuna|campione|titolo|\btesto\b|coerent|concord|coincid|contrast|compaiono|pertinent|esempio|\bcaso\b|da trovare|restano da|resi noti|"
    r"non not[oi]|sconosciut|non risulta|non precisat|cronista|pool report|pubblic|riprodott|scriv|\bdice\b|\bdicono\b|parla|nomina|ricorda|ricevut|"
    r"\d{1,2}/\d{1,2}/\d{2,4}|\+|=|&|\bvs\b|→|['\"«»]|^\d|viene da|dei piatti dal|herald|allegat|data il men|tenuto per|tenuta per", re.I)
EVENTO = re.compile(r"chef|cuoc|cucin|invitat|ospit|brindisi|musica|concert|orchestra|cantant|cantarono|intratteniment|a tema|servit|portat|tavol|"
                    r"vin[oi]\b|piatt|dolce|dessert|cena|pranzo|banchetto|ricevimento|bicchier|bottigli|analcolic|succ[oh]|\bt[eè]\b|birra|"
                    r"sak[eé]|ingredient|vegetarian|maiale|alcol|ballo|violin|fiori|tulipan", re.I)
PREFISSI_BUONI = re.compile(r"^(Intrattenimento|Chef|Bevande|Altre bevande|Dopo la cena|Musica)\b", re.I)
ENFASI = re.compile(r"\b(NON|SOLO|UNICA|UNICO|TUTTI|TUTTE|MAI|SENZA|ANCHE|MOLTO)\b")
VIETATE = re.compile(r"\bho\b|\b40[34]\b|\b429\b|\bpagin[ae]\b|riassunt|\bmotor[ei]\b|\bagent[ei]\b|\bfile\b|\bsintesi\b|\bapert[ae]\b|\briapert|\[(?:aperta|sintesi)\]")


def nota_pubblica(nota):
    """Dalla nota di lavoro tiene al massimo due frasi che parlano della cena, in forma neutra; altrimenti None."""
    if not nota:
        return None
    t = re.sub(r"\[(aperta|sintesi)\]\s*", '', nota)
    t = re.sub(r"^(CENA PER OSPITI ITALIANI|CASO [A-Z ]+)[.:]?\s*", '', t)
    t = ENFASI.sub(lambda x: x.group(0).lower(), t)
    buone = []
    for f in re.split(r"(?<=[.!?])\s+|;\s+", t):
        f = f.strip()
        if len(f) < 25 or len(f) > 200 or PROCESSO.search(f) or VIETATE.search(f) or not EVENTO.search(f) or re.search(r"[A-Z]{4,}", f):
            continue
        if ':' in f and not PREFISSI_BUONI.search(f):
            continue
        if f.count('(') != f.count(')'):
            continue
        f = f[0].upper() + f[1:]
        buone.append(f if f[-1] in '.!?' else f + '.')
        if len(buone) == 2:
            break
    return ' '.join(buone) or None


SOSTITUZIONI = [(r"\bsulla pagina\b", 'sul menù'), (r"\bdella pagina\b", 'del menù'), (r"\bdalla pagina\b", 'dal menù'), (r"\bnella pagina\b", 'nel menù'),
                (r"\bLa pagina\b", 'Il menù'), (r"\bla pagina\b", 'il menù')]


def campo_pubblico(t, vuoto_se_resta=False):
    """Ripulisce un testo breve (ospite, piatto, vino, nota del vino): 'la pagina' diventa 'il menù', le parentesi
    con appunti di lavoro spariscono. Se resta una parola vietata: None (vuoto_se_resta) oppure il testo senza quella frase."""
    if not t:
        return t
    for a, b in SOSTITUZIONI:
        t = re.sub(a, b, t)
    t = re.sub(r"\s*\(([^()]*)\)", lambda x: '' if (VIETATE.search(x.group(1)) or re.search(r"non lett|non letto|troncat|riassunt|ricerca|dalla fonte|dedott", x.group(1))) else x.group(0), t)
    if VIETATE.search(t):
        if vuoto_se_resta:
            return None
        t = '; '.join(f for f in re.split(r";\s+", t) if not VIETATE.search(f))
    return t.strip() or None


def testi_visibili(m):
    """Tutti i testi di una scheda che la pagina mostra."""
    for k in ('breve', 'ospite', 'ospitante', 'occasione', 'luogo', 'note', 'cat', 'op'):
        if m.get(k):
            yield k, m[k]
    for x in m['piatti']:
        yield 'piatto', x
    for v in m['vini']:
        for k in ('vino', 'cantina', 'regione_vino', 'nota'):
            if v.get(k):
                yield 'vino.' + k, v[k]


def controlla_testi(tutte, altri_testi=()):
    trovate = collections.Counter()
    for m in tutte:
        for campo, t in testi_visibili(m):
            for x in VIETATE.finditer(t):
                trovate[x.group(0).lower()] += 1
                print('  PAROLA VIETATA in %s (%s): %s' % (m['id'], campo, t[:120]))
    for t in altri_testi:
        for x in VIETATE.finditer(t):
            trovate[x.group(0).lower()] += 1
            print('  PAROLA VIETATA nei riassunti: %s' % t[:120])
    print('controllo dei testi pubblici: %d parole vietate in %d schede%s' % (sum(trovate.values()), len(tutte), (' ' + str(dict(trovate))) if trovate else ''))
    return sum(trovate.values())


def carica_mondo():
    tutte = []
    for m in carica():   # Italia, dal Diario storico e dalla stampa
        tutte.append({
            'id': 'italia-' + m['data'], 'paese': 'Italia', 'data': m['data'], 'breve': m['breve'],
            'ospitante': 'Presidente ' + m['presidente'], 'pres': m['presidente'], 'ev': m['tipo'],
            'occasione': m['occasione'], 'luogo': m['luogo'], 'piatti': m['piatti'],
            'vini': [{'vino': v['vino'], 'cantina': v['cantina'], 'cb': v['cb'], 'annata': v['annata'], 'tipo': v['tipo'],
                      'paese_vino': 'Italia' if v['regione'] else None, 'regione_vino': v['regione'],
                      'incerto': v['certezza'] == 'bassa'} for v in m['vini']],
            'fonti': m['fonti'], 'tipo_fonte': 'diario' if m['origine'] == 'diario' else 'stampa',
            'affidabilita': m.get('affidabilita'), 'note': nota_pubblica(m.get('note')),
            'da_confermare': m.get('affidabilita') == 'bassa',
        })
    esteri = json.load(open(os.path.join(BASE, 'dati', 'esteri_tutti.json'), encoding='utf-8'))
    scartate = doppie = 0
    italia_estere = []
    for m in esteri:
        if m.get('doppia'):
            doppie += 1        # stessa cena di un'altra voce: resta in esteri_tutti.json, non entra nella pagina
            continue
        if m['vuota'] and not m['ospite_italiano']:
            scartate += 1      # né piatti né vini: restano in esteri_tutti.json, non entrano nella pagina
            continue
        note = nota_pubblica(m.get('note'))
        sp = speciale(m)
        breve = breve_estero(m)
        if sp == 'noospite':
            m['ospite'] = None
        for k in ('ospite', 'ospitante', 'occasione', 'luogo'):
            m[k] = campo_pubblico(m.get(k))
        m['piatti'] = [x for x in (campo_pubblico(x) for x in m['piatti']) if x]
        for v in m['vini']:
            v['vino'] = campo_pubblico(v['vino']) or 'Vino non indicato'
            v['cantina'] = campo_pubblico(v.get('cantina'), True)
            if v['cantina'] and v['cantina'].lower().startswith('non indicat'):
                v['cantina'] = None
            v['regione_vino'] = campo_pubblico(v.get('regione_vino'), True)
            v['nota'] = campo_pubblico(v.get('nota'), True)
            v['cb'] = TRA_PARENTESI.sub('', v['cantina']).strip() if v.get('cantina') else None
        x = {
            'id': m['id'], 'paese': m['paese'], 'data': m['data'], 'breve': campo_pubblico(breve) or breve_senza_ospite(m),
            'ospitante': m['ospitante'], 'ospite': m['ospite'], 'op': paese_ospite(m),
            'cat': (m.get('categoria') or '').replace('_', ' ').replace('stato', 'Stato'),
            'occasione': m['occasione'], 'luogo': m['luogo'], 'piatti': m['piatti'], 'vini': m['vini'],
            'fonti': m['fonti'], 'tipo_fonte': m['tipo_fonte'], 'affidabilita': m['affidabilita'], 'note': note,
            'da_confermare': m['da_confermare'], 'sintesi': 'sintesi' in m['sigle'] and m['da_confermare'],
            'oi': m['ospite_italiano'], 'vi': m['vino_italiano'], 'vuota': m['vuota'], 'sp': sp, 'fc': fuori_dai_conti(m, sp), 'org': m.get('organismo'),
            'ver': m.get('verifica'),
        }
        if m['paese'] == 'Italia':   # menù del Quirinale trovato nelle fonti estere (es. Saragat per Nixon, 1969)
            del_presidente = 'presidente della Repubblica' in (m['ospitante'] or '')
            x.update({'pres': re.sub(r"\s*\(.*", '', m['ospitante'] or '').split()[-1] if del_presidente else None,
                      'ev': 'quirinale' if del_presidente else 'altri', 'op': None, 'oi': False, 'vi': False})
            italia_estere.append(x)
        else:
            tutte.append(x)
    # i menù italiani stanno tutti insieme, dal più recente, prima degli altri paesi
    n_it = sum(1 for m in tutte if m['paese'] == 'Italia')
    italiane = sorted(tutte[:n_it] + italia_estere, key=lambda m: m['data'], reverse=True)
    tutte = italiane + tutte[n_it:]
    for m in tutte:
        leggi_piatti(m)
    segni = collections.Counter(m['sp'] for m in tutte if m.get('sp'))
    print('schede segnate:', dict(segni), '- fuori dai conti dei riassunti:', sum(1 for m in tutte if m.get('fc')))
    print('schedario mondo: %d schede (%d Italia, %d estero); lasciate fuori %d voci estere vuote e %d doppie' % (
        len(tutte), len(italiane), len(tutte) - len(italiane), scartate, doppie))
    return tutte


# --- i riassunti della home: tutto calcolato dai dati, niente scritto a mano tranne le frasi-modello ---
NON_VINO = ('altro', 'liquore', 'distillato', 'analcolico')      # bevande che non contano come vino nei conti
VITIGNI_ITALIANI = re.compile(r"arneis|nebbiolo|moscato|vermentino|sangiovese|barbera|dolcetto|pinot grigio|fiano|primitivo|trebbiano", re.I)
MESI_IT = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto', 'settembre', 'ottobre', 'novembre', 'dicembre']


def anno_di(m):
    return int(m['data'][:4]) if m.get('data') else None


def data_lunga(m):
    p = m['data'].split('-')
    return ('%d %s %s' % (int(p[2]), MESI_IT[int(p[1]) - 1], p[0])) if len(p) == 3 else (MESI_IT[int(p[1]) - 1] + ' ' + p[0] if len(p) == 2 else p[0])


def vini_veri(m):
    return [v for v in m['vini'] if v.get('tipo') not in NON_VINO]


def zona(v):
    r = TRA_PARENTESI.sub('', v.get('regione_vino') or '').strip()
    return r or None


def per_tavole(lista, chiavi):
    """Conta in quante tavole compare ogni chiave (una volta per tavola)."""
    c = collections.Counter()
    for m in lista:
        c.update(set(k for k in chiavi(m) if k))
    return c


def primi(c, n):
    return [[k, v] for k, v in sorted(c.items(), key=lambda x: (-x[1], x[0]))[:n]]


def senza_accenti(t):
    import unicodedata
    return ''.join(ch for ch in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(ch) != 'Mn')


def cantine_per_tavole(lista):
    """Come per_tavole, ma 'Moët & Chandon' e 'Moet & Chandon' contano insieme (vale la grafia più usata)."""
    grafie = collections.Counter(v['cb'] for m in lista for v in vini_veri(m) if v.get('cb') and not v['cb'].lower().startswith('non indicat'))
    migliore = {}
    for g, n in grafie.most_common():
        migliore.setdefault(senza_accenti(g), g)
    c = collections.Counter()
    for m in lista:
        c.update(set(migliore[senza_accenti(v['cb'])] for v in vini_veri(m) if v.get('cb') and senza_accenti(v['cb']) in migliore))
    return c


def marsala(italiane):
    """Il Marsala De Bartoli del 1987 al Quirinale: quante volte e in quanto tempo."""
    l = sorted([m for m in italiane if any((v.get('cb') or '').startswith('De Bartoli') and v.get('annata') == 1987 for v in m['vini'])], key=lambda m: m['data'])
    if len(l) < 2:
        return None
    import datetime
    g = (datetime.date.fromisoformat(l[-1]['data']) - datetime.date.fromisoformat(l[0]['data'])).days
    return {'n': len(l), 'mesi': max(1, round(g / 30.44)), 'prima': l[0], 'ultima': l[-1], 'lista': l}


def curiosita(p, lista, conta, r):
    """Una riga per paese, scelta tra fatti calcolati: il primo che vale."""
    if p == 'Italia':
        x = marsala(lista)
        if x:
            return 'Lo stesso Marsala De Bartoli 1987 torna %d volte in %d mesi.' % (x['n'], x['mesi'])
    for m in conta:
        if m.get('vi'):
            v = next(v for v in m['vini'] if v.get('paese_vino') == 'Italia')
            return 'Un vino italiano in tavola: %s%s (%s).' % (v['vino'], (', ' + v['cantina']) if v.get('cantina') and v['cantina'] not in v['vino'] else '', anno_di(m) or 's.d.')
    oi = [m for m in lista if m.get('oi')]
    if len(oi) >= 2:
        anni = sorted(anno_di(m) for m in oi if anno_di(m))
        return '%d cene per ospiti italiani, dal %d al %d.' % (len(oi), anni[0], anni[-1])
    if len(oi) == 1:
        return 'Una cena per un ospite italiano: %s (%s).' % (oi[0]['breve'], anno_di(oi[0]) or 's.d.')
    vecchi = sorted([(anno_di(m) - v['annata'], v, m) for m in conta if anno_di(m) for v in vini_veri(m) if v.get('annata')], key=lambda x: -x[0])
    if vecchi and vecchi[0][0] >= 40:
        g, v, m = vecchi[0]
        return 'Il vino più vecchio in tavola: %s %d, servito nel %d.' % (v['vino'], v['annata'], anno_di(m))
    if not r['org'] and r['noti'] >= 5 and r['casa'] == 0:
        fuori = collections.Counter(v['paese_vino'] for m in conta for v in vini_veri(m) if v.get('paese_vino'))
        q, k = fuori.most_common(1)[0]
        return 'Nessun vino di casa. Il primo paese d’origine è: %s (%d vini su %d).' % (q, k, r['noti'])
    if not r['org'] and r['noti'] >= 4 and r['casa'] == r['noti']:
        return 'Solo vini di casa: %d su %d.' % (r['casa'], r['noti'])
    for m in ([] if r['org'] else conta):
        if m.get('pit'):
            piatto = TRA_PARENTESI.sub('', m['piatti'][m['pit'][0]]).strip()
            return 'Un sapore italiano: «%s» (%s).' % (piatto if len(piatto) <= 60 else piatto[:57] + '…', anno_di(m) or 's.d.')
    if len(conta) >= 2 and not any(vini_veri(m) for m in conta):
        return 'Nei %d menù trovati non c’è vino in tavola.' % len(conta)
    if r['bere'] and r['bere'][0][1] >= 3:
        return 'La cantina più servita: %s (%d tavole).' % (r['bere'][0][0], r['bere'][0][1])
    if vecchi and vecchi[0][0] >= 15:
        g, v, m = vecchi[0]
        return 'Il vino più vecchio in tavola: %s %d, servito nel %d.' % (v['vino'], v['annata'], anno_di(m))
    datate = sorted([m for m in lista if anno_di(m) and not m['breve'].startswith('Non indicat')], key=lambda m: m['data'])
    if datate and len(lista) == 1:
        return 'L’unico menù trovato: %s (%d).' % (datate[0]['breve'], anno_di(datate[0]))
    if datate:
        return 'Il più vecchio: %s (%d).' % (datate[0]['breve'], anno_di(datate[0]))
    return ''


def riassunto_paese(p, lista):
    conta = [m for m in lista if not m.get('fc')]
    anni = sorted(anno_di(m) for m in lista if anno_di(m))
    noti = [v for m in conta for v in vini_veri(m) if v.get('paese_vino')]
    r = {'p': p, 'n': len(lista), 'anni': ('%d' % anni[0] if anni and anni[0] == anni[-1] else '%d–%d' % (anni[0], anni[-1])) if anni else '',
         'org': bool(lista[0].get('org')), 'noti': len(noti), 'casa': sum(1 for v in noti if v['paese_vino'] == p),
         'ing': primi(per_tavole(conta, lambda m: m['ing']), 3),
         'bere': primi(cantine_per_tavole(conta), 3)}
    if not r['bere']:
        r['bere'] = primi(per_tavole(conta, lambda m: [zona(v) for v in vini_veri(m)]), 3)
    r['cur'] = curiosita(p, lista, conta, r)
    return r


def scoperte(tutte):
    """Le storie in evidenza: ognuna esce solo se i dati la confermano, con i numeri contati qui."""
    out = []
    per = collections.defaultdict(list)
    for m in tutte:
        per[m['paese']].append(m)
    cautela = lambda m: '' if m.get('affidabilita') in ('alta', None) else ' Fonte di affidabilità %s.' % m['affidabilita']
    # 1. il Marsala del 1987
    x = marsala(per['Italia'])
    if x:
        apri = next((m for m in x['lista'] if 'Obama' in m['breve']), x['ultima'])
        out.append({'t': 'Lo stesso Marsala, %d volte' % x['n'], 'id': apri['id'],
                    'x': 'Tra %s e %s il Quirinale serve %d volte lo stesso vino da dessert: il Marsala Superiore Riserva 1987 di De Bartoli.%s' % (
                        data_lunga(x['prima'])[data_lunga(x['prima']).index(' ') + 1:], data_lunga(x['ultima'])[data_lunga(x['ultima']).index(' ') + 1:], x['n'],
                        ' Anche a %s.' % apri['breve'] if 'Obama' in apri['breve'] else '')})
    # 2. Persepoli 1971
    m = next((m for m in per.get('Iran', []) if any('Lafite' in v['vino'] and v.get('annata') == 1945 for v in m['vini'])), None)
    if m:
        con = sorted([v for v in vini_veri(m) if v.get('annata')], key=lambda v: v['annata'])[:4]
        out.append({'t': 'Persepoli %d: Lafite 1945' % anno_di(m), 'id': m['id'],
                    'x': '%s, %s. In tavola: %s.%s' % (data_lunga(m).capitalize(), (m['occasione'] or '').rstrip('.'), ', '.join('%s %d' % (TRA_PARENTESI.sub('', v['vino']).strip().split(',')[0], v['annata']) for v in con), cautela(m))})
    # numeri sui vini italiani fuori dall'Italia (paesi veri, non vertici)
    estere = [m for m in tutte if m['paese'] != 'Italia' and not m.get('org') and not m.get('fc')]
    con_vi = [m for m in estere if m.get('vi')]
    # 3. La Poja a Londra
    m = next((m for m in con_vi if m['paese'] == 'Regno Unito'), None)
    if m:
        v = next(v for v in m['vini'] if v.get('paese_vino') == 'Italia')
        out.append({'t': '%s per %s a Londra' % (v['vino'], m['breve'].split()[-1]), 'id': m['id'],
                    'x': '%s, %s: %s riceve %s e tra i %d vini c’è %s %s di %s. In %d menù di altri paesi i vini italiani sono %d.%s' % (
                        m['luogo'], data_lunga(m), m['ospitante'], m['breve'], len(m['vini']), v['vino'], v.get('annata') or '', v['cantina'], len(estere),
                        sum(1 for x in con_vi for w in x['vini'] if w.get('paese_vino') == 'Italia'), cautela(m))})
    # 4. il Moscato d'Asti in Danimarca
    m = next((m for m in con_vi if m['paese'] == 'Danimarca'), None)
    if m:
        v = next(v for v in m['vini'] if v.get('paese_vino') == 'Italia')
        out.append({'t': 'Moscato d’Asti a Copenaghen' if 'Moscato' in v['vino'] else 'Un vino italiano in Danimarca', 'id': m['id'],
                    'x': 'In %d menù della casa reale danese c’è un solo vino italiano: %s, servito il %s.' % (len(per['Danimarca']), v['vino'], data_lunga(m))})
    # 5. la Casa Bianca
    usa = [m for m in per.get('Stati Uniti', []) if not m.get('fc')]
    v_usa = [v for m in usa for v in vini_veri(m) if v.get('paese_vino')]
    if usa and not any(v['paese_vino'] == 'Italia' for v in v_usa):
        oi = [m for m in usa if m.get('oi')]
        vit = sorted([(m, [w for w in dict.fromkeys(x.group(0).capitalize() for v in m['vini'] for x in [VITIGNI_ITALIANI.search(v['vino'])] if x)]) for m in oi], key=lambda t: t[0]['data'])
        vit = [(m, g) for m, g in vit if g]
        if vit:
            out.append({'t': 'Casa Bianca: mai un vino italiano', 'id': vit[-1][0]['id'],
                        'x': 'Su %d vini serviti in %d cene americane nessuno è italiano, nemmeno nelle %d per ospiti italiani. Ma per %s i vini erano americani da vitigni italiani: %s.' % (
                            len(v_usa), len(usa), len(oi), ' e '.join('%s (%d)' % (m['breve'].split(',')[0].split()[-1], anno_di(m)) for m, g in vit),
                            '; '.join(', '.join(g) for m, g in vit))})
    # 6. la Danimarca e il Cahors
    dk = [m for m in per.get('Danimarca', []) if not m.get('fc')]
    cahors = [m for m in dk if any('Cahors' in (v.get('regione_vino') or '') + v['vino'] for v in m['vini'])]
    if dk and len(cahors) > len(dk) / 2:
        cayx = sum(1 for m in dk for v in m['vini'] if 'Cayx' in (v.get('cantina') or ''))
        danesi = sum(1 for m in dk for v in m['vini'] if v.get('paese_vino') == 'Danimarca')
        out.append({'t': 'Danimarca: sempre Cahors', 'id': max(cahors, key=lambda m: m['data'])['id'],
                    'x': 'In %d menù su %d della casa reale danese c’è un rosso di Cahors; %d volte è lo Château de Cayx. Vini danesi: %s.' % (
                        len(cahors), len(dk), cayx, danesi or 'nessuno')})
    return out


def riassunti(tutte):
    per = collections.OrderedDict()
    for m in tutte:
        per.setdefault(m['paese'], []).append(m)
    paesi = [riassunto_paese(p, l) for p, l in per.items()]
    paesi.sort(key=lambda r: (r['p'] != 'Italia', r['org'], -r['n'], r['p']))
    conta = [m for m in tutte if not m.get('fc')]
    it = [m for m in conta if m['paese'] == 'Italia']
    es = [m for m in conta if m['paese'] != 'Italia']
    cl = {}
    for nome, f in (('ing', lambda m: m['ing']), ('zone', lambda m: [zona(v) for v in vini_veri(m)])):
        cl[nome] = {'it': primi(per_tavole(it, f), 5), 'es': primi(per_tavole(es, f), 5)}
    cl['cant'] = {'it': primi(cantine_per_tavole(it), 5), 'es': primi(cantine_per_tavole(es), 5)}
    return {'paesi': paesi, 'scoperte': scoperte(tutte), 'cl': cl, 'nit': len(it), 'nes': len(es)}


def costruisci_mondo():
    modello = os.path.join(QUI, 'v3_k2_schedario_mondo.html')
    if not os.path.exists(modello):
        print('manca il modello', modello, '- bozza saltata')
        return
    tutte = carica_mondo()
    ria = riassunti(tutte)
    vietate = controlla_testi(tutte, [x['x'] + ' ' + x['t'] for x in ria['scoperte']] + [x['cur'] for x in ria['paesi']])
    assert vietate == 0, 'restano appunti di lavoro nei testi pubblici'
    print('note pubbliche: %d schede su %d hanno una nota' % (sum(1 for m in tutte if m.get('note')), len(tutte)))
    for sc in ria['scoperte']:
        print('scoperta:', sc['t'], '|', sc['x'], '->', sc['id'])
    for r in ria['paesi'][:12]:
        print('paese:', r['p'], r['n'], r['anni'], 'casa %d/%d' % (r['casa'], r['noti']), r['ing'], r['bere'], '|', r['cur'])
    print('classifiche:', ria['cl'])
    d = [snellisci(m) for m in tutte]
    js = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<' + chr(92) + '/')
    rj = json.dumps(ria, ensure_ascii=False, separators=(',', ':')).replace('</', '<' + chr(92) + '/')
    html = open(modello, encoding='utf-8').read()
    assert '/*DATI*/' in html and '/*COMUNE*/' in html and '/*RIASSUNTI*/' in html
    html = html.replace('/*COMUNE*/', COMUNE).replace('/*RIASSUNTI*/', rj).replace('/*DATI*/', js)
    open(os.path.join(OUT, 'k2_schedario_mondo.html'), 'w', encoding='utf-8', newline='\n').write(html)
    kb = len(html.encode('utf-8')) / 1024
    assert kb < 2000, 'file sopra 2 MB: k2_schedario_mondo'
    print('k2_schedario_mondo.html  %.0f KB' % kb)


def main():
    d = carica()
    js = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<' + chr(92) + '/')
    for nome in BOZZE:
        modello = os.path.join(QUI, 'v3_%s.html' % nome)
        if not os.path.exists(modello):
            print('manca il modello', modello, '- bozza saltata')
            continue
        mod = open(modello, encoding='utf-8').read()
        assert '/*DATI*/' in mod and '/*COMUNE*/' in mod, nome
        html = mod.replace('/*COMUNE*/', COMUNE).replace('/*DATI*/', js)
        dest = os.path.join(OUT, nome + '.html')
        open(dest, 'w', encoding='utf-8', newline='\n').write(html)
        kb = len(html.encode('utf-8')) / 1024
        assert kb < 2000, 'file sopra 2 MB: ' + nome
        print('%s.html  %.0f KB' % (nome, kb))
    costruisci_mondo()


if __name__ == '__main__':
    main()
