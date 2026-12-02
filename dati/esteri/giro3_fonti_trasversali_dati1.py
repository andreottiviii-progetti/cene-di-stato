# -*- coding: utf-8 -*-
"""Giro 3, sigla fonti_trasversali, lotto 1: Commons, royal-menus.com, menustory, Millon/stampa, ecc.
Ogni voce e' stata letta su una pagina aperta (vedi campo note)."""

RM = "royal-menus.com (collezione privata di menu di corte, J. Smith; diritti riservati: qui solo i dati)"


def v(vino, cantina=None, annata=None, tipo="altro", paese_vino=None, regione=None):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
            "paese_vino": paese_vino, "regione_vino": regione}


MENU = []

# ---------------------------------------------------------------- WIKIMEDIA COMMONS (Taiwan, Nauru)
MENU.append({
    "paese": "Nauru", "data": "2019-03-25",
    "ospitante": "Presidente della Repubblica di Nauru Baron Waqa",
    "ospite": "Presidente di Taiwan (Repubblica di Cina) Tsai Ing-wen",
    "occasione": "Banchetto di Stato durante la visita 'Oceans of Democracy' (Nauru)",
    "luogo": "Nauru (Yaren)",
    "piatti": [
        "Bread and Dips: Grissini Sticks / Focaccia Bread / Baguette (Pane e salse: grissini, focaccia, baguette)",
        "Seafood Variations: Lobster (Crab) / Sea Cucumber (Variazioni di mare: aragosta o granchio, cetriolo di mare)",
        "Asian Duck Salad: Twice cooked Duck / Julienne Stir-Fry Vegetables / Asian Dressing (Insalata asiatica di anatra cotta due volte)",
        "Local Reef Red Snapper Bouillabaisse (Bouillabaisse di pesce rosso locale della barriera)",
        "Beef, Lamb or Chicken / Ratatouille Vegetables / Potato Gratin / Jus, oppure Vegetarian Curry Platter (Manzo, agnello o pollo con ratatouille e gratin; in alternativa piatto vegetariano al curry)",
        "Mango Yogurt Gateaux / Petit Fours / Marshmallows (Dolce al mango e yogurt, pasticcini, marshmallow; ultima riga in parte coperta dal tovagliolo)",
    ],
    "vini": [],
    "fonti": ["https://commons.wikimedia.org/wiki/File:Menu_of_the_state_banquet_in_Naoero_2019-03-25.jpg"],
    "tipo_fonte": "archivio", "affidabilita": "alta",
    "note": "[aperta] Foto del cartoncino, Flickr dell'Ufficio del Presidente di Taiwan (CC BY 2.0), letta dall'immagine. Nessuna bevanda stampata sul cartoncino visibile (sul tavolo bottiglia d'acqua e bicchieri). L'ultima riga dei dolci e' semicoperta: lettura incerta.",
})

MENU.append({
    "paese": "Taiwan", "data": "1994-06-03",
    "ospitante": "Presidente della Repubblica di Cina Lee Teng-hui e signora",
    "ospite": "Presidente del Niger Mahamane Ousmane e signora",
    "occasione": "Cena ufficiale (Dîner officiel) per la visita del presidente del Niger",
    "luogo": "Taipei",
    "piatti": [
        "Hors-d'Oeuvre / 五福拼盤 (antipasto misto 'cinque fortune')",
        "Langouste sautée / 上湯焗龍蝦 (aragosta saltata in brodo)",
        "Ragoût d'ailerons de requin / 紅燒大排翅 (stufato di pinne di squalo)",
        "Raviolis des fruits de mer à la vapeur / 海皇金冠餃 (ravioli di mare al vapore)",
        "Haliotide à la sauce d'huître / 蠔油鮑魚 (abalone in salsa di ostriche)",
        "Sauté d'agneau au poivre noir / 黑椒羊排 (agnello saltato al pepe nero)",
        "Champignons sautés avec pousses des feuilles de haricot / 冬菇豆苗 (funghi e germogli)",
        "Suprême de poisson aigre-doux / 糖醋石斑 (pesce in agrodolce)",
        "Desserts / 美點雙輝 (dolci)",
        "Fruits de saison / 寶島鮮果 (frutta di stagione)",
    ],
    "vini": [
        v("Vin Hwa-Diao (花雕酒, vino di riso Hua Diao)", None, None, "altro", "Taiwan", None),
        v("Jus (succo di frutta)", None, None, "altro", None, None),
        v("Thé (tè) ou Café", None, None, "altro", None, None),
    ],
    "fonti": ["https://commons.wikimedia.org/wiki/File:中華民國國宴菜單（1994年尼日）.jpg",
              "https://zh.wikipedia.org/wiki/国宴"],
    "tipo_fonte": "collezione/asta", "affidabilita": "alta",
    "note": "[aperta] Foto del cartoncino (utente Tp0910, CC BY-SA 4.0), letta dall'immagine: testo cinese e francese a fronte. Data stampata: 3 giugno 1994 (anno 83 della Repubblica). Bevanda unica: vino di riso Hua Diao, senza produttore.",
})

