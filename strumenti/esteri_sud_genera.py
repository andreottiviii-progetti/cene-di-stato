# -*- coding: utf-8 -*-
"""
esteri_sud_genera.py
Scrive dati/esteri/area_sud_uk.json: menu di cene/banchetti di Stato di Regno Unito, Irlanda,
Spagna, Portogallo, Grecia, Vaticano raccolti da FONTI SECONDARIE (2/12/2026).

Fonte e metodo: i dati sono stati letti a mano (WebSearch + WebFetch, solo lettura di pagine) e
trascritti qui sotto. Ogni voce ha il suo link. Le pagine che non si sono aperte (403, testo tagliato)
sono segnate con affidabilita 'bassa' o 'media' e con la nota "da sintesi del motore di ricerca".
Niente scaricamenti in blocco. Il programma non va in rete: riscrive solo il file JSON.
Si puo rilanciare: sovrascrive sempre lo stesso file.
"""
import json
import os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(BASE, "dati", "esteri")
OUT = os.path.join(OUT_DIR, "area_sud_uk.json")


def v(vino, cantina, annata, tipo, paese, regione):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
            "paese_vino": paese, "regione_vino": regione}


def m(paese, data, ospitante, ospite, occasione, luogo, piatti, vini, fonti, tipo_fonte, affidabilita, note):
    return {"paese": paese, "data": data, "ospitante": ospitante, "ospite": ospite,
            "occasione": occasione, "luogo": luogo, "piatti": piatti, "vini": vini,
            "fonti": fonti, "tipo_fonte": tipo_fonte, "affidabilita": affidabilita, "note": note}


UK = "Regno Unito"
IE = "Irlanda"
ES = "Spagna"
GR = "Grecia"
PT = "Portogallo"

MENU = []

# ------------------------------------------------------------------ REGNO UNITO
MENU.append(m(UK, "2005-03-15", "Elisabetta II", "Carlo Azeglio Ciampi (Presidente della Repubblica Italiana)",
    "Banchetto di Stato, visita di Stato 15-18 marzo 2005", "Buckingham Palace",
    ["Chicken and tomato soup", "Poached sea bass fillet",
     "Saddle of lamb with new potatoes, carrots, broad beans, green and yellow baby squash", "Salad",
     "Vanilla and chocolate terrine, fresh fruit"],
    [v("Bollinger Grande Année", "Bollinger", "1996", "bollicine", "Francia", "Champagne"),
     v("La Ina Fino", None, None, "fortificato", "Spagna", "Jerez"),
     v("Puligny-Montrachet 1er Cru Le Clavaillon", "Domaine Leflaive", "1998", "bianco", "Francia", "Borgogna"),
     v("La Poja", "Allegrini", "1999", "rosso", "Italia", "Veneto (Valpolicella)"),
     v("Fonseca (Porto)", "Fonseca", "1970", "fortificato", "Portogallo", "Douro")],
    ["https://firth.com/pe/p_eye023", "https://en.wikipedia.org/wiki/List_of_state_visits_received_by_Elizabeth_II"],
    "stampa", "media",
    "CASO ITALIANO: un vino italiano (Allegrini La Poja 1999). Fonte: pagina dell'archivio di un sito di fan che trascrive il menu "
    "dai resoconti dell'epoca (Press Association); aperta e letta. Lo champagne Bollinger e' per il brindisi agli ospiti italiani. "
    "Menu ufficiale in francese, qui in inglese come riportato."))

MENU.append(m(UK, "2011-05-24", "Elisabetta II", "Barack Obama (Presidente degli Stati Uniti)",
    "Banchetto di Stato, visita di Stato 24-26 maggio 2011", "Buckingham Palace",
    ["Fillet of sole with watercress and Nantua sauce",
     "New Season Windsor lamb with basil, zucchini, radishes, green beans, boulangère potatoes",
     "Vanilla charlotte with sour cherries", "Dessert fruits"],
    [v("Cuvée Merret Fitzrovia Rosé", "Ridgeview", "2004", "bollicine", "Regno Unito", "Sussex"),
     v("Chablis Grand Cru Les Clos", "Domaine William Fèvre", "2004", "bianco", "Francia", "Borgogna (Chablis)"),
     v("Échezeaux Grand Cru", "Domaine de la Romanée-Conti", "1990", "rosso", "Francia", "Borgogna"),
     v("Vintage Rich", "Veuve Clicquot Ponsardin", "2002", "bollicine", "Francia", "Champagne"),
     v("Royal Vintage Port", None, "1963", "fortificato", "Portogallo", "Douro")],
    ["https://westgarthwines.com/blogs/news/fit-for-a-president-state-dinner-pairings",
     "https://www.drvino.com/?p=9006",
     "https://www.decanter.com/wine-news/barack-obama-drinks-english-wine-on-buckingham-palace-visit-38588"],
    "stampa", "alta",
    "Due blog di vino concordano sui vini e sulle annate (pagine aperte); il titolo di Decanter conferma il Ridgeview. "
    "Nome del porto come scritto dalla prima fonte: 'Royal Vintage Port 1963'."))

