# -*- coding: utf-8 -*-
"""
esteri_fr_costruisci.py

Costruisce dati/esteri/area_francese.json (menu di cene/pranzi ufficiali ospitati
da Francia, Belgio, Lussemburgo, Monaco) a partire dai dati raccolti a mano il 2/12/2026
con ricerche web e lettura di singole pagine (nessuno scaricamento in blocco).

Fonte e metodo: ogni voce sotto e' stata letta in una pagina web citata in "fonti".
Nelle note: [aperta] = pagina aperta e letta; [sintesi] = solo riassunto del motore di
ricerca (la pagina non si apriva: 403/404). Da ricontrollare prima di pubblicare.

Uso:  python -I esteri_fr_costruisci.py
Riprendibile: il file contiene tutti i dati; basta rilanciarlo.
"""
import json
import os
import collections

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "dati", "esteri", "area_francese.json")


def v(vino, cantina, annata, tipo, paese="Francia", regione=None, nota=None):
    d = {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
         "paese_vino": paese, "regione_vino": regione}
    if nota:
        d["nota"] = nota
    return d


MENU = []

# ---------------------------------------------------------------- FRANCIA
MENU.append({
    "paese": "Francia", "data": "2024-06-08",
    "ospitante": "Emmanuel e Brigitte Macron", "ospite": "Joe e Jill Biden",
    "occasione": "Cena di Stato per la visita di Stato del presidente USA in Francia",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": ["Insalata di finocchio, piselli e verdure con petali commestibili e vinaigrette",
               "Pollo con riso e carote su carciofo",
               "Formaggi",
               "Dolce a forma di rosa (cioccolato, fragola, lampone) con coulis"],
    "vini": [
        v("Veuve Clicquot Brut Carte Jaune", "Veuve Clicquot", None, "bollicine", regione="Champagne"),
        v("Château d'Esclans Garrus", "Château d'Esclans", "2022", "rosato", regione="Provenza",
          nota="La fonte lo mette tra i bianchi; Garrus e' un rosato di Provenza (verificare)."),
        v("Bâtard-Montrachet Grand Cru", None, "2018", "bianco", regione="Borgogna"),
        v("Château Margaux", "Château Margaux", "2006", "rosso", regione="Bordeaux"),
        v("Veuve Clicquot La Grande Dame", "Veuve Clicquot", "2015", "bollicine", regione="Champagne"),
    ],
    "fonti": ["https://westgarthwines.com/blogs/news/fit-for-a-president-state-dinner-pairings"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[aperta] Unica fonte: blog di un commerciante di vini (Westgarth Wines), che non cita da dove prende la lista. "
            "Il riassunto di un motore di ricerca non ha trovato conferme indipendenti. Controllare su Drinks Business / Decanter (pagine che rispondono 403 ai programmi) prima di usarla. "
            "La fonte indica 'visita di Stato' del 8/6/2024 (cena all'Eliseo)."
})