MENU.append({
    "paese": "Taiwan", "data": "2024-05-20",
    "ospitante": "Presidente Lai Ching-te (cerimonia di insediamento)",
    "ospite": "Ospiti dell'insediamento (capi di Stato e delegazioni estere, autorita')",
    "occasione": "Banchetto di Stato per l'insediamento del 16o presidente e vicepresidente (prima volta a Tainan, tema 'Taste of Tainan, taste of Taiwan' / 好料大員,有料臺灣)",
    "luogo": "Formosa Yacht Hotel (福爾摩沙遊艇酒店), Tainan",
    "piatti": [
        "Verdure di stagione con salse delle cinque culture (pomodoro cuore di bue, bulbo di giglio, asparago bianco, zucchina, funghi, germogli di chayote e bambu)",
        "Delizie delle cinque culture: rotolo di patata dolce e kumquat di Wanli, torta di riso all'artemisia, pollo ubriaco, cinavu, gamberi agropiccanti",
        "Brasati in stile Chaozhou e taiwanese: oca, tofu, arachidi, rapa, mais baby",
        "Zuppa di pollo con germogli di bambu e ravanello secco",
        "Pesce pinna gialla biologico con salsa di tana, felce e piselli",
        "Costoletta di maiale con salsa di prugne",
        "Gamberi saltati su riso (gamberi velvet, riso Tainung 71)",
        "Gelato croccante al mango (NINAO); marmellata 'Sweet Golden'; cioccolatini al sesamo e osmanto; mela d'acqua, melone Aurora, mango Irwin, ananas",
    ],
    "vini": [
        v("Finest Premium Tea (Yun Fun)", None, None, "altro", "Taiwan", None),
        v("Caffe' Dongshan di Tainan", None, None, "altro", "Taiwan", "Tainan"),
        v("Bubble milk tea (Tea & Magic Hand)", None, None, "altro", "Taiwan", None),
    ],
    "fonti": ["https://english.president.gov.tw/Page/655", "https://newtalk.tw/news/view/2024-05-03/918435",
              "https://www.taipeitimes.com/News/taiwan/archives/2024/05/18/2003818044"],
    "tipo_fonte": "ufficiale", "affidabilita": "alta",
    "note": "[aperta] Menu dall'Ufficio del Presidente (pagina inglese) e da Newtalk (otto portate in cinese: 永續啟航, 在地紮根, 南國醬滷, 客韻陳厚, 原味純粹, 老菜彌新, 百年飄香, 國際之光). Nessun vino ne' superalcolico nelle pagine lette. Una ricerca web riassumeva anche whisky taiwanese, kaoliang di Kinmen e Matsu e un 'vino rosso leggero': NON verificato su pagina aperta, quindi non incluso. La data della cerimonia e' il 20 maggio 2024; la pagina inglese non scrive la data del banchetto.",
})

# ---------------------------------------------------------------- FRANCIA 1896 (menustory)
MENU.append({
    "paese": "Francia", "data": "1896-10-06",
    "ospitante": "Felix Faure, Presidente della Repubblica",
    "ospite": "Nicola II, imperatore di Russia, e imperatrice Alessandra Feodorovna",
    "occasione": "Pranzo di gala per la visita dello zar a Parigi",
    "luogo": "Palazzo dell'Eliseo (grande salle des Fetes), Parigi",
    "piatti": [
        "Huitres de Marennes", "Consomme aux Nids de Salanganes", "Creme de Volaille",
        "Carpes de la Creuse glacees sauce Francaise", "Selle de Faon aux graines de pins",
        "Supremes de Poulardes aux Truffes du Perigord", "Terrines de Homard Toulonnaise",
        "Barquettes d'Ortolans des Landes", "Oranges de Nice granitees", "Citrons de Provence glaces",
        "Faisans flanques de Perdreaux rotis sur Croustades", "Truffes au Champagne",
        "Foie gras a la Parisienne", "Salade Francillon", "Aubergines farcies Fermiere",
        "Coeurs d'Artichauts a la Creole", "Abricots et Reine-Claude Montmorency", "Glaces aux Avelines",
        "Gaufres Conde", "Desserts",
    ],
    "vini": [
        v("Xeres Goutte d'Or", None, None, "liquore", "Spagna", "Jerez"),
        v("Chateau Lagrange (en carafes)", "Chateau Lagrange", None, "rosso", "Francia", "Bordeaux (Saint-Julien)"),
        v("Sauternes (en carafes)", None, None, "dolce", "Francia", "Bordeaux (Sauternes)"),
        v("Champagne rose (en carafes)", None, None, "champagne", "Francia", "Champagne"),
        v("Chateau Yquem", "Chateau d'Yquem", 1876, "dolce", "Francia", "Bordeaux (Sauternes)"),
        v("Chateau Laffitte", "Chateau Lafite", 1875, "rosso", "Francia", "Bordeaux (Pauillac)"),
        v("Clos Vougeot", None, 1874, "rosso", "Francia", "Borgogna (Vougeot)"),
        v("Roederer frappe", "Louis Roederer", None, "champagne", "Francia", "Champagne"),
    ],
    "fonti": ["https://www.menustory.com/felix_faure_diner_6_octobre_1896.html"],
    "tipo_fonte": "archivio", "affidabilita": "alta",
    "note": "[aperta] Trascrizione di menustory.com (Yves Francoise) del menu inciso da Devambez su composizione di G. Clairin; la pagina rimanda al Temps dell'8/10/1896 su Gallica. Accenti tolti nella trascrizione qui. Menu con vini e annate completo: il piu' ricco trovato prima del 1950.",
})