MENU.append(m(UK, "2011-05-25", "Barack Obama", "Elisabetta II",
    "Cena di ricambio degli Obama per la Regina (non e' un banchetto di Stato)", "Winfield House, Londra (residenza dell'ambasciatore USA)",
    ["Dessert: pecan pie con gelato al brandy"],
    [v("Hudson Vineyard Chardonnay", "Kistler", "2006", "bianco", "Stati Uniti", "California (Sonoma)"),
     v("Fay Vineyard Cabernet Sauvignon", "Stag's Leap Wine Cellars", "2007", "rosso", "Stati Uniti", "California (Napa)"),
     v("Russian River Cuvée", "Iron Horse", "2005", "bollicine", "Stati Uniti", "California (Sonoma)")],
    ["https://www.drvino.com/?p=9006"], "stampa", "media",
    "Fonte unica (blog). Il blog scrive 'Stags Leap Fay Vineyard Cabernet Sauvignon 2007' (stampato '20007')."))

MENU.append(m(UK, "2014-04-08", "Elisabetta II", "Michael D. Higgins (Presidente d'Irlanda)",
    "Banchetto di Stato, visita di Stato 8-11 aprile 2014", "St George's Hall, Castello di Windsor",
    ["Fillet of Isle of Gigha halibut with young leeks and fine herb sauce",
     "Tournedos of Windsor estate beef with wild mushrooms and watercress purée",
     "Purple sprouting broccoli with hollandaise sauce; baked onions stuffed with parmesan; bulgur wheat",
     "Vanilla ice cream bombe with a Balmoral redcurrant centre"],
    [v("Cuvée Merret (nome scritto in modo errato dalla fonte)", "Ridgeview", "2009", "bollicine", "Regno Unito", "Sussex"),
     v("Meursault 1er Cru Perrières", "Chanson Père et Fils", "2005", "bianco", "Francia", "Borgogna"),
     v("Château Léoville-Barton (2ème Cru Classé)", "Château Léoville-Barton", "1990", "rosso", "Francia", "Bordeaux (Saint-Julien)"),
     v("Carte Blanche", "Louis Roederer", None, "bollicine", "Francia", "Champagne"),
     v("Vintage Port", "Quinta do Noval", "1996", "fortificato", "Portogallo", "Douro")],
    ["https://www.thejournal.ie/state-visit-menu-1405531-Apr2014/"],
    "stampa", "media",
    "Pagina aperta (The Journal, quotidiano online irlandese): il testo ha diversi refusi (corretti qui con i nomi noti). "
    "Il Louis Roederer Carte Blanche non ha annata. Ospite irlandese, banchetto nel Regno Unito."))

MENU.append(m(UK, "2015-03-03", "Elisabetta II", "Enrique Peña Nieto (Presidente del Messico)",
    "Banchetto di Stato, visita di Stato 3-5 marzo 2015", "Buckingham Palace",
    ["Poached fillets of Dover sole (con funghi e salsa di crostacei, secondo una fonte)",
     "Noisettes of Windsor Estate lamb", "Spiced chocolate torte"],
    [v("Pinot Noir Brut", "Camel Valley", "2008", "bollicine", "Regno Unito", "Cornovaglia")],
    ["https://glassofbubbly.com/?p=28623", "https://www.hellomagazine.com/royalty/2015030323781/queen-welcomes-mexico-president-state-tour/"],
    "stampa", "bassa",
    "DA SINTESI del motore di ricerca: la pagina di glassofbubbly.com rifiuta l'accesso (403), la pagina Hello! aperta non ha il menu. "
    "Due fonti discordano un poco sui piatti. Altri vini non trovati."))

MENU.append(m(UK, "2015-10-20", "Elisabetta II", "Xi Jinping (Presidente della Cina)",
    "Banchetto di Stato, visita di Stato 20-23 ottobre 2015", "Buckingham Palace",
    ["West coast turbot with lobster mousse", "Roasted loin of Balmoral venison with Madeira and truffle sauce, braised red cabbage, cocotte potatoes, timbale of celeriac and butternut squash",
     "Dark chocolate, mango and lime délice"],
    [v("Château Haut-Brion", "Château Haut-Brion", "1989", "rosso", "Francia", "Bordeaux (Pessac-Léognan)"),
     v("Spumante inglese (West Sussex)", "Ridgeview (secondo il titolo di The Drinks Business)", "2009", "bollicine", "Regno Unito", "Sussex"),
     v("Meursault 1er Cru Santenots", "Domaine Marquis d'Angerville", "2007", "bianco", "Francia", "Borgogna"),
     v("Vin de Constance", "Klein Constantia", "2008", "dolce", "Sudafrica", "Constantia"),
     v("Vintage Port", "Warre's", "1977", "fortificato", "Portogallo", "Douro")],
    ["https://www.decanter.com/wine-news/xi-jinping-dinner-haut-brion-1989-english-sparkling-wine-uncorked-279324",
     "https://www.thedrinksbusiness.com/2015/10/queen-serves-ridgeview-to-chinese-premier/",
     "https://www.scmp.com/news/china/diplomacy-defence/article/1870219/queens-banquet-xi-jinping-balmoral-venison-and-james"],
    "stampa", "media",
    "DA SINTESI: Decanter, The Drinks Business e SCMP rifiutano l'accesso o tagliano il testo. Haut-Brion 1989 e spumante inglese 2009 sono nel titolo/riassunto di Decanter. "
    "Meursault Santenots 2007, Vin de Constance 2008 e Warre's 1977 vengono da un riassunto di un'altra fonte non identificata: da ricontrollare. Piatti dal menu diffuso dal Palazzo (riassunti di stampa)."))

