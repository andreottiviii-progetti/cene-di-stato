# -*- coding: utf-8 -*-
# Giro 4 Africa, dati 1: banchetti con ospiti africani trovati su stampa olandese (Delpher) e royal-house/sito vini.
def V(vino, cantina, annata, tipo, paese, regione): return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo, "paese_vino": paese, "regione_vino": regione}
MENU = [
 {
  "paese": "Etiopia", "data": "1954-11-04",
  "ospitante": "Haile Selassie I, imperatore d'Etiopia (cena di ricambio)",
  "ospite": "Regina Giuliana e principe Bernardo dei Paesi Bassi, ministri e autorità olandesi",
  "occasione": "Cena imperiale offerta dall'imperatore alla regina durante la sua visita di Stato nei Paesi Bassi (la sera dopo il banchetto di Corte)",
  "luogo": "Hotel des Indes, L'Aia (sala arredata come una stanza del palazzo imperiale di Addis Abeba, 'territorio etiopico per una sera')",
  "piatti": [
   "Consommé double en tasse (consommé doppio in tazza)",
   "Filets de sole Polignac (filetti di sogliola in bianco, salsa al vino bianco con funghi e tartufi)",
   "Carré de veau Orloff (carré di vitello, purea Soubise, tartufi, verdure fini)",
   "Céleris Bordelaise (cuori di sedano brasati in salsa al vino rosso, con midollo)",
   "Soufflé glacé aux avelines (parfait gelato alle nocciole su zoccoli di ghiaccio, con piccola pasticceria)",
   "Corbeille de fruits (cestino di frutta)",
   "Moka, liqueurs (caffè e liquori)"
  ],
  "vini": [
   V("Johannisberger Erntebringer Riesling", None, 1953, "bianco", "Germania", "Rheingau"),
   V("Charmes-Chambertin", None, 1947, "rosso", "Francia", "Borgogna (Côte de Nuits)"),
   V("Taittinger Coronation Réservé Rosé Brut", "Taittinger", None, "spumante", "Francia", "Champagne")
  ],
  "fonti": [
   "http://resolver.kb.nl/resolve?urn=KBNRC01:000041434:mpeg21:a0042:ocr",
   "http://resolver.kb.nl/resolve?urn=MMHCO02:163750141:mpeg21:a00150:ocr",
   "http://resolver.kb.nl/resolve?urn=MMKB19:000625030:mpeg21:a00098:ocr",
   "http://resolver.kb.nl/resolve?urn=ABCDDD:010843688:mpeg21:a0168:ocr"
  ],
  "tipo_fonte": "stampa", "affidabilita": "alta",
  "note": "Quattro giornali olandesi (5-6 novembre 1954, Delpher) riportano lo stesso menù e gli stessi tre vini: ottimo riscontro. Giovedì sera, 4 novembre 1954. L'albergo fu trasformato con 300-400 metri di stoffa per ricreare il palazzo di Addis Abeba; un giornale spiega che mancava il tipico idromele etiope e che si mangiava all'europea. La Corte olandese aveva dato il suo banchetto il giorno prima (già nei dati sotto Paesi Bassi). Tutti i testi letti da OCR di giornale: qualche lettera può essere errata, ma menù e annate coincidono nelle quattro versioni. Un solo dubbio: il Taittinger è scritto 'Coronation Réservé Rosé Brut' senza annata. [aperta]"
 },
 {
  "paese": "Liberia", "data": "1956-10-17",
  "ospitante": "William V. S. Tubman, presidente della Liberia, e signora Tubman (cena di ricambio)",
  "ospite": "Regina Giuliana, principe Bernardo e principessa Beatrice dei Paesi Bassi; ministro-presidente Drees e altre autorità",
  "occasione": "Cena di gala offerta dal presidente liberiano al termine della sua visita di Stato nei Paesi Bassi",
  "luogo": "Residenza del ministro (gezant) di Liberia, Wilhelminalaan 2, Wassenaar (Paesi Bassi)",
  "piatti": [
   "Caviar mallosol sur socle (caviale mallosol)",
   "Consommé de queue de kangourou (consommé di coda di canguro)",
   "Suprême de turbot Bayard (supreme di rombo)",
   "Noisettes de chevreuil grand veneur, pommes Macaire (nocciole di capriolo, patate Macaire)",
   "Joluf rice (riso jollof, piatto dell'Africa occidentale)",
   "Timbale de camembert",
   "Charlotte glacée sultane (charlotte gelata)",
   "Corbeille de fruits (cestino di frutta)"
  ],
  "vini": [
   V("Krug Brut", "Krug", 1947, "spumante", "Francia", "Champagne"),
   V("Schloss Vollrads", "Schloss Vollrads", 1952, "bianco", "Germania", "Rheingau"),
   V("Nuits-Cailles", None, 1929, "rosso", "Francia", "Borgogna (Nuits)"),
   V("Heidsieck Monopole Red Top", "Heidsieck & Co Monopole", None, "spumante", "Francia", "Champagne")
  ],
  "fonti": [
   "http://resolver.kb.nl/resolve?urn=MMRHCE02:163622016:mpeg21:a00067:ocr",
   "http://resolver.kb.nl/resolve?urn=MMRANM03:048406016:mpeg21:a00051:ocr",
   "http://resolver.kb.nl/resolve?urn=MMKB19:000389015:mpeg21:a00029:ocr"
  ],
  "tipo_fonte": "stampa", "affidabilita": "alta",
  "note": "Serata di mercoledì 17 ottobre 1956 (stampa del 17 e 18 ottobre, Delpher). Un giornale del 17 dà il menù in anticipo, due del 18 lo confermano a cena avvenuta, con le annate (Krug 1947). Il menù-cartoncino aveva la copertina bianca con lo stemma della Liberia in oro. 'Nuits-Cailles 1929' è scritto così in tutti e tre i testi: probabilmente 'Nuits Les Cailles' (premier cru di Nuits-Saint-Georges), ma non è certo. Il banchetto della Corte olandese per Tubman (15/10/1956) è già nei dati sotto Paesi Bassi. [aperta]"
 },
 {
  "paese": "Costa d'Avorio", "data": "1970-06-03",
  "ospitante": "Félix Houphouët-Boigny, presidente della Costa d'Avorio (contro-cena, 'contra-diner')",
  "ospite": "Regina Giuliana e principe Bernardo dei Paesi Bassi; 90 invitati",
  "occasione": "Cena di ricambio del presidente ivoriano durante la sua visita di Stato nei Paesi Bassi (2-4 giugno 1970)",
  "luogo": "Sala degli Specchi (spiegelzaal), Amstel Hotel, Amsterdam; frutta e fiori fatti arrivare in aereo dalla Costa d'Avorio",
  "piatti": [
   "Avocat Ivoire (insalata di frutta con avocado, fondi di carciofo e cuori di palma)",
   "Tassette Asperge (consommé di asparagi; secondo il giornale l'unico piatto olandese)",
   "Pesce 'San Pedro' con scampi (piatto che prende il nome dal porto ivoriano di San Pedro; il testo OCR è incompleto)",
   "Pintade rôtie forestière (faraona arrosto alla boscaiola con champignon; la faraona è molto allevata in Costa d'Avorio)",
   "Ananas Grand-Bassam (gelato all'ananas ivoriano con frutta tipica come la papaia)",
   "Caffè, cognac, liquori"
  ],
  "vini": [
   V("Château du Nozet (Pouilly-Fumé)", "Château du Nozet", 1967, "bianco", "Francia", "Loira (Pouilly-sur-Loire)"),
   V("Pouilly-Fumé", None, None, "bianco", "Francia", "Loira"),
   V("Château Montrose", "Montrose", 1962, "rosso", "Francia", "Bordeaux (Saint-Estèphe)"),
   V("Secondo vino rosso (nome troncato dall'OCR: 'St...')", None, None, "rosso", "Francia", None),
   V("Pol Roger (champagne)", "Pol Roger", 1961, "spumante", "Francia", "Champagne")
  ],
  "fonti": [
   "http://resolver.kb.nl/resolve?urn=KBNRC01:000033220:mpeg21:a0034:ocr"
  ],
  "tipo_fonte": "stampa", "affidabilita": "media",
  "note": "Articolo di NRC del 5 giugno 1970 (Delpher), 'Onder de keizerskroon de vruchten van de Ivoorkust'. Il testo OCR è mutilato in più punti (colonne tagliate): il nome del secondo rosso è perso ('St...'), l'annata del Pol Roger è letta come 1961 ma il testo è sporco, il piatto di pesce 'San Pedro' è incompleto. 'Château du Nozet MC 1967' potrebbe essere un errore di lettura di 'Château du Nozet, Pouilly-Fumé 1967'. Il giornale aggiunge che il menù del giorno prima (cena della Corte al Palazzo sul Dam, nella Krijgsraadzaal) aveva cocktail, sogliola, agnello, ecc.: quella è già coperta sotto Paesi Bassi o da cercare. [aperta]"
 },
 {
  "paese": "Regno Unito", "data": "2010-03-03",
  "ospitante": "Regina Elisabetta II",
  "ospite": "Jacob Zuma, presidente del Sudafrica (visita di Stato 2-5 marzo 2010)",
  "occasione": "Banchetto di Stato per il presidente sudafricano",
  "luogo": "Buckingham Palace, Londra",
  "piatti": [
   "Pavé de saumon Glamis (salmone)",
   "Noisettes d'agneau Narbonnaise; courgettes jaunes et vertes sautées; pommes forestière; salade (nocciole di agnello alla narbonese, zucchine, patate, insalata)",
   "Sablé aux pommes de Sandringham (frolla con mele di Sandringham)",
   "Fruits de dessert"
  ],
  "vini": [
   V("Pol Roger White Label Brut Réserve NV", "Pol Roger", None, "spumante", "Francia", "Champagne"),
   V("Puligny-Montrachet 1er Cru Les Referts", "Louis Jadot", 2002, "bianco", "Francia", "Borgogna (Côte de Beaune)"),
   V("Château Lynch-Bages", "Lynch-Bages", 1986, "rosso", "Francia", "Bordeaux (Pauillac)"),
   V("Louis Roederer Carte Blanche Demi-Sec", "Louis Roederer", None, "spumante", "Francia", "Champagne"),
   V("Royal Vintage Port", None, 1963, "fortificato", "Portogallo", "Douro")
  ],
  "fonti": [
   "https://schiller-wine.blogspot.com/2010/03/queen-elizabeth-ii-gives-state-banquet.html"
  ],
  "tipo_fonte": "blog", "affidabilita": "media",
  "note": "Menù e vini letti sul blog di Dirk Würtz (Schiller Wine, 4 marzo 2010) che li riporta dal cartoncino ufficiale. Non c'è nessun vino sudafricano (come già notato dalla stampa del vino). Il Royal Vintage Port 1963 è quello messo da parte per la nascita del principe Edoardo. Cena del Regno Unito con ospite africano: aggiunta perché mancava (nei dati c'è solo il banchetto Ramaphosa 2022). [aperta]"
 },
 {
  "paese": "Regno Unito", "data": "2026-03-18",
  "ospitante": "Re Carlo III",
  "ospite": "Bola Tinubu, presidente della Nigeria, e signora Oluremi Tinubu (visita di Stato)",
  "occasione": "Banchetto di Stato durante il Ramadan: menù senza carne, aperitivo analcolico",
  "luogo": "St George's Hall, Castello di Windsor",
  "piatti": [
   "Soft-boiled quail egg tartlet with watercress and kale and a basil sabayon (tartelletta di uovo di quaglia con crescione, cavolo riccio e zabaione al basilico)",
   "Fillet of turbot, lobster mousse wrapped in spinach, beurre blanc sauce; sprouting broccoli with hollandaise sauce, fricassée of peas and broad beans, Jersey Royal potatoes (filetto di rombo con mousse di aragosta in spinaci, burro bianco; broccoli, piselli e fave, patate Jersey Royal)",
   "Iced blackcurrant soufflé with red fruit coulis (soufflé gelato al ribes nero con coulis di frutti rossi)"
  ],
  "vini": [
   V("Sugrue South Downs Cuvée Boz Blanc de Blancs", "Sugrue South Downs", 2020, "spumante", "Regno Unito", "Sussex"),
   V("Bâtard-Montrachet Grand Cru Vieilles Vignes", "Domaine Vincent & François Jouard", 2022, "bianco", "Francia", "Borgogna (Côte de Beaune)"),
   V("Château Pichon Longueville Comtesse de Lalande", "Pichon Comtesse de Lalande", 2000, "rosso", "Francia", "Bordeaux (Pauillac)"),
   V("Louis Roederer Brut Vintage", "Louis Roederer", 2000, "spumante", "Francia", "Champagne"),
   V("Dow's Vintage Port", "Dow's", 1983, "fortificato", "Portogallo", "Douro"),
   V("Bowmore Queen's Cask (whisky)", "Bowmore", 1980, "altro", "Regno Unito", "Islay"),
   V("Crimson Bloom (cocktail analcolico di zobo, rosa inglese, sciroppo di ibisco e zenzero)", None, None, "analcolico", "Nigeria / Regno Unito", None)
  ],
  "fonti": [
   "https://www.hellomagazine.com/royalty/890356/the-royal-first-at-the-state-banquet/",
   "https://www.royal.uk/news-and-activity/2026-03-18/state-visit-by-the-president-and-first-lady-of-nigeria",
   "https://www.tvcnews.tv/e-kaabo-se-daadaa-ni-king-charles-greets-tinubu-others-in-yoruba"
  ],
  "tipo_fonte": "stampa", "affidabilita": "alta",
  "note": "Menù e vini letti su Hello! (elenco dei vini non abbinato alle portate). TVC News conferma lo zobo e il menù senza carne, e che il pranzo prima del banchetto fu saltato per il digiuno. La pagina ufficiale royal.uk (letta) non riporta il menù. Il giornale cita 'Roederer Brut Vintage 2000': preso così. Cena del Regno Unito con ospite africano, già segnalata dal giro 3 ma non inserita. [aperta]"
 },
]