MENU.append({
    "paese": "Francia", "data": "2023-09-20",
    "ospitante": "Emmanuel e Brigitte Macron", "ospite": "Re Carlo III e la regina Camilla",
    "occasione": "Banchetto di Stato per la visita di Stato del re del Regno Unito",
    "luogo": "Reggia di Versailles, Galleria degli Specchi (160 convitati)",
    "piatti": ["Astice blu e granchio (crab cake) su panna cotta mandorla-sake (Anne-Sophie Pic)",
               "Pollo di Bresse marinato nello champagne, gratin di porcini, salsa di mais (Yannick Alléno)",
               "Formaggi: Comté 30 mesi, caprino, Stichelton, gelatina di mirabelle",
               "Dolce ai lamponi con macaron Ispahan (Pierre Hermé)"],
    "vini": [
        v("Château Mouton Rothschild", "Château Mouton Rothschild", "2004", "rosso", regione="Bordeaux (Pauillac)",
          nota="In doppie magnum; l'etichetta del 2004 e' un acquerello di Carlo, allora Principe di Galles."),
        v("Pol Roger Cuvée Sir Winston Churchill", "Pol Roger", "2013", "bollicine", regione="Champagne",
          nota="In magnum."),
        v("Bâtard-Montrachet Grand Cru", None, "2018", "bianco", regione="Borgogna"),
    ],
    "fonti": ["https://uk.style.yahoo.com/inside-historic-state-banquet-versailles-182756605.html",
              "https://mashed.com/1634047/france-king-charles-state-dinner-cost",
              "https://nzherald.co.nz/lifestyle/macrons-916k-lobster-banquet-for-king-charles-blew-hole-in-elysees-finances-account-shows/DFHWP2CZNVB5ZKF3PPHLZFS6MQ",
              "https://www.decanter.com/wine-news/king-charles-versailles-banquet-wines-menu-511929/",
              "https://www.tastefrance.com/magazine/trends/taste-diplomacy-iconic-franco-british-banquets"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[aperta] Yahoo UK, Mashed (che cita il Daily Mail), NZ Herald. Decanter [sintesi]: la lista non e' ufficiale; Le Figaro parlo' di Borgogna, Bordeaux e Champagne. "
            "Prima del banchetto brindisi all'Eliseo con Champagne Salon 1948 (anno di nascita del re; fonte Decanter, sintesi). "
            "Costo del banchetto circa 475.000 euro (NZ Herald)."
})

MENU.append({
    "paese": "Francia", "data": "2019-03-25",
    "ospitante": "Emmanuel e Brigitte Macron", "ospite": "Xi Jinping",
    "occasione": "Cena di Stato per la visita del presidente cinese",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": [],
    "vini": [v("Château Margaux", "Château Margaux", "1996", "rosso", regione="Bordeaux (Margaux)")],
    "fonti": ["https://www.chateau-margaux.com/en/actualites/2019/du-chateau-margaux-a-lelysee"],
    "tipo_fonte": "ufficiale", "affidabilita": "media",
    "note": "[sintesi] Comunicato della stessa cantina (Château Margaux), non dell'Eliseo; la pagina non si e' aperta (404 con l'indirizzo senza spazio; il motore la riporta con uno spazio). "
            "Menu non pubblicato dall'Eliseo; secondo SCMP un menu trapelato parlava di cosce di rana alla salsa di acetosa, pasticcio di faraona, rombo, agnello (non chiaro se per questa cena). "
            "SCMP attribuisce a questa cena anche la lista Pol Roger / Pétrus / Drouhin (vedi voce successiva), ma Decanter la attribuisce alla cena privata del giorno prima."
})

MENU.append({
    "paese": "Francia", "data": "2019-03-24",
    "ospitante": "Emmanuel Macron", "ospite": "Xi Jinping",
    "occasione": "Cena privata prima della visita di Stato a Parigi (non cena di Stato)",
    "luogo": "Beaulieu-sur-Mer (Costa Azzurra)",
    "piatti": [],
    "vini": [
        v("Pol Roger Cuvée Sir Winston Churchill", "Pol Roger", "2000", "bollicine", regione="Champagne"),
        v("Pétrus", "Pétrus", "2002", "rosso", regione="Bordeaux (Pomerol)"),
        v("Montrachet Grand Cru 'Marquis de Laguiche'", "Joseph Drouhin", "2011", "bianco", regione="Borgogna"),
    ],
    "fonti": ["https://www.decanter.com/wine-news/macron-xi-dinner-petrus-410979/",
              "https://scmp.com/news/china/diplomacy/article/3261657/emmanuel-macron-offers-chinas-xi-jinping-taste-french-hospitality-state-dinner"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[sintesi] Titolo e riassunti di Decanter (che cita Le Figaro) e SCMP; le pagine rispondono con testo tagliato o 403. "
            "Fonti discordi sul luogo: Decanter dice cena privata sulla Riviera, SCMP la mette alla cena di Stato dell'Eliseo. "
            "Il Figaro originale non e' stato letto."
})

MENU.append({
    "paese": "Francia", "data": "2024-12-07",
    "ospitante": "Emmanuel e Brigitte Macron", "ospite": "Capi di Stato e di governo e leader di organizzazioni internazionali (riapertura di Notre-Dame)",
    "occasione": "Cena per la riapertura della cattedrale di Notre-Dame",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": ["Supreme di pollo di Bresse arrosto con tartufo nero"],
    "vini": [v("Château Lafite Rothschild", "Château Lafite Rothschild", "2001", "rosso", regione="Bordeaux (Pauillac)")],
    "fonti": ["https://www.lafite.com/the-taste-of-history/"],
    "tipo_fonte": "ufficiale", "affidabilita": "media",
    "note": "[aperta] Pagina della cantina (Lafite), non dell'Eliseo. Altri vini della serata non noti. "
            "Nessuna conferma indipendente trovata (un riassunto di ricerca non ha trovato Lafite 2001 in altre fonti). Tra gli ospiti, anche il presidente Mattarella (a Parigi per la cerimonia, secondo Il Sole 24 Ore; non verificato che fosse alla cena)."
})

MENU.append({
    "paese": "Francia", "data": "2026-07-14",
    "ospitante": "Emmanuel e Brigitte Macron", "ospite": "Capi di Stato e di governo",
    "occasione": "Cena della Festa nazionale (14 luglio)",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": [],
    "vini": [v("Champagne Grande Sendrée", "Drappier", "2012", "bollicine", regione="Champagne")],
    "fonti": ["https://www.thedrinksbusiness.com/2026/08/champagne-drappier-served-at-presidential-banquet/",
              "https://www.thedrinksbusiness.com/?p=728616"],
    "tipo_fonte": "stampa", "affidabilita": "bassa",
    "note": "[sintesi] La pagina di Drinks Business risponde 403. Il dato viene dal proprietario della cantina (Michel Drappier), nessun menu ufficiale. "
            "L'anno 2026 e' dedotto dalla data dell'articolo (agosto 2026, 'il mese scorso'): da controllare."
})

MENU.append({
    "paese": "Francia", "data": "2005-07-15",
    "ospitante": "Jacques Chirac", "ospite": "Luiz Inácio Lula da Silva (presidente del Brasile)",
    "occasione": "Cena di Stato",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": ["Insalata di foie gras fatto in casa, alla maniera della Corrèze"],
    "vini": [v("Château Rieussec", "Château Rieussec", "1989", "dolce", regione="Bordeaux (Sauternes)")],
    "fonti": ["https://www.lafite.com/the-taste-of-history/"],
    "tipo_fonte": "ufficiale", "affidabilita": "media",
    "note": "[aperta] Pagina della cantina (gruppo Lafite). Menu parziale: solo antipasto e un vino."
})

MENU.append({
    "paese": "Francia", "data": "1963-01-21",
    "ospitante": "Charles de Gaulle", "ospite": "Konrad Adenauer (cancelliere tedesco)",
    "occasione": "Pranzo alla vigilia del Trattato dell'Eliseo",
    "luogo": "Parigi (Eliseo)",
    "piatti": ["Sella di vitello Orloff"],
    "vini": [v("Château Lafite Rothschild", "Château Lafite Rothschild", "1953", "rosso", regione="Bordeaux (Pauillac)")],
    "fonti": ["https://www.lafite.com/the-taste-of-history/"],
    "tipo_fonte": "ufficiale", "affidabilita": "media",
    "note": "[aperta] Pagina della cantina. Luogo e occasione ricavati dalla data; la pagina parla di 'luncheon for Chancellor Adenauer'."
})

MENU.append({
    "paese": "Francia", "data": "1961-06",
    "ospitante": "Charles de Gaulle", "ospite": "John F. e Jacqueline Kennedy",
    "occasione": "Visita ufficiale del presidente USA (Eliseo 31/5/1961 e Versailles 1/6/1961)",
    "luogo": "Eliseo o Versailles (le fonti non concordano)",
    "piatti": [],
    "vini": [
        v("Riesling", None, "1955", "bianco", regione="Alsazia"),
        v("Château Cheval Blanc", "Château Cheval Blanc", "1953", "rosso", regione="Bordeaux (Saint-Émilion)"),
        v("Corton Grancey", "Louis Latour (cantina dedotta dal nome della cuvée)", "1953", "rosso", regione="Borgogna"),
        v("Champagne Lanson", "Lanson", "1952", "bollicine", regione="Champagne"),
    ],
    "fonti": ["https://www.slate.fr/story/266836/repas-officiels-visite-etat-diana-kadhafi-kennedy-poutine-diplomatie-gastronomie-histoire-culturelle",
              "https://fr.gaultmillau.com/fr/news/christophe-marguin-vend-aux-encheres-sa-collection-de-menus-royaux-et-presidentiels"],
    "tipo_fonte": "asta-collezione", "affidabilita": "media",
    "note": "[sintesi] Slate.fr (403 al mio accesso) racconta i menu venduti da Millon (collezione Marguin, 31/5/2024): due ricerche diverse riportano la stessa lista di vini, "
            "ma una la lega alla cena dell'Eliseo del 31/5, l'altra al pranzo/cena di Versailles. Il menu di Versailles fu rifatto da Mathieu Viannay a La Mère Brazier (Lione) il 21/3/2024 (Gault&Millau, [aperta]). "
            "Un sito di commercianti (Comptoir des Millésimes, [aperta], tono da leggenda) cita invece Cap de Mourlin 1945 bevuto con Kennedy: non attendibile. "
            "Piatti del menu non letti; sono nel catalogo Millon."
})

MENU.append({
    "paese": "Francia", "data": "2004-04",
    "ospitante": "Jacques Chirac", "ospite": "Elisabetta II",
    "occasione": "Cena per il centenario dell'Entente cordiale",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": [],
    "vini": [
        v("Champagne Dom Pérignon (Cru Grande Réserve)", "Moët & Chandon", "1995", "bollicine", regione="Champagne",
          nota="Dicitura come nel riassunto di Decanter: da verificare."),
        v("Château Mouton Rothschild", "Château Mouton Rothschild", "1988", "rosso", regione="Bordeaux (Pauillac)"),
        v("Château d'Yquem", "Château d'Yquem", "1990", "dolce", regione="Bordeaux (Sauternes)"),
        v("Château Margaux", "Château Margaux", "1961", "rosso", regione="Bordeaux (Margaux)",
          nota="Solo secondo The Drinks Business (riassunto); in contrasto con Decanter."),
    ],
    "fonti": ["https://www.decanter.com/wine-news/mouton-on-the-list-again-as-chirac-toasts-entente-102289/",
              "https://www.thedrinksbusiness.com/2020/10/these-are-the-wines-drunk-by-heads-of-state/"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[sintesi] Pagine Decanter (testo tagliato) e Drinks Business (403): ho solo i riassunti del motore. "
            "Decanter: Dom Pérignon 1995, Mouton 1988, Yquem 1990 (e il Mouton richiamava il regalo di Chirac a Blair del 1989). "
            "L'anno 2004 e' dedotto dal centenario dell'Entente cordiale; mese da verificare."
})

MENU.append({
    "paese": "Francia", "data": "2014-06-06",
    "ospitante": "François Hollande", "ospite": "Elisabetta II e il principe Filippo",
    "occasione": "Cena per il 70o anniversario dello sbarco in Normandia",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": ["Foie gras", "Agnello di Sisteron con verdure", "Formaggi (Rochefort, Reblochon)", "Dolci estivi"],
    "vini": [
        v("Sauternes (etichetta non indicata)", None, None, "dolce", regione="Bordeaux (Sauternes)"),
        v("Premier cru di Bordeaux (etichetta non indicata)", None, None, "rosso", regione="Bordeaux"),
    ],
    "fonti": ["https://bonjourparis.com/food-and-drink/le-diner-detat-a-tool-of-french-soft-power/",
              "https://www.parismatch.be/actualites/people/2020/11/19/quand-elizabeth-ii-invitee-a-lelysee-impose-le-foie-gras-banni-par-son-fils-BPPGT7MEJZCGNJGE5QGHJQHTSU/"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[aperta] Bonjour Paris (menu di Guillaume Gomez; sommelier dell'Eliseo: Sauternes e Bordeaux premier cru, nessuna annata). Paris Match Belgique [sintesi]."
})

MENU.append({
    "paese": "Francia", "data": "2014-06-05",
    "ospitante": "François Hollande", "ospite": "Barack Obama",
    "occasione": "Cena a margine delle cerimonie dello sbarco in Normandia",
    "luogo": "Ristorante Le Chiberta (Guy Savoy), Parigi",
    "piatti": ["Insalata di astice blu", "Spigola di lenza in scaglie grigliate", "Piatto di formaggi (chiesto all'ultimo da Obama)"],
    "vini": [],
    "fonti": ["https://tasteoffrancemag.com/trending/menus-sold-at-auction-reveal-150-years-of-french-state-banquets/",
              "https://www.poulainlivres.com/uploads/8/8/8/1/8881197/le_figaro_-_quand_les_grands_se_mettent_à_table_demandez_le_menu_.pdf"],
    "tipo_fonte": "asta-collezione", "affidabilita": "media",
    "note": "[aperta] Articolo di Le Figaro (12/4/2024) sulla vendita Marguin e Taste of France: il menu e' tra quelli venduti da Millon. Vini non citati."
})

MENU.append({
    "paese": "Francia", "data": "2017-07-13",
    "ospitante": "Emmanuel e Brigitte Macron", "ospite": "Donald e Melania Trump",
    "occasione": "'Cena tra amici' nella visita del 14 luglio",
    "luogo": "Ristorante Le Jules Verne (Alain Ducasse), Tour Eiffel, Parigi",
    "piatti": ["Terrina di carne in crosta", "Verdure ripiene alla provenzale", "Sogliola dorata con salsa olandese",
               "Filetto di manzo alla Rossini, salsa Périgueux", "Fragoline di bosco", "Soufflé al cioccolato"],
    "vini": [v("Champagne (etichetta non indicata)", None, None, "bollicine", regione="Champagne")],
    "fonti": ["https://www.scattidigusto.it/menu-trump-macron-ducasse-parigi"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[aperta] Scattidigusto.it (menu dato da BFM TV). Altre fonti parlavano di astice blu e caviale (Daily Telegraph, sintesi): menu discordanti. Nessun altro vino."
})

MENU.append({
    "paese": "Francia", "data": "2024-05-07",
    "ospitante": "Emmanuel Macron", "ospite": "Xi Jinping",
    "occasione": "Pranzo nel secondo giorno della visita di Stato (Alti Pirenei)",
    "luogo": "Ristorante L'Étape du berger, Grand Tourmalet",
    "piatti": ["Garbure al maiale nero", "Spalla d'agnello", "Formaggi", "Torta ai mirtilli"],
    "vini": [],
    "fonti": ["https://www.lalibre.be/international/europe/2024/05/08/rencontre-entre-emmanuel-macron-et-xi-jinping-pourquoi-ce-dessert-a-t-il-ete-retire-de-la-carte-dun-dejeuner-officiel-UXLFMGKTLFAMPHCVRO445Q42ZM/"],
    "tipo_fonte": "stampa", "affidabilita": "alta",
    "note": "[aperta] La Libre. Vini non citati. La cena di Stato all'Eliseo del 6/5/2024: nessun menu ne' vini trovati."
})

MENU.append({
    "paese": "Francia", "data": "2023-07-13",
    "ospitante": "Emmanuel e Brigitte Macron", "ospite": "Narendra Modi",
    "occasione": "Cena all'Eliseo (14/7: cena di Stato al Louvre)",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": ["Zucchine e bacche di ribes su letto di hummus", "Carote al cartoccio con cuore di lattuga",
               "Insalate verdi e sorbetto di foglie di ravanello", "Gambi di rabarbaro in camicia con sorbetto di pelargonio"],
    "vini": [],
    "fonti": ["https://www.purepeople.com/diapo/brigitte-et-emmanuel-macron-les-coulisses-d-un-diner-d-etat-au-menu-juge-destabilisant_a511621/1"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[aperta] Pure People cita la rivista Gala; menu vegetariano parziale. Vini non citati. Per la cena di Stato del 14/7/2023 al Louvre non trovati ne' menu ne' vini."
})

MENU.append({
    "paese": "Francia", "data": "2026-06-17",
    "ospitante": "Emmanuel Macron", "ospite": "Donald Trump",
    "occasione": "Cena a margine del G7 di Evian",
    "luogo": "Reggia di Versailles",
    "piatti": ["Asparagi del Val de Loire (con astice e caviale secondo un'altra fonte)",
               "Pollame del Bourbonnais (al tartufo con patate secondo un'altra fonte)",
               "Piatto di formaggi regionali", "Torta al cioccolato", "Aperitivo con maiale nero di Bigorre"],
    "vini": [],
    "fonti": ["https://intendancepalace.com/en/ip-articles/menu-offert-donald-trump-versailles/",
              "https://www.letribunaldunet.fr/politique/menu-diner-trump-macron-versailles-2026.html"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[aperta] Chef Alain Ducasse. Le fonti dicono solo 'vini e champagne pregiati', senza nomi."
})

MENU.append({
    "paese": "Francia", "data": "2021-07-05",
    "ospitante": "Emmanuel Macron", "ospite": "Sergio Mattarella",
    "occasione": "Visita di Stato del presidente della Repubblica italiana",
    "luogo": "Palazzo dell'Eliseo, Parigi",
    "piatti": [],
    "vini": [],
    "fonti": ["https://www.agi.it/politica/news/2021-07-05/mattarella-macron-abbraccio-13155395/",
              "https://www.lapresse.it/esteri/2021/07/04/mattarella-da-macron-si-rafforza-asse-italia-francia/"],
    "tipo_fonte": "stampa", "affidabilita": "bassa",
    "note": "[sintesi] ANSA/AGI/LaPresse parlano di pranzo (o cena) di Stato all'Eliseo; nessun menu ne' vino trovato. "
            "Stesso esito per la visita del 6-7/6/2023 (pranzo privato all'Eliseo, nessun menu)."
})

# ---------------------------------------------------------------- BELGIO
MENU.append({
    "paese": "Belgio", "data": "2018-11-19",
    "ospitante": "Re Filippo e regina Mathilde", "ospite": "Emmanuel Macron",
    "occasione": "Banchetto di Stato (visita di Stato del presidente francese)",
    "luogo": "Castello di Laeken (oltre 150 convitati)",
    "piatti": ["Estratto di pomodoro con gamberetti freschi di Zeebrugge, espuma di gamberetti, erbe fini",
               "Cervo in crosta di pan di zenzero (peperkoek), verdure autunnali, patate Parisienne, tarte tatin di mele, salsa alla birra kriek",
               "Gelato allo speculoos con mousse calda al cioccolato e croccante di caramello",
               "Caffe' e cioccolatini nella serra"],
    "vini": [],
    "fonti": ["https://www.vrt.be/vrtnws/nl/2018/12/12/over-eten-staatsbanket/"],
    "tipo_fonte": "stampa", "affidabilita": "alta",
    "note": "[aperta] VRT. Il menu, secondo la fonte, sarebbe stato scelto dalla regina Mathilde. Nessun vino citato. "
            "Il re sceglie il menu tra quattro proposte dei cuochi di palazzo (Wikipedia, in generale)."
})

MENU.append({
    "paese": "Belgio", "data": "2025-10-20",
    "ospitante": "Re Filippo e regina Mathilde", "ospite": "Sergio Mattarella e la figlia Laura",
    "occasione": "Banchetto di Stato, visita di Stato in Belgio (20-22/10/2025)",
    "luogo": "Castello di Laeken",
    "piatti": [],
    "vini": [],
    "fonti": ["https://nieuws.nl/koningshuis/filip-en-mathilde-dineren-met-italiaanse-president-mattarella",
              "https://www.parismatch.be/actualites/people/2025/10/23/michael-miraglia-invite-au-palais-de-laeken-ce-netait-pas-sur-ma-to-do-list-mais-jai-vecu-un-moment-extraordinaire-HUQ2CG2MSNGYLI6J45OTIRGUTA/"],
    "tipo_fonte": "stampa", "affidabilita": "alta",
    "note": "[aperta] Nessun menu ne' vino pubblicati dalla corte ne' dalla stampa che ho trovato. Invitati belgi di origine italiana (Sandra Kim, ecc.)."
})

# ---------------------------------------------------------------- LUSSEMBURGO
MENU.append({
    "paese": "Lussemburgo", "data": "2025-10-03",
    "ospitante": "Granduca Guillaume e Granduchessa Stéphanie", "ospite": "Emmanuel e Brigitte Macron, Frank-Walter Steinmeier e altri capi di Stato e case reali (130 convitati)",
    "occasione": "Cena di gala per l'intronizzazione del Granduca Guillaume",
    "luogo": "Palazzo granducale, Lussemburgo",
    "piatti": ["Tartare di branzino e scampi al foie gras, mousse avocado-piselli, crema al lime (base della ricetta del matrimonio del 2012)",
               "Tournedos di vitello lussemburghese farcito ai porcini, tarte fine di verdure, jus al tartufo (24 ore a bassa temperatura)",
               "Bavarese mango-frutto della passione su cioccolato fondente belga, cuore fondente, corona dorata, brioche, caffe' moka"],
    "vini": [
        v("Riesling Grevenmacher Groärd", "Bernard-Massard", "2020", "bianco", paese="Lussemburgo", regione="Mosella lussemburghese"),
        v("Château Quintus, Saint-Émilion grand cru", "Domaine Clarence Dillon", "2016", "rosso", regione="Bordeaux (Saint-Émilion)",
          nota="Proprieta' del principe Robert di Lussemburgo, secondo la fonte."),
        v("Riesling vendanges tardives", "Clos des Rochers (Grevenmacher)", "2016", "dolce", paese="Lussemburgo", regione="Mosella lussemburghese"),
    ],
    "fonti": ["https://paperjam.lu/article/trounwiessel-dans-les-coulisses-du-diner-de-gala",
              "https://www.parismatch.be/actualites/people/2025/10/04/voici-le-menu-concocte-pour-le-roi-la-reine-la-princesse-elisabeth-et-les-autres-convives-lors-du-diner-de-gala-de-guillaume-v-de-luxembourg-QSPRP3NBC5FDJGY6HMAR55P5RY/"],
    "tipo_fonte": "stampa", "affidabilita": "alta",
    "note": "[aperta] Paperjam (articolo 'dans les coulisses du dîner de gala'); l'abbinamento vino-piatto non e' indicato. "
            "Paris Match Belgique ha pubblicato il menu (pagina non aperta: errore di rete). "
            "Questo e' il solo menu con vini e annate trovato per Belgio, Lussemburgo e Monaco."
})

MENU.append({
    "paese": "Lussemburgo", "data": "2025-06-10",
    "ospitante": "Granduca Henri e Granduchessa Maria Teresa", "ospite": "Sergio Mattarella e la figlia Laura",
    "occasione": "Cena di gala, prima giornata della visita del presidente italiano",
    "luogo": "Lussemburgo (Palazzo granducale)",
    "piatti": [],
    "vini": [],
    "fonti": ["https://gouvernement.lu/fr/actualites/toutes_actualites/communiques/2025/06-juin/10-visite-president-italie.html",
              "https://www.lapresse.it/politica/2025/06/10/mattarella-in-lussemburgo-il-capo-dello-stato-ricevuto-dai-granduchi-a-palazzo-granducale/"],
    "tipo_fonte": "ufficiale", "affidabilita": "alta",
    "note": "[aperta] Il comunicato del governo cita i discorsi della cena (PDF), nessun menu ne' vino. Presente la coppia ereditaria (Guillaume e Stéphanie)."
})

# ---------------------------------------------------------------- MONACO
MENU.append({
    "paese": "Monaco", "data": "2026-10-02",
    "ospitante": "Principe Alberto II e principessa Charlène", "ospite": "Sergio Mattarella e la figlia Laura",
    "occasione": "Prima visita di Stato di un presidente della Repubblica italiana nel Principato; cena di Stato dopo lo spettacolo all'Opéra con Cecilia Bartoli",
    "luogo": "Palazzo dei Principi, Sala del Trono (circa 80 convitati)",
    "piatti": [],
    "vini": [],
    "fonti": ["https://tg24.sky.it/mondo/2026/10/02/mattarella-monaco",
              "https://www.parismatch.be/actualites/people/2026/10/02/la-famille-princiere-de-monaco-au-complet-pour-accueillir-le-president-italien-la-ressemblance-de-gabriella-avec-la-princesse-charlene-est-frappante-7MJVZC55XZGGJFVUHLAVYFK7QU/"],
    "tipo_fonte": "stampa", "affidabilita": "alta",
    "note": "[aperta] Nessun menu ne' vino in nessuna delle pagine lette (Sky TG24, Paris Match Belgique). "
            "Per Monaco esistono solo cene ricreate dai ristoranti della SBM ('dîners présidentiels': de Gaulle 1960, Chirac 1997) e gala privati, non menu originali del Palazzo."
})


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(MENU, f, ensure_ascii=False, indent=2)
    per_paese = collections.Counter(m["paese"] for m in MENU)
    con_vini = collections.Counter(m["paese"] for m in MENU if m["vini"])
    con_annate = collections.Counter(
        m["paese"] for m in MENU if any(x["annata"] for x in m["vini"]))
    con_piatti = collections.Counter(m["paese"] for m in MENU if m["piatti"])
    print("menu totali:", len(MENU))
    print("per paese:", dict(per_paese))
    print("con piatti:", dict(con_piatti))
    print("con vini:", dict(con_vini))
    print("con annate:", dict(con_annate))
    n_vini = sum(len(m["vini"]) for m in MENU)
    n_ann = sum(1 for m in MENU for x in m["vini"] if x["annata"])
    print("righe vino:", n_vini, "con annata:", n_ann)
    ita = [x for m in MENU for x in m["vini"] if x["paese_vino"] == "Italia"]
    print("vini italiani:", len(ita))


if __name__ == "__main__":
    main()