MENU.append(m(UK, "2016-11-01", "Elisabetta II", "Juan Manuel Santos (Presidente della Colombia)",
    "Banchetto di Stato, visita di Stato 1-3 novembre 2016", "Buckingham Palace",
    ["Dessert: entremets leggero al mango e frutto della passione (altri piatti non letti)"],
    [v("Blanc de Blancs", "Gusbourne", "2007", "bollicine", "Regno Unito", "Kent/Sussex"),
     v("Chardonnay (Marlborough)", "Dog Point", "2011", "bianco", "Nuova Zelanda", "Marlborough")],
    ["https://www.decanter.com/wine-news/english-sparkling-wine-served-columbian-royal-banquet-341410",
     "https://glassofbubbly.com/?p=32479"],
    "stampa", "bassa",
    "DA SINTESI: pagine Decanter/glassofbubbly non leggibili (403). Le fonti discordano sul giorno (31 ottobre o 1 novembre). "
    "Il menu completo e' una immagine nella pagina di Decanter, non letta."))

MENU.append(m(UK, "2017-07-12", "Elisabetta II", "Felipe VI (Re di Spagna)",
    "Banchetto di Stato, visita di Stato 12-14 luglio 2017", "Ballroom, Buckingham Palace",
    ["Trucha asalmonada al hinojo (trota salmonata al finocchio)", "Medallón de buey grand duc",
     "Judías españolas y rábanos; calabacines salteados; patatas fondantes",
     "Tarta de chocolate amargo y frambuesas", "Petits fours: garofani di zucchero (fiore simbolo della Spagna)"],
    [v("Alión", "Bodegas Alión (gruppo Vega Sicilia)", "2000", "rosso", "Spagna", "Ribera del Duero"),
     v("Pinot Noir Rosé Brut (aperitivo)", "Camel Valley", "2013", "bollicine", "Regno Unito", "Cornovaglia"),
     v("Corton-Charlemagne (secondo un riassunto di ricerca, fonte non identificata)", None, "2008", "bianco", "Francia", "Borgogna")],
    ["https://www.hola.com/cocina/noticiaslibros/2017071297062/menu-banquete-estado-viaje-reino-unido-reyes-espana/",
     "https://camelvalley.com/news/camel-valley-sparkling-at-buckingham-palace-and-clarence-house",
     "https://www.hola.com/realeza/casa_espanola/2017071297003/banquete-reyes-reino-unido/"],
    "stampa", "media",
    "CASO SPAGNOLO. Menu e Alión 2000 da Hola (pagina aperta). Camel Valley 2013 per l'aperitivo e' dichiarato dalla stessa cantina (pagina non aperta: errore di certificato; dato da riassunto). "
    "Corton-Charlemagne 2008 solo da riassunto: da verificare. Il Daily Mail (non aperto) scrive che non c'era sherry in menu, Decanter titola 'bond over sherry': discordanza non risolta."))

MENU.append(m(UK, "2018-10-23", "Elisabetta II", "Guglielmo Alessandro (Re dei Paesi Bassi)",
    "Banchetto di Stato, visita di Stato 23-24 ottobre 2018", "Ballroom, Buckingham Palace",
    ["Poached sole with champagne sauce", "Beef tenderloin with spinach, green beans, braised red cabbage", "Dolce al cioccolato (secondo la TV olandese NOS)"],
    [], ["https://www.dutchnews.nl/news/2018/10/diamonds-brexit-and-poached-sole-a-right-royal-banquet-in-london/",
         "https://nos.nl/artikel/2256146-staatsbanket-in-buckingham-palace-alsof-je-in-the-crown-zat"],
    "stampa", "media",
    "Pagina DutchNews aperta (cita RTL Nieuws): sei vini serviti, cinque bicchieri a posto, ma nessuna etichetta. Vini non trovati."))

MENU.append(m(UK, "2019-06-03", "Elisabetta II", "Donald Trump (Presidente degli Stati Uniti)",
    "Banchetto di Stato, visita di Stato 3-5 giugno 2019", "Buckingham Palace",
    ["Steamed halibut fillet with watercress mousse, asparagus spears and chervil sauce",
     "Saddle of new season Windsor lamb with herb stuffing, spring vegetables and port sauce",
     "Strawberry sablé with lemon verbena cream", "Fresh fruit", "Coffee and petits fours"],
    [v("Château Lafite-Rothschild", "Château Lafite-Rothschild", "1990", "rosso", "Francia", "Bordeaux (Pauillac)"),
     v("Spumante inglese Windsor Great Park", "Windsor Great Park Vineyard (gestito da Laithwaite's)", "2014", "bollicine", "Regno Unito", "Berkshire"),
     v("Classic Cuvée Rosé", "Hambledon", None, "bollicine", "Regno Unito", "Hampshire"),
     v("Chassagne-Montrachet 1er Cru Morgeot", "Louis Jadot", "2014", "bianco", "Francia", "Borgogna")],
    ["https://www.hellomagazine.com/cuisine/344238/donald-trump-state-banquet-menu",
     "https://nzherald.co.nz/lifestyle/donald-trumps-buckingham-palace-sumptuous-state-banquet-behind-the-scenes-of-queens-hospitality/JED5R27YXYIVLH53PCNQ2HMIRI",
     "https://www.thedrinksbusiness.com/2019/06/english-fizz-and-lafite-served-at-state-banquet/",
     "https://www.decanter.com/wine-news/served-trump-state-dinner-wines-417614/"],
    "stampa", "media",
    "Piatti: Hello! e NZ Herald aperti, concordi. Lafite 1990 e Windsor Great Park 2014: Hello! (e titolo Decanter/Drinks Business). Hambledon e Jadot: solo NZ Herald, che scrive anche 'Lafite 1900' in un punto (refuso); "
    "l'elenco NZ Herald potrebbe essere una lista di acquisto, non il menu: bassa certezza su quei due. Il porto, il dolce e lo champagne non sono nominati. Trump e' astemio."))