# ---------------------------------------------------------------- RUSSIA (royal-menus, TMORA)
MENU.append({
    "paese": "Russia", "data": "1896-05-23",
    "ospitante": "Nicola II e imperatrice Alessandra Feodorovna (incoronazione)",
    "ospite": "Corte, diplomatici e delegazioni estere",
    "occasione": "Pranzo di gala dopo l'incoronazione di Nicola II (nota: un'altra fonte lo data 25 maggio)",
    "luogo": "Sala di Alessandro, Grande Palazzo del Cremlino, Mosca",
    "piatti": [
        "Bouillon Lucullus (brodo di pollo e tartufo con quenelle)",
        "Pirozhki assortiti",
        "Gelinotte fredda alla Suvorov (con foie gras e tartufi)",
        "Pollastri arrosto allo spiedo",
        "Insalata",
        "Asparagi interi in salsa olandese",
        "Gelati",
        "Dessert",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/tsar-coronation-nicholasii-menu-23may1896"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Menu illustrato dal barone Ernst Liphart. La pagina non elenca vini. Data 23 maggio sulla pagina; la stessa collezione ha un'altra pagina ('tsar-nicholasii-coronation-25may1896-kremlin', non aperta) con 25 maggio: possibile doppio pasto o errore di data.",
})

MENU.append({
    "paese": "Russia", "data": "1913-05-25",
    "ospitante": "Nicola II e famiglia imperiale (tricentenario dei Romanov)",
    "ospite": "Circa 700 dignitari",
    "occasione": "Pranzo di gala per il tricentenario della dinastia Romanov",
    "luogo": "Grande Palazzo del Cremlino, Mosca",
    "piatti": [
        "Zuppa di tartaruga; crema di pollo e asparagi",
        "Pirozhki",
        "Storione imperiale (starlet imperial)",
        "Sella di capriolo con contorno",
        "Pollastro con tartufi",
        "Victoria Punch (sorbetto al punch)",
        "Anatre e polastre fritte",
        "Insalata di cetrioli",
        "Asparagi con salsa",
        "Pesche Cardinal",
        "Gelato alla parigina",
        "Dessert",
    ],
    "vini": [v("Victoria Punch (sorbetto al punch)", None, None, "altro", None, None)],
    "fonti": ["https://tmora.org/online-exhibitions/dinner-with-the-tsars-russian-imperial-porcelain/nicholas-ii-1894-1917/house-of-romanov-tercenenary-dinner-menu/"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] Museum of Russian Art (Minneapolis), immagine dalla Raymond F. Piper Collection. Didascalia con 5 maggio, testo con 25 maggio. Nessun vino stampato.",
})

MENU.append({
    "paese": "Russia", "data": "1914-07-22",
    "ospitante": "Nicola II, imperatore di Russia",
    "ospite": "Raymond Poincare, presidente della Repubblica francese",
    "occasione": "Colazione formale durante la visita di Poincare in Russia (9 luglio nel calendario giuliano), pochi giorni prima della guerra",
    "luogo": "Palazzo di Peterhof",
    "piatti": [
        "Potage Creme Dubarry (crema di cavolfiore)",
        "Petits pates e pirozhki",
        "Esturgeon paravoie a la Russe (storione freddo)",
        "Piece de boeuf froid en daube flamande",
        "Rot: petits poulets a la polonaise",
        "Salade",
        "Timbale de fruits parisienne (babà al rum)",
        "Dessert",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/copy-of-tsars-10/maria-fyodorovna"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino stampato (la birra trappista e' solo ingrediente dello stufato).",
})

MENU.append({
    "paese": "Russia", "data": "1911-09-15",
    "ospitante": "Nicola II e imperatrice Alessandra",
    "ospite": "Corte imperiale (la sera dopo l'attentato a Stolypin)",
    "occasione": "Cena di corte a Kiev (2 settembre giuliano)",
    "luogo": "Palazzo Mariinskij, Kiev",
    "piatti": [
        "Potage Pierre le Grand", "Potage Princesse", "Petits pates", "Truite Taymene Italienne",
        "Selle de Chevreuil Grand Veneur", "Filets de Canetons Bigarrade Belle-vue",
        "Salade demi deuil sauce Orange", "Punch a la Romaine", "Rot: Dindonneaux et Gelinottes, Salade",
        "Petits pois, fonds d'artichauts", "Duchesse a la Regence", "Glaces Parisienne", "Dessert",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/tsars-8/maria-fyodorovna"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Non e' un banchetto di Stato con ospiti stranieri ma una cena di corte durante il viaggio dello zar. Nessun vino stampato; lo champagne e' solo nel sorbetto Punch a la Romaine.",
})

# ---------------------------------------------------------------- AUSTRIA-UNGHERIA
MENU.append({
    "paese": "Austria-Ungheria", "data": "1896-08-27",
    "ospitante": "Francesco Giuseppe I e imperatrice Elisabetta (Sissi)",
    "ospite": "Nicola II e imperatrice Alessandra Feodorovna di Russia",
    "occasione": "Pranzo di gala per la prima visita di Stato del nuovo zar a Vienna",
    "luogo": "Hofburg, Sala delle Cerimonie, Vienna",
    "piatti": [
        "Potage Montorgeuil", "Bouchees a l'Empereur", "Truites des Alpes, sauce ravigote",
        "Piece de boeuf et filet de boeuf (Tafelspitz e filetto arrosto)",
        "Supreme de perdreaux a la Reine", "Turban de jambon a la Lamoy", "Sorbet",
        "Poulardes de Graz roties, salade, compote", "Celeris de France", "Bombe Francillon",
        "Fromage", "Glaces aux griottes et au cafe", "Dessert",
    ],
    "vini": [v("Champagne (marca e annata non indicate)", None, None, "champagne", "Francia", "Champagne")],
    "fonti": ["https://www.royal-menus.com/franzjoseph1896-tsarnicholasii-visit"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Il menu stampato non ha vini; il racconto della pagina dice che i calici di champagne furono riempiti dopo la quarta portata per i brindisi. Marca e annata non note.",
})

MENU.append({
    "paese": "Austria-Ungheria", "data": "1891-11-19",
    "ospitante": "Francesco Giuseppe I",
    "ospite": "Re Alberto e regina Carola di Sassonia (con i fidanzati principe Federico Augusto e arciduchessa Luisa di Toscana)",
    "occasione": "Pranzo di Stato per i reali di Sassonia, lo stesso giorno della rinuncia al trono dell'arciduchessa Luisa; circa 173 invitati",
    "luogo": "Hofburg, Vienna",
    "piatti": [
        "Huitres d'Ostende", "Potage a la Wynnstay", "Croustades a la Victoria", "Darnes de saumon, sauce ravigote",
        "Piece et filet de boeuf", "Supreme de poulardes a la George IV", "Chaud-froid de mauviettes", "Sorbet",
        "Faisans roties, salade, compote", "Fonds d'artichauts aux petits pois", "Creme aux ananas a la Mazarin",
        "Fromages", "Glaces aux fraises et au cafe blanc", "Dessert",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/franz-joseph-i-menu-1891"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Il contenuto letto era troncato: i vini potrebbero stare nella parte non letta.",
})

MENU.append({
    "paese": "Austria-Ungheria", "data": "1887-02-16",
    "ospitante": "Principe ereditario Rodolfo e principessa Stefania",
    "ospite": "Principe Komatsu Akihito del Giappone",
    "occasione": "Cena 'leggera' prima del ballo al palazzo Pallavicini, durante la visita del principe giapponese a Vienna",
    "luogo": "Vienna (sede non indicata)",
    "piatti": [
        "Huitres et Citrons", "Potage Creme de Homards", "Pate de gibier en croute",
        "Gigot de Mouton a la Dubouzet", "Puree de Dinde a la Talleyrand",
        "Gelinottes roties, salade et compote", "Formaggio Hagenberg", "Glaces Creme de Chocolat",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/crown-prince-rudolf-komatsu"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Banchetto di un principe ereditario per un principe straniero, non di un capo di Stato. Nessun vino stampato.",
})

# ---------------------------------------------------------------- EGITTO
MENU.append({
    "paese": "Egitto", "data": "1896-02-12",
    "ospitante": "Khedive Abbas II",
    "ospite": "Corpo diplomatico del Cairo (probabile, non nominato)",
    "occasione": "Ballo e buffet di palazzo, forse legato all'apertura dell'Assemblea legislativa generale",
    "luogo": "Palazzo Abdine, Il Cairo",
    "piatti": [
        "Consomme de volaille en tasse", "Filets d'ombrine en belle-vue", "Galantine de chapons de Styrie",
        "Cotelettes d'agneau a la muscovite", "Pates froids de becassines", "Supreme de poulardes a la Beauharnais",
        "Filet de boeuf a la parisienne", "Medaillons de foie gras de Strasbourg", "Langues a la moderne",
        "Chaufroix de becasses Lucullus", "Faisans Brillat-Savarin", "Coqs de bruyere rotis",
        "Dindonneaux truffes", "Asperges en branches", "Salade a la russe", "Bavarois a la Montmorency",
        "Savarin aux fruits",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/khedive-egypt-buffet-menu-1896"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Didascalie delle foto dicono 'circa 1898': data 12 febbraio 1896 dal testo della pagina, discordanza da tenere presente. Buffet di ballo, non pranzo di Stato.",
})

# ---------------------------------------------------------------- GERMANIA / PRUSSIA
MENU.append({
    "paese": "Germania", "data": "1890-02",
    "ospitante": "Principe Otto von Bismarck, cancelliere",
    "ospite": "Kaiser Guglielmo II",
    "occasione": "Cena e serata musicale per l'imperatore, con deputati del Parlamento",
    "luogo": "Cancelleria del Reich, Berlino",
    "piatti": [
        "Huitres Withestables (ostriche di Whitstable)", "Potage a la Renaissance", "Turbot a la Hollandaise sce Venitienne",
        "Filet de boeuf aux legumes", "Poulets a l'anglaise", "Cimier de chevreuil rotis", "Salade", "Compote",
        "Choux fleurs a la Polonaise", "Bombe a la Louis Philippe", "Dessert",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/royal-menus-bismark"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Cena del cancelliere, non della corte. Nessun vino stampato; il racconto dice solo che il Kaiser 'brindo' piu' volte con il cancelliere.",
})

MENU.append({
    "paese": "Polonia", "data": "1916-10-29",
    "ospitante": "Governatore generale tedesco di Varsavia Hans von Beseler (probabile)",
    "ospite": "Re Ludovico III di Baviera",
    "occasione": "Visita ufficiale a Varsavia sotto occupazione tedesca; cartoncino 'Kgl. Tafel'",
    "luogo": "Palazzo del Belvedere, Varsavia",
    "piatti": [
        "Suppe", "Schwarzreiter mit Eier (salmerino affumicato del Konigssee su uova strapazzate)",
        "Gansleberpastete", "Ochsenfilet mit Spargelsalat", "Brokkoli",
        "Schokoladpudding mit Weichseln", "Obst", "Kaffee",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/ludwigiii-bavaria-1913-warsaw-visit-belvederepalace"],
    "tipo_fonte": "collezione/asta", "affidabilita": "bassa",
    "note": "[aperta] " + RM + ". Data dedotta (arrivo del re il 28/10/1916, seconda giornata). Ospite non scritto sul cartoncino. Nessun vino.",
})

# ---------------------------------------------------------------- REGNO UNITO (royal-menus + menustory)
MENU.append({
    "paese": "Regno Unito", "data": "1874-05-14",
    "ospitante": "Regina Vittoria",
    "ospite": "Zar Alessandro II di Russia (con la figlia, duchessa di Edimburgo)",
    "occasione": "Banchetto di Stato durante una visita 'di famiglia'",
    "luogo": "St George's Hall, Castello di Windsor",
    "piatti": [
        "Potage au Printanier", "Potage a la Tortue", "Les Turbots, sauce Homard", "Les Filets de Merlans frits",
        "Les Croquettes a la D'Artois", "Les Escalopes de Ris de Veau panees", "Les Filets de Canetons, pointes d'Asperges",
        "Les Poulets a la Financiere", "Cailles bardees", "Les Poulardes au Cresson", "Les petits Pois a l'Anglaise",
        "Les Couglauffes aux Raisins, sauce Abricot", "Les Gelees de Marasquin, aux Fraises",
        "Les Choux a la Creme, au Caramel", "Roast Beef, Roast Mutton, Roast Venison",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/copy-of-royal-menus-coronation-ni"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessuna lista vini; sherry, vino bianco e Madeira compaiono solo come ingredienti.",
})

MENU.append({
    "paese": "Regno Unito", "data": "1902-08-20",
    "ospitante": "Re Edoardo VII e regina Alessandra",
    "ospite": "Scia di Persia Mozaffar al-Din",
    "occasione": "Colazione in onore dello Scia sullo yacht reale",
    "luogo": "Yacht reale Victoria and Albert, Portsmouth",
    "piatti": [
        "Bisque d'Ecrevisses", "Mayonnaise de Poisson", "Cotelettes d'agneau aux Concombres", "Poulets a l'Estragon",
        "Grouse rotties", "Dressed Crabs", "Viandes froides a la Gelee (senza maiale per gli ospiti musulmani)",
        "Salade de tomates", "Puree de choufleurs, gratinee", "Pains de riz a la Cintra", "Compote de Reine Claude",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/edwardvii-royalyacht-luncheon-1902-shah-persia"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino stampato. Compare l'attenzione religiosa: niente prodotti di maiale nel freddo.",
})

MENU.append({
    "paese": "Regno Unito", "data": "1903-11-12",
    "ospitante": "Re Edoardo VII (cena di compleanno)",
    "ospite": "Kaiser Guglielmo II",
    "occasione": "Cena a Sandringham per il compleanno del re, durante la visita del Kaiser",
    "luogo": "Sandringham",
    "piatti": [
        "Consomme Printanier a la d'Orleans", "Potage a la Mousquetaire", "Mousse de Merlans a la Dieppoise",
        "Cailles a la Diane", "Selle de Pre Sale a la Duchesse", "Jambon Poele au Champagne",
        "Poulets Rotis a la Casserole", "Sarcelles, Sauce Porto a l'Orange", "Asperges Vertes, Sauce Mousseline",
        "Timbales a l'Espagnole", "Canapes de Laitances a l'Indienne", "Brouettes Garnies de Glaces",
        "Petites Fauchonettes",
    ],
    "vini": [],
    "fonti": ["https://www.menustory.com/angleterre_menus-receptions-officielles-et-autres.html"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] Trascrizione di menustory.com (didascalia: 12 novembre 1903, cena di compleanno di Edoardo VII per il Kaiser). Nessun vino trascritto.",
})

MENU.append({
    "paese": "Regno Unito", "data": "1908-05-27",
    "ospitante": "Sir Edward Grey, ministro degli Esteri",
    "ospite": "Armand Fallieres, presidente della Repubblica francese (39 invitati)",
    "occasione": "Cena al Foreign Office durante la visita di Stato di Fallieres a Londra",
    "luogo": "Foreign Office, Londra",
    "piatti": [
        "Melon", "Tortue Claire", "Troncons de Saumon froids a la Fernay", "Blanchailles",
        "Cotelettes de Volaille Cavour", "Cailles froides a la Demidoff", "Selle d'Agneau",
        "Sorbets au Champagne", "Canard Rouennaise a la Broche", "Salade", "Asperges, Sauce Mousseuse",
        "Peches a la Sultane", "Canapes au Camembert",
    ],
    "vini": [],
    "fonti": ["https://www.menustory.com/angleterre_menus-receptions-officielles-et-autres.html"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] Trascrizione di menustory.com; nessun vino trascritto. Cena del ministro, non del re, ma nel quadro della visita di Stato.",
})

MENU.append({
    "paese": "Regno Unito", "data": "1913-11-20",
    "ospitante": "Re Giorgio V (e regina Maria)",
    "ospite": "Arciduca Francesco Ferdinando e duchessa di Hohenberg",
    "occasione": "Ultima sera di cinque giorni di caccia e pranzi a Windsor (data dedotta)",
    "luogo": "Castello di Windsor",
    "piatti": [
        "Consomme Grimaldi", "Filets de Sole Dauphine", "Supreme de Volaille des Gourmets",
        "Cuissot de Chevreuil de Balmoral a la Creme", "Piece de Boeuf a la Windsor", "Chapons a la Broche",
        "Perdreaux de Sandringham rotis", "Petits Pois au Beurre", "Souffles Valtesse",
        "Gateau Napolitain garni de Glace Vanillee", "Cremes frites au fromage", "Parfait de Foie Gras",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/gerogev-1913-windsorcastle-archdukefranzferdinand"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino stampato; porto e Madeira solo come ingredienti.",
})

MENU.append({
    "paese": "Regno Unito", "data": "1897-07-31",
    "ospitante": "Regina Vittoria (cifra VRI sul cartoncino; la regina era a Wight)",
    "ospite": "Re Chulalongkorn del Siam",
    "occasione": "'The Royal Dinner' durante il grande viaggio del re del Siam in Europa (data dedotta)",
    "luogo": "Buckingham Palace, Londra",
    "piatti": [
        "Queues de Boeuf (consomme)", "Puree de Chouxfleurs", "Escalopes de Turbot, Sauce au vin",
        "Filets de Soles, Sauce Tartare", "Vol au vent a la Financiere", "Medallions a la Metropole",
        "Boeuf a la Mode", "Selle de Mouton rotie", "Cailles bardees", "Epinards", "Croutes au Jambon",
        "Pouding a l'Orange", "Mousse Kediviale",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/king-of-siam-1897-grand-tour-of-europe"],
    "tipo_fonte": "collezione/asta", "affidabilita": "bassa",
    "note": "[aperta] " + RM + ". Data dedotta dalla pagina (il giorno prima della visita a Harrow). Nessun vino.",
})

# ---------------------------------------------------------------- SIAM / THAILANDIA
MENU.append({
    "paese": "Thailandia", "data": "1910-01-27",
    "ospitante": "Re Chulalongkorn (Rama V) del Siam",
    "ospite": "Duca e duchessa di Meclemburgo (viaggio di nozze)",
    "occasione": "Cena di benvenuto",
    "luogo": "Palazzo Chakkri, Grande Palazzo, Bangkok",
    "piatti": [
        "Melon refraichi", "Mulligatawny", "Kapong au Vin du Rhin, Sauce Bernaise (pesce kapong/barramundi)",
        "Becassines a la Daupine", "Selle de Mouton, Sauce Menthe", "Dindonneaux farcis aux Marrons",
        "Salade Waldorf", "Cabinet Pudding", "Peches a la Citronade Glacee",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/king-of-siam-menu-1910"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino stampato; il vino del Reno e' solo nella cottura del pesce. Menu all'europea.",
})

# ---------------------------------------------------------------- PAESI BASSI, GIAPPONE, PORTOGALLO, MONACO
MENU.append({
    "paese": "Paesi Bassi", "data": "1907-07-22",
    "ospitante": "Regina Guglielmina",
    "ospite": "160 delegati alla seconda Conferenza internazionale della pace",
    "occasione": "Pranzo di gala per i delegati",
    "luogo": "Palazzo Reale, Amsterdam",
    "piatti": [
        "Consomme Westmoreland", "Saumonneau du Rhin, sauce Norvegienne", "Selle de marcassin a l'Ardennaise",
        "Timbale de cailles Petit-Duc", "Cotelettes de canetons Nantais a la Portugaise",
        "Chapons du Mans rotis a l'estragon - Salade", "Petits pois a l'Anglaise", "Gateau Montmirail",
        "Glace Souveraine", "Gondoles a la Suedoise",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/queenwilhemina-netherlands-dinner-1907"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino stampato; lo sherry e' solo nel consomme.",
})

MENU.append({
    "paese": "Giappone", "data": "1904-05-26",
    "ospitante": "Imperatore Meiji (Mutsuhito)",
    "ospite": "Principe Karl Anton di Hohenzollern",
    "occasione": "Colazione in onore del principe durante la guerra russo-giapponese",
    "luogo": "Palazzo Shiba Rikyu (la pagina dice anche Palazzo Imperiale), Tokyo",
    "piatti": [
        "Consomme a neige (zuppa d'uovo in dashi)", "Saumon au vin blanc", "Filet de boeuf a la Godard",
        "Cotelettes de cailles a la Chantilly", "Marquise au cherry brandy", "Chapon truffe roti, Salade japonaise",
        "Asperges a la bechamel", "Fonds d'artichauts a l'Imperatrice", "The glace a la chrysantheme (gelato al te' con foglia d'oro)",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/emperormeiji-of-japan-menu-1904"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino stampato (vino bianco solo nella cottura del salmone, forse sake secondo la pagina). Menu francese della corte Meiji.",
})

MENU.append({
    "paese": "Giappone", "data": "1925-11-14",
    "ospitante": "Imperatrice Sadako (Teimei) e principe reggente Hirohito",
    "ospite": "Giulio della Torre di Lavagna, nuovo ambasciatore d'Italia, e signora; principe Kan'in, barone Shidehara, ecc.",
    "occasione": "Colazione di corte per l'ambasciatore italiano",
    "luogo": "Sala Houmei, Palazzo Meiji, Tokyo",
    "piatti": [
        "Consomme a l'Ambassadrice", "Filet de Turbot a l'Italienne", "Becassines a la Riche",
        "Celeris au Jus", "Pudding a l'Anglaise (plum pudding)", "Dessert",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/empressteimei-of-japan-menu-1925"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino. Ospite italiano: interessa per il confronto con il Quirinale.",
})

MENU.append({
    "paese": "Portogallo", "data": "1903-12-13",
    "ospitante": "Re Carlo I e regina Amelia",
    "ospite": "Re Alfonso XIII di Spagna",
    "occasione": "Cena di addio per la visita del re di Spagna",
    "luogo": "Palazzo di Belem, Lisbona",
    "piatti": [
        "Potage creme de volaille a la Reine", "Feuilletines au parmesan", "Poisson a la mariniere",
        "Filet de boeuf a la Godard", "Galantine de poularde a la gelee", "Becasses rotis, au cresson",
        "Petits pois a l'Anglaise", "Bavaroise a l'ananas", "Gateau millefeuilles", "Glace aux amandes pralines",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/kingcarlosi-of-portugal-1903"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino stampato; vino bianco e champagne solo come ingredienti.",
})

MENU.append({
    "paese": "Monaco", "data": "1890-05-10",
    "ospitante": "Principe Alberto I di Monaco",
    "ospite": "Marchese Centurione (con il capitano Gastaldi, barone de Farincourt, viceconsole d'Italia e famiglia principesca)",
    "occasione": "Colazione dopo la consegna dell'Ordine dei Santi Maurizio e Lazzaro da parte del re Umberto I d'Italia",
    "luogo": "Palazzo del Principe, Monaco",
    "piatti": [
        "Oeufs a la Polignac", "Saumon a la Chambord", "Tournedos a la Moelle garnis de Pommes",
        "Poulardes rotties", "Salade Russe", "Asperges sauce mousseuse", "Parfait au Chocolat", "Gateau fondant",
    ],
    "vini": [
        v("Geisenheimer-Rothenberg", None, None, "bianco", "Germania", "Rheingau"),
        v("Bordeaux Chateau-Kirwan", "Chateau Kirwan", None, "rosso", "Francia", "Bordeaux (Margaux)"),
        v("Champagne Grand-Cremant-Imperial", None, None, "champagne", "Francia", "Champagne"),
    ],
    "fonti": ["https://www.royal-menus.com/princealberti-monaco-menu-1890"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Vini stampati sul menu senza annate e senza indicare la portata. 'Grand Cremant Imperial' e' dicitura commerciale, produttore non chiaro (forse Moet & Chandon 'Imperial'; non verificato).",
})

# ---------------------------------------------------------------- ETIOPIA / IRAN
MENU.append({
    "paese": "Etiopia", "data": "1935-11-03",
    "ospitante": "Imperatore Hailé Selassié I e imperatrice Menen",
    "ospite": "Invitati dell'imperatore",
    "occasione": "Cena per l'anniversario dell'incoronazione, mesi prima dell'invasione italiana",
    "luogo": "Palazzo Imperiale, Addis Abeba",
    "piatti": [
        "Potages Creme d'Asperges", "Filets de Poisson d'Akaki a la Duglére (pesce del fiume Akaki)",
        "Pigeau a la Suedoise (piccioni con crema di rafano)", "Steak de Porc Exelsion",
        "Poulet de Bresse rotie", "Salade panachee", "Fonds d'Artichauts extra", "Bavarois Diplomate",
        "Fruits assorties", "Mocca",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/emperor-ethiopia-haille-selassie-menu"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Spelling del cartoncino mantenuto in parte. Nessun vino.",
})

MENU.append({
    "paese": "Grecia", "data": "1954-06",
    "ospitante": "Re Paolo e regina Federica di Grecia",
    "ospite": "Imperatore Hailé Selassié",
    "occasione": "Colazione durante la visita di Stato di quattro giorni, dopo il Te Deum nella cattedrale",
    "luogo": "Palazzo Reale, Atene",
    "piatti": ["Caviar & Blinis", "Poulet saute a la Demidoff", "Vacherin au Chocolat"],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/emperor-ethiopia-haille-selassie-menu"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Giorno non indicato. Nessun vino.",
})

MENU.append({
    "paese": "Iran", "data": "1971-10-14",
    "ospitante": "Scia Mohammad Reza Pahlavi e imperatrice Farah",
    "ospite": "Circa 600 ospiti: capi di Stato, re e principi (festeggiamenti per i 2.500 anni dell'impero persiano)",
    "occasione": "Banchetto di gala a Persepoli, cucinato da Maxim's di Parigi (165 tra cuochi, sommelier e camerieri)",
    "luogo": "Persepoli (tenda-padiglione), Iran",
    "piatti": [
        "Uova di quaglia ripiene di caviale (l'unico piatto iraniano)",
        "Mousse di code di gamberi di fiume in salsa Nantua",
        "Sella di agnello ripiena di funghi, arrostita nel suo fondo (portata principale servita con il Lafite)",
        "Pavone arrosto ripieno di foie gras",
        "Sorbetto allo champagne",
    ],
    "vini": [
        v("Chateau Lafite-Rothschild (magnum)", "Chateau Lafite-Rothschild", 1945, "rosso", "Francia", "Bordeaux (Pauillac)"),
        v("Champagne Moet & Chandon", "Moet & Chandon", 1911, "champagne", "Francia", "Champagne"),
        v("Dom Perignon Rose (brindisi ufficiale)", "Moet & Chandon", 1959, "champagne", "Francia", "Champagne"),
    ],
    "fonti": ["https://www.lafite.com/the-taste-of-history/", "https://origins.osu.edu/read/party-persepolis",
              "https://en.wikipedia.org/wiki/2,500-year_celebration_of_the_Persian_Empire"],
    "tipo_fonte": "libro", "affidabilita": "bassa",
    "note": "[sintesi] Dati messi insieme da piu' fonti secondarie e da una ricerca web: il sito di Lafite conferma sella di agnello + Lafite 1945 e la data; origins.osu.edu conferma uova di quaglia al caviale e pavone al foie gras; Wikipedia inglese conferma il Dom Perignon Rose 1959 per il brindisi e Maxim's. Moet & Chandon 1911 e mousse Nantua vengono dal riassunto di una ricerca (non letti in una pagina aperta). Menu ufficiale su pergamena non letto: portate e ordine incerti.",
})

# ---------------------------------------------------------------- MERCOSUR
MENU.append({
    "paese": "Mercosur", "data": "2012-06-28",
    "ospitante": "Bodegas Escorihuela Gascon (presidente Ernesto Catena), cena d'accoglienza del vertice",
    "ospite": "Cristina Fernandez de Kirchner (Argentina), Jose Mujica (Uruguay), Evo Morales (Bolivia), il governatore di Mendoza e ministri degli Esteri di Argentina, Brasile, Venezuela e Uruguay",
    "occasione": "Pranzo/cena offerto ai capi di Stato durante il vertice Mercosur (anno 2012 dedotto dalla data dell'articolo, 2 luglio 2012)",
    "luogo": "Sala del Tonel, Bodega Escorihuela Gascon, Godoy Cruz, Mendoza",
    "piatti": [
        "Empanadas mendocine (ricevimento)",
        "Zuppa di humita con basilico e parmigiano croccante",
        "Capretto di Malargue con patate tornite e spinaci",
        "Torrone mendocino con cioccolato caldo e gelato",
    ],
    "vini": [
        v("Blend Presidencial (85% Malbec, 10% Cabernet Sauvignon, 5% Syrah)", "Escorihuela Gascon", None, "rosso", "Argentina", "Mendoza"),
    ],
    "fonti": ["https://mercado.com.ar/protagonistas/bodegas-escorihuela-gascon-agasaja-a-jefes-y-jefas-de-estado-del-mercosur"],
    "tipo_fonte": "cantina", "affidabilita": "media",
    "note": "[aperta] Articolo di Mercado.com.ar (2/7/2012) su comunicato della cantina; menu dello chef Francis Mallman (ristorante 1884). Oltre al Blend Presidencial 'una selezione dei migliori vini della cantina' senza nomi. Non e' una cena di Stato ma un pranzo dei presidenti in cantina.",
})
