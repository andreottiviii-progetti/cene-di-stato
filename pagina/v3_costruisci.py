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
ITALIANI = re.compile(r"risott|raviol|tortell|gnocchi|lasagn|agnolott|cannellon|spaghett|fettuccin|linguin|tiramis|panna ?cotta|parmigian|parmesan|mozzarella|burrata|prosciutto|carpaccio|polenta|\bpesto|mascarpone|ricotta|semifredd|zabaione|zabaglione|minestrone|osso ?buco|saltimbocca|bruschett|focaccia|cannol[oi]|amarett|balsamic|pecorino|gorgonzola|cassata|piccata|pancetta|bresaola|mortadella|arancin|caponata|panettone|vitello tonnato|bolognese|milanese|\bpizza|crostini|biscotti\b|limoncello|crostata|carnaroli|reggiano", re.I)
TRA_PARENTESI = re.compile(r"\([^)]*\)")
# paesi dove i piatti sono trascritti nella lingua del menù (non tradotti in italiano da chi ha raccolto i dati):
# solo per questi ha senso contare le parole di cucina francese
LINGUA_ORIGINALE = ['Italia', 'Stati Uniti', 'Danimarca', 'Regno Unito', 'Irlanda', 'Germania', 'Paesi Bassi', 'Finlandia']
BREVI_ESTERI = [  # (come comincia l'ospite, etichetta corta): casi che la regola non accorcia bene. DA FAR APPROVARE
 ('Carlo, Principe di Galles', 'Carlo e Camilla'), ('Governo, Folketing', 'Governo e Folketing'),
]


def breve_estero(m):
    o = m.get('ospite')
    if not o:
        n = re.search(r"esempio n\. (\d+)", m.get('occasione') or '')
        if (m.get('occasione') or '').startswith('Menù-tipo'):
            return 'Menù-tipo n. ' + (n.group(1) if n else '1')
        return re.split(r"[(,]", m.get('occasione') or 'Senza titolo')[0].strip()
    for inizio, corta in BREVI_ESTERI:
        if o.startswith(inizio):
            return corta
    s = TRA_PARENTESI.sub('', o)
    s = ' '.join(re.split(r"[,:]", s)[0].split())
    return re.sub(r'^Presidente (?=[A-Z])', '', s)


def speciale(m):
    """Voci che restano nello schedario ma non sono cene di Stato del paese: vanno segnate sulla scheda
    e non entrano nei confronti tra paesi (decisione del committente, 2/12/2026).
    'tipo' = menù-tipo senza data né ospite; 'nocena' = non è una cena di Stato; 'fuori' = cena offerta all'estero."""
    occ = m.get('occasione') or ''
    if occ.startswith('Menù-tipo'):
        return 'tipo'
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


def carica_mondo():
    tutte = []
    for m in carica():   # Italia
        tutte.append({
            'id': 'italia-' + m['data'], 'paese': 'Italia', 'data': m['data'], 'breve': m['breve'],
            'ospitante': 'Presidente ' + m['presidente'], 'pres': m['presidente'], 'ev': m['tipo'],
            'occasione': m['occasione'], 'luogo': m['luogo'], 'piatti': m['piatti'],
            'vini': [{'vino': v['vino'], 'cantina': v['cantina'], 'cb': v['cb'], 'annata': v['annata'], 'tipo': v['tipo'],
                      'paese_vino': 'Italia' if v['regione'] else None, 'regione_vino': v['regione'],
                      'incerto': v['certezza'] == 'bassa'} for v in m['vini']],
            'fonti': m['fonti'], 'tipo_fonte': 'diario' if m['origine'] == 'diario' else 'stampa',
            'affidabilita': m.get('affidabilita'), 'note': m.get('note'),
            'da_confermare': m.get('affidabilita') == 'bassa',
        })
    esteri = json.load(open(os.path.join(BASE, 'dati', 'esteri_tutti.json'), encoding='utf-8'))
    scartate = 0
    for m in esteri:
        if m['vuota'] and not m['ospite_italiano']:
            scartate += 1      # né piatti né vini: restano in esteri_tutti.json, non entrano nella pagina
            continue
        note = re.sub(r"\[(aperta|sintesi)\]\s*", '', m.get('note') or '')
        note = re.sub(r"^CENA PER OSPITI ITALIANI\.?\s*", '', note).strip()
        for v in m['vini']:
            v['cb'] = v['cantina']
        tutte.append({
            'id': m['id'], 'paese': m['paese'], 'data': m['data'], 'breve': breve_estero(m),
            'ospitante': m['ospitante'], 'ospite': m['ospite'], 'op': paese_ospite(m),
            'cat': (m.get('categoria') or '').replace('_', ' ').replace('stato', 'Stato'),
            'occasione': m['occasione'], 'luogo': m['luogo'], 'piatti': m['piatti'], 'vini': m['vini'],
            'fonti': m['fonti'], 'tipo_fonte': m['tipo_fonte'], 'affidabilita': m['affidabilita'], 'note': note,
            'da_confermare': m['da_confermare'], 'sintesi': 'sintesi' in m['sigle'],
            'oi': m['ospite_italiano'], 'vuota': m['vuota'], 'sp': speciale(m),
        })
    for m in tutte:
        leggi_piatti(m)
    print('schede segnate e fuori dai confronti:', ', '.join('%s (%s)' % (m['id'], m['sp']) for m in tutte if m.get('sp')))
    print('schedario mondo: %d schede (%d Italia, %d estero); %d voci estere vuote lasciate fuori' % (
        len(tutte), sum(1 for m in tutte if m['paese'] == 'Italia'), sum(1 for m in tutte if m['paese'] != 'Italia'), scartate))
    return tutte


def costruisci_mondo():
    modello = os.path.join(QUI, 'v3_k2_schedario_mondo.html')
    if not os.path.exists(modello):
        print('manca il modello', modello, '- bozza saltata')
        return
    d = [snellisci(m) for m in carica_mondo()]
    js = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<' + chr(92) + '/')
    html = open(modello, encoding='utf-8').read()
    assert '/*DATI*/' in html and '/*COMUNE*/' in html and '/*LINGUA*/' in html
    html = html.replace('/*COMUNE*/', COMUNE).replace('/*LINGUA*/', json.dumps(LINGUA_ORIGINALE, ensure_ascii=False)).replace('/*DATI*/', js)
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