MENU.append(m(UK, "2022-11-22", "Carlo III", "Cyril Ramaphosa (Presidente del Sudafrica)",
    "Banchetto di Stato, visita di Stato 22-23 novembre 2022 (primo banchetto del regno)", "Buckingham Palace",
    ["Grilled brill with wild mushrooms, truffles and sorrel sauce (alternativa: ballotine of Windsor pheasant with artichokes, quince compote and port sauce)",
     "Assorted Chantenay carrots; kale and roasted butternut squash; braised fondant potatoes; salad",
     "Iced vanilla parfait with caramelised apples", "Coffee and petits fours"],
    [v("Blanc de Blancs", "Ridgeview", "2016", "bollicine", "Regno Unito", "Sussex"),
     v("Chassagne-Montrachet 1er Cru Morgeot Clos de la Chapelle", None, None, "bianco", "Francia", "Borgogna"),
     v("Château Feytit-Clinet", "Château Feytit-Clinet", "2000", "rosso", "Francia", "Bordeaux (Pomerol)"),
     v("Château Rieussec 1er Cru Classé", "Château Rieussec", "2007", "dolce", "Francia", "Bordeaux (Sauternes)"),
     v("Vintage Port", "Taylor's", "1983", "fortificato", "Portogallo", "Douro")],
    ["https://www.thedrinksbusiness.com/2022/11/all-the-wines-served-at-king-charles-first-state-banquet/",
     "https://www.sundaytimes.timeslive.co.za/sunday-times/lifestyle/food/2022-11-23-decoding-ramaphosas-meal-at-buckingham-palace/",
     "https://www.geo.tv/amp/454158-king-charles-first-state-banquet-menu-revealed"],
    "stampa", "media",
    "Piatti: Sunday Times (Sudafrica), pagina aperta. Vini: riassunto di The Drinks Business (pagina 403, non aperta); il Sunday Times dice solo 'selezione di vini francesi' e 'porto 1983' "
    "(lo chiama per errore inglese). Annata del Pomerol (2000) da un secondo riassunto."))

MENU.append(m(UK, "2023-11-21", "Carlo III", "Yoon Suk Yeol (Presidente della Corea del Sud)",
    "Banchetto di Stato, visita di Stato 21-23 novembre 2023", "Buckingham Palace",
    ["Poached-egg tartlet with spinach purée", "Pheasant with celeriac croquettes and Calvados sauce", "Salad", "Mango ice cream bombe"],
    [], ["https://itv.com/news/2023-11-21/king-dines-with-blackpink-at-banquet-for-south-korean-president",
         "https://www.theglobeandmail.com/business/article-king-charles-welcomes-south-koreas-president-with-state-banquet/"],
    "stampa", "bassa", "DA SINTESI del motore di ricerca (pagina ITV non aperta: timeout). Vini non trovati."))

MENU.append(m(UK, "2024-06-25", "Carlo III", "Naruhito (Imperatore del Giappone)",
    "Banchetto di Stato, visita di Stato 25-27 giugno 2024", "Ballroom, Buckingham Palace",
    ["Poached Scottish langoustines", "Cornish turbot", "Gelato con sorbetto di pesca su pesche compresse"],
    [], ["https://uk.news.yahoo.com/emperor-japan-joins-king-queen-153516832.html", "https://royal.uk/Japan"],
    "stampa", "bassa", "DA SINTESI: piatti da riassunti di stampa (Majesty Magazine, Yahoo). Vini non trovati."))

MENU.append(m(UK, "2024-12-03", "Carlo III", "Tamim bin Hamad Al Thani (Emiro del Qatar)",
    "Banchetto di Stato, visita di Stato 3-4 dicembre 2024", "Ballroom, Buckingham Palace",
    ["Tartlet of Cornish lobster and quail eggs",
     "Pheasant wrapped in Savoy cabbage, roasted celeriac purée, potato gratin, truffle sauce, winter vegetables (menu halal)"],
    [], ["https://www.aol.com/lifestyle/inside-royals-glittering-state-banquet-224828266.html",
         "https://www.lbc.co.uk/article/david-and-victoria-beckham-join-royals-at-glitzy-palace-banquet-for-qatari-state-5HjcwK9_2/"],
    "stampa", "bassa", "DA SINTESI: cinque vini per chi beve alcol piu' un mocktail analcolico creato per l'occasione, ma i nomi dei vini non sono stati trovati."))

MENU.append(m(UK, "2025-07-08", "Carlo III", "Emmanuel Macron (Presidente della Francia)",
    "Banchetto di Stato, visita di Stato 8-10 luglio 2025", "St George's Hall, Castello di Windsor",
    ["(piatti non trovati; chef consulente Raymond Blanc)"],
    [v("Spumante inglese (debutto)", "Taittinger", None, "bollicine", "Regno Unito", "Kent"),
     v("Château Haut-Brion", "Château Haut-Brion", "1996", "rosso", "Francia", "Bordeaux (Pessac-Léognan)"),
     v("Corton-Charlemagne", "Étienne Sauzet", "2022", "bianco", "Francia", "Borgogna"),
     v("Carte Blanche", "Louis Roederer", None, "bollicine", "Francia", "Champagne")],
    ["https://www.decanter.com/wine-news/macron-and-king-charles-toast-state-banquet-with-english-sparkling-wine-560888/",
     "https://www.purepeople.com/article/diner-detat-a-windsor-kate-middleton-william-charles-iii-et-camilla-ont-regale-leurs-invites-avec-un-menu-quatre-etoiles_a540229/1"],
    "stampa", "bassa",
    "DA SINTESI: Decanter non leggibile. Haut-Brion 1996 e Sauzet 2022 vengono da un riassunto che li attribuisce a ITV News; l'annata 2022 del Corton-Charlemagne e' insolita: DA VERIFICARE. "
    "Il Roederer Carte Blanche compare in un altro riassunto di Decanter e potrebbe appartenere a un altro evento. Il vecchio FONTI_ESTERE.md dava Haut-Brion 1996: coerente."))

MENU.append(m(UK, "2025-09-17", "Carlo III", "Donald Trump (Presidente degli Stati Uniti)",
    "Banchetto di Stato, visita di Stato 16-18 settembre 2025", "St George's Hall, Castello di Windsor",
    ["Hampshire watercress panna cotta with Parmesan shortbread and quail egg salad",
     "Organic Norfolk chicken ballotine wrapped in courgettes, thyme-infused jus",
     "Vanilla ice cream bombe with Kentish raspberry sorbet and lightly poached Victoria plums"],
    [v("Cuvée", "Wiston Estate", "2016", "bollicine", "Regno Unito", "Sussex"),
     v("Corton-Charlemagne Grand Cru", "Domaine Bonneau du Martray", "2018", "bianco", "Francia", "Borgogna"),
     v("Monte Bello", "Ridge Vineyards", "2000", "rosso", "Stati Uniti", "California (Santa Cruz Mountains)"),
     v("Extra Cuvée de Réserve", "Pol Roger", "1998", "bollicine", "Francia", "Champagne"),
     v("Vintage Port", "Warre's", "1945", "fortificato", "Portogallo", "Douro"),
     v("Cognac Grande Champagne (distillato)", "Hennessy", "1912", "non_noto", "Francia", "Cognac"),
     v("Queen's Cask whisky (distillato)", "Bowmore", "1980", "non_noto", "Regno Unito", "Islay")],
    ["https://www.countryandtownhouse.com/?p=380312",
     "https://westgarthwines.com/blogs/news/fit-for-a-president-state-dinner-pairings",
     "https://www.decanter.com/wine-news/trump-state-banquet-menu-california-wine-and-rare-whisky-served-565331"],
    "stampa", "alta",
    "Due pagine aperte (Country & Town House, blog Westgarth) concordi su vini e annate; titolo Decanter coerente. Aperitivo: cocktail Transatlantic Whisky Sour (Johnnie Walker). Il Warre's 1945 e' il porto dopo cena (nome produttore dal solo blog)."))

# ------------------------------------------------------------------ IRLANDA
MENU.append(m(IE, "1963-06-27", "Seán Lemass (Taoiseach)", "John F. Kennedy (Presidente degli Stati Uniti)",
    "Pranzo/cena di Stato per la visita del presidente USA", "Iveagh House, Dublino",
    ["Irish smoked salmon", "Clear turtle soup with parmesan chips",
     "Tournedos with mushroom sauce, parsley new potatoes, fresh peas", "Chilled strawberries with fresh cream"],
    [v("Château Le Tuquet", "Château Le Tuquet", "1959", "bianco", "Francia", "Bordeaux (Graves)"),
     v("Le Corton", "Bouchard Père et Fils (secondo il link della fonte)", "1959", "rosso", "Francia", "Borgogna")],
    ["https://rte.ie/brainstorm/2024/1014/1475292-john-f-kennedy-jfk-state-dinner-dublin-iveagh-house-june-1963"],
    "stampa", "media", "Pagina RTE Brainstorm aperta (articolo con la scansione del menu dagli archivi nazionali). Fuori dal periodo 2000-2025 ma utile per la storia. Il produttore del Corton e' dedotto dal link."))

MENU.append(m(IE, "1984-06-03", "Garret FitzGerald (Taoiseach)", "Ronald Reagan (Presidente degli Stati Uniti)",
    "Cena di Stato per la visita del presidente USA", "Dublin Castle, State Apartments",
    ["Dublin Bay prawns", "Turtle soup", "Fillet of prime Irish beef with carrots and Parisian potatoes", "Cheese", "Fresh strawberries"],
    [v("Chablis Grand Cru Les Vaudésirs (tavolo d'onore)", None, "1981", "bianco", "Francia", "Borgogna (Chablis)"),
     v("Château Lynch-Bages (tavolo d'onore)", "Château Lynch-Bages", "1978", "rosso", "Francia", "Bordeaux (Pauillac)"),
     v("Petit Chablis (altri tavoli)", None, "1982", "bianco", "Francia", "Borgogna (Chablis)"),
     v("Château Cantenac-Brown (altri tavoli)", "Château Cantenac-Brown", "1980", "rosso", "Francia", "Bordeaux (Margaux)")],
    ["https://www.irishtimes.com/news/politics/finest-wine-reserved-for-top-table-at-ronald-reagan-s-state-dinner-1.2041373",
     "https://westgarthwines.com/blogs/news/fit-for-a-president-state-dinner-pairings"],
    "stampa", "alta", "Irish Times (aperta) dai fascicoli del Dipartimento del Taoiseach all'Archivio nazionale; il blog conferma. Solo il tavolo d'onore ebbe i vini migliori."))

MENU.append(m(IE, "2011-05-18", "Mary McAleese (Presidente d'Irlanda)", "Elisabetta II",
    "Cena di Stato per la visita di Stato della Regina (172 ospiti)", "Dublin Castle",
    ["Cured salmon with Burren smoked salmon cream, lemon balm jelly, horseradish, wild watercress, Kilkenny rapeseed oil",
     "Slaney Valley beef rib, ox cheek and tongue, smoked champ potatoes, spring cabbage, broad beans, carrots",
     "West Cork cream set with carrageen moss, Meath strawberries, yoghurt mousse, soda bread biscuits, apple balsamic meringue",
     "Cheeses: Glebe Brethan, Milleens, Knockdrinna, Cashel Blue"],
    [v("Château de Fieuzal (Pessac-Léognan, bianco)", "Château de Fieuzal", "2005", "bianco", "Francia", "Bordeaux (Graves)"),
     v("Château Lynch-Bages", "Château Lynch-Bages", "1998", "rosso", "Francia", "Bordeaux (Pauillac)")],
    ["https://www.irishtimes.com/news/fit-for-a-queen-irish-cuisine-gets-the-banquet-treatment-1.575150",
     "https://www.irishexaminer.com/ireland/fine-wine-on-the-menu-for-the-officials-who-dine-for-their-country-469240.html",
     "https://www.irishtimes.com/news/irish-produce-to-fore-for-state-dinner-1.876773"],
    "stampa", "alta", "Irish Times (aperta) per piatti e vini; l'Irish Examiner del 2018 conferma Fieuzal 2005 e Lynch-Bages 1998 e dice che il Fieuzal e' il vino di Lochlann Quinn. Chef: Ross Lewis (Chapter One)."))

MENU.append(m(IE, "2018-02-14", "Michael D. Higgins", "Sergio Mattarella (Presidente della Repubblica Italiana)",
    "Cena di Stato, visita di Stato in Irlanda 14-15 febbraio 2018", "Áras an Uachtaráin, Dublino",
    [], [],
    ["https://president.ie/en/diary/details/president-hosts-a-state-dinner-in-honour-of-president-of-italy-h.e.-sergio",
     "https://www.irishtimes.com/news/politics/italian-president-says-cultural-bonds-key-to-common-european-future-1.3392417"],
    "ufficiale", "bassa", "CASO ITALIANO SENZA MENU: la pagina ufficiale del diario presidenziale (403 ai programmi) e l'Irish Times non riportano menu ne' vini nei riassunti letti. Da cercare a mano (RTE, Irish Independent, Sunday Times)."))

MENU.append(m(IE, "2023-04-13", "Leo Varadkar (Taoiseach)", "Joe Biden (Presidente degli Stati Uniti)",
    "Cena ufficiale per la visita del presidente USA", "Dublin Castle, State Apartments",
    ["Lambay Island crab cake, asparagus, chervil, pickled cucumber, wasabi sesame",
     "Roast saddle of lamb, confit lamb shoulder, duck fat fondant potato, rainbow carrots, pea and mint purée, sherry vinegar jus",
     "Tonka bean, pear and maple syrup mousse tart, matcha tea crumb, ginger caramel", "Guinness and treacle bread; Cuinneog butter"],
    [v("Vino (non nominato)", None, None, "non_noto", None, None),
     v("Perry irlandese frizzante", None, None, "bollicine", "Irlanda", None),
     v("Kinsale Irish Mead (idromele)", "Kinsale Mead", None, "dolce", "Irlanda", "Cork")],
    ["https://www.irishtimes.com/food/2023/04/14/behind-the-scenes-at-the-biden-banquet-a-weeks-notice-security-checks-no-phones-and-coca-cola-for-the-us-president",
     "https://www.irishtimes.com/food/2023/04/13/dinner-with-the-us-president-in-dublin-castle-whats-on-the-menu"],
    "stampa", "alta", "Irish Times (due pagine aperte). Cena offerta dal governo, non dal Presidente. Nessuna cantina o annata. Biden bevve Coca-Cola."))

MENU.append(m(IE, "2024-05-19", "Michael D. Higgins", "Sergio Mattarella (Presidente della Repubblica Italiana)",
    "Cena con il Presidente italiano (visita di tre giorni prima delle europee)", "Áras an Uachtaráin, Dublino",
    [], [],
    ["https://president.ie/diary/details/president-hosts-a-dinner-for-h.e-mr-sergio-mattarella-president-of-italy",
     "https://www.agi.it/politica/news/2024-05-19/mattarella-a-dublino-al-centro-ue-e-donazione-parco-italia-26446470/"],
    "ufficiale", "bassa", "CASO ITALIANO SENZA MENU: trovati solo il programma e i discorsi; nessun menu."))

# ------------------------------------------------------------------ SPAGNA
MENU.append(m(ES, "2004-05-21", "Casa Reale di Spagna", "Invitati alle nozze di Felipe e Letizia",
    "Cena della vigilia delle nozze (non e' un pranzo di Stato)", "Palazzo El Pardo, Madrid",
    ["Aperitivi nel Patio de los Austrias", "Asparagi bianchi di Tudela con tartufo estivo e il suo brodo",
     "Rana pescatrice con fave alla menta, ravioli di pomodoro iberico, aceto di Jerez",
     "Petto d'anatra in escabeche leggero di vino rosso, purea di limone", "Cioccolato, cocco e frutti rossi con sorbetto di agrumi"],
    [v("Clarión", "Viñas del Vero", None, "bianco", "Spagna", "Somontano"),
     v("Milmanda", "Torres", None, "bianco", "Spagna", "Conca de Barberà"),
     v("Colección 125", "Chivite", None, "bianco", "Spagna", "Navarra"),
     v("Reserva (magnum)", "Matarromera", None, "rosso", "Spagna", "Ribera del Duero"),
     v("Moscatel MR", "Telmo Rodríguez", None, "dolce", "Spagna", "Málaga")],
    ["https://www.casareal.es/ES/Documents/boda/cena/cena.html",
     "https://www.vinetur.com/20260605102161/que-se-bebe-en-la-casa-real-mapa-del-vino-espanol.html"],
    "ufficiale", "alta",
    "Menu pubblicato dalla Casa Reale (aperto). Annate non indicate. Il produttore del moscatel (Telmo Rodriguez) viene da Vinetur. Per il banchetto del giorno delle nozze Vinetur indica un Imperial Gran Reserva 1994 di CVNE, albarino Terras Gaudas e cava rosado Perelada (pagina aperta)."))

MENU.append(m(ES, "2004-05-22", "Casa Reale di Spagna", "Invitati alle nozze di Felipe e Letizia",
    "Banchetto di nozze (non e' un pranzo di Stato)", "Palazzo Reale, Madrid",
    [],
    [v("Cava rosado (aperitivo)", "Perelada", None, "bollicine", "Spagna", "Penedès"),
     v("Albariño", "Terras Gaudas", None, "bianco", "Spagna", "Rías Baixas"),
     v("Imperial Gran Reserva", "CVNE", "1994", "rosso", "Spagna", "Rioja"),
     v("Casta Diva", "Gutiérrez de la Vega", None, "dolce", "Spagna", "Alicante")],
    ["https://www.vinetur.com/20260605102161/que-se-bebe-en-la-casa-real-mapa-del-vino-espanol.html"],
    "stampa", "media", "Vinetur dice che i dettagli variano da un mezzo all'altro; l'autore non conferma chi scelse i vini."))

MENU.append(m(ES, "2018-04-16", "Felipe VI e Letizia", "Marcelo Rebelo de Sousa (Presidente del Portogallo)",
    "Cena di gala, visita di Stato in Spagna", "Palazzo Reale, Madrid",
    ["Menu a base di cozze e rana pescatrice (chef Ramón Freixa)"],
    [v("Vino bianco, vino rosso, cava, porto (solo tipi, nessuna etichetta)", None, None, "non_noto", None, None)],
    ["https://www.hola.com/realeza/casa_espanola/20180416122942/cena-gala-marcelo-rebelo-sousa-portugal/"],
    "stampa", "media", "Hola (pagina aperta). Caso con ospite portoghese; vini senza etichette."))

MENU.append(m(ES, "2018-11-28", "Felipe VI e Letizia", "Xi Jinping (Presidente della Cina)",
    "Cena di gala, visita di Stato 27-29 novembre 2018 (data della cena da verificare)", "Palazzo Reale, Madrid",
    [],
    [v("Reserva Selección Especial", "Muga", "2014", "rosso", "Spagna", "Rioja"),
     v("Legardeta Chardonnay", "Chivite", "2017", "bianco", "Spagna", "Navarra")],
    ["https://nuevecuatrouno.com/2018/12/08/reyes-espana-felipe-vino-rioja-cena-gala-presidente-china/",
     "https://www.vinetur.com/20260605102161/que-se-bebe-en-la-casa-real-mapa-del-vino-espanol.html"],
    "stampa", "media", "Nueve Cuatro Uno (403, non aperta; dato dal riassunto di ricerca) e Vinetur (aperta) ricordano la cena a Xi senza darne i piatti. Piatti non trovati."))

MENU.append(m(ES, "2021-11-16", "Felipe VI e Letizia", "Sergio Mattarella (Presidente della Repubblica Italiana)",
    "Cena di gala, visita di Stato in Spagna (prima cena di gala al Palazzo Reale dopo la pandemia, circa 90 ospiti)", "Palazzo Reale, Madrid (salone da pranzo di gala)",
    ["Txangurro (granchio) con tuorli di riccio di mare e spuma di cavolfiore", "Nasello su pil-pil di sottaceti", "Castagna con vaniglia e meringa"],
    [],
    ["https://www.quien.com/realeza/2021/11/17/reina-letizia-deslumbra-primera-cena-gala-en-dos-anos",
     "https://www.hola.com/realeza/casa_espanola/20211116199686/reyes-felipe-letizia-reciben-presidente-italia/"],
    "stampa", "media", "CASO ITALIANO. Menu da Quién (aperta); i vini non compaiono in nessuna pagina letta. Da cercare: comunicato Casa Reale del 16/11/2021 e Vinetur/Sobremesa."))

MENU.append(m(ES, "2022-06-28", "Felipe VI e Letizia", "Capi di Stato e di governo del vertice NATO",
    "Cena di gala per il vertice NATO", "Palazzo Reale, Madrid",
    ["Tredici aperitivi (buñuelo de bacalao, tortilla de camarón, brioche di tonno rosso, ceviche di corvina, gazpacho ecc.)",
     "Nasello con salsa meunière, tapioca e uova di trota", "Spuma di cocco con granita di menta e frutto della passione"],
    [], ["https://www.elindependiente.com/tendencias/2022/06/28/detalles-menu-cena-palacio-real-cumbre-otan-letizia-traje-repetido/",
         "https://nuevecuatrouno.com/2022/06/30/vinos-rioja-protagonistas-cumbre-otan-museo-prado-cena/"],
    "stampa", "media", "El Independiente (aperta): vini non noti. Il titolo di Nueve Cuatro Uno (non aperta, 403) dice che vini di Rioja furono protagonisti alla cena al Museo del Prado: da leggere a mano."))

MENU.append(m(ES, "2026-06-08", "Chiesa di Madrid (palazzo arcivescovile; ospitante non indicato nella fonte)", "Papa Leone XIV",
    "Cena arcivescovile durante la visita del Papa a Madrid", "Palazzo arcivescovile di Madrid",
    ["Croquetas de cocido, jamón ibérico, salmone affumicato", "Gazpacho con txangurro; insalata russa con gamberi di Motril",
     "Cernia al forno", "Soufflé di Lhardy (menu di Lhardy scelto dalla Real Academia de Gastronomía)"],
    [v("Trapera (rosado)", "Bodegas Margón", "2024", "rosato", "Spagna", "DO León"),
     v("Ultreia Villegas (tinto)", "Raúl Pérez", "2023", "rosso", "Spagna", "DO Bierzo"),
     v("Blanco godello (cuvée per Lhardy)", "Raúl Pérez", None, "bianco", "Spagna", "DO Bierzo")],
    ["https://www.directoalpaladar.com/enologia/ribera-rioja-tres-vinos-que-se-sirvieron-cena-arzobispal-al-papa-leon-xiv-eran-leon",
     "https://www.eldebate.com/espana/castilla-y-leon/20260608/tres-vinos-leoneses-le-han-servido-papa-cena-palacio-episcopal-madrid_426498_amp.html"],
    "stampa", "alta", "CASO VATICANO (Papa come ospite). Direct al Paladar aperta; El Debate e Diario de Leon concordano sui tre vini della provincia di Leon."))

# ------------------------------------------------------------------ GRECIA
MENU.append(m(GR, "2021-03-24", "Katerina Sakellaropoulou (Presidente della Repubblica Ellenica)", "Capi di Stato e dignitari per il bicentenario della Rivoluzione del 1821",
    "Cena al Palazzo Presidenziale (menu di Quaresima, solo pesce; chef Lefteris Lazarou)", "Palazzo Presidenziale, Atene",
    ["Biscotto al nero di seppia con crema di tarama bianca e uova di pesce", "Kakavia (zuppa di pesce) con peskandritsa dell'Eubea e olio di Kalamata",
     "Tritato di gamberi in brodo con foglia di cavolo e zafferano di Kozani", "Filetto di christopsaro con purea di radici invernali e pomodorini cretesi",
     "Cioccolato bianco e mastice di Chio, pistacchi di Egina"],
    [v("Vini bianchi greci (non nominati)", None, None, "bianco", "Grecia", None),
     v("Apospiriti (rosso dolce)", "Oinopoiitiki Lipsoi (cantina di Lipsi)", None, "dolce", "Grecia", "Lipsi (Dodecaneso)")],
    ["https://www.athensvoice.gr/politics/707206_proedriko-megaro-menoy-toy-leyteri-lazaroy-stoys-igetes"],
    "stampa", "media", "Athens Voice (pagina aperta). Senza annate ne' etichette dei bianchi."))

# ------------------------------------------------------------------ PORTOGALLO
MENU.append(m(PT, "2016-11-28", "Marcelo Rebelo de Sousa (Presidente del Portogallo)", "Felipe VI e Letizia (Re di Spagna)",
    "Cena di gala della visita di Stato in Portogallo", "Palazzo dei Duchi di Braganza, Guimarães",
    [], [],
    ["https://www.hola.com/realeza/casa_espanola/2016112890031/reyes-espana-cena-gala-portugal/"],
    "stampa", "bassa", "SENZA MENU: l'articolo di Hola (aperto) descrive la cena (circa 150 ospiti) ma non menu ne' vini. Nessuna fonte portoghese trovata (budget di ricerche finito)."))


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(MENU, f, ensure_ascii=False, indent=2)
    per_paese = Counter(x["paese"] for x in MENU)
    con_annate = Counter(x["paese"] for x in MENU if any(w["annata"] for w in x["vini"]))
    con_vini = Counter(x["paese"] for x in MENU if x["vini"])
    con_piatti = Counter(x["paese"] for x in MENU if x["piatti"])
    print("Totale voci:", len(MENU))
    for p in per_paese:
        print(p, "voci", per_paese[p], "con piatti", con_piatti[p], "con vini", con_vini[p], "con annate", con_annate[p])
    ita = [x["data"] + " " + x["paese"] + " " + x["ospite"] for x in MENU
           if any(w["paese_vino"] == "Italia" for w in x["vini"]) or "Mattarella" in x["ospite"] or "Ciampi" in x["ospite"]]
    print("Italiani:", ita)


if __name__ == "__main__":
    main()
