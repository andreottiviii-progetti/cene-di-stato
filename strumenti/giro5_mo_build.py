# -*- coding: utf-8 -*-
"""Giro 5 - Nord Africa e Medio Oriente: costruisce dati/esteri/giro5_medioriente.json

Fonti dei dati (tutte lette, nessuna scaricata di nuovo):
  1. menustory.com (collezione privata di menu ufficiali, robots.txt lo permette). Le pagine sono gia'
     nella cartella dati/esteri/grezzi/giro4_francia_italiani/ (scaricate nel giro 4). Qui si leggono
     le pagine dei presidenti Loubet, Doumergue, Chirac e Hollande, che il giro 4 non aveva usato per
     Algeria e Tunisia (il giro 4 ha lavorato solo da Auriol a Macron e non ha letto Loubet e Doumergue).
  2. White House Historical Association (whitehousehistory.org): scheda del menu della cena Nixon-Hussein 1969.
Metodo: trascrizione dei menu dalle righe del testo (vedi strumenti/giro5_mo_candidati.py che li individua);
        piatti e vini separati A MANO, nome per nome. Rilanciando questo file il JSON si rigenera.
"""
import json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dati', 'esteri')
OUT = os.path.join(BASE, 'giro5_medioriente.json')

MS = 'https://www.menustory.com/'
U_LOUBET = MS + 'a_la_table_du_president_emile-loubet.html'
U_DOUM = MS + 'a_la_table_du_president-gaston-doumergue.html'
U_CHIRAC = MS + 'a_la_table_du_president-jacques-chirac.html'
U_HOLL = MS + 'a_la_table_du_president-francois-hollande.html'


def V(vino, cantina=None, annata=None, tipo='non_noto', paese=None, regione=None):
    return {'vino': vino, 'cantina': cantina, 'annata': annata, 'tipo': tipo,
            'paese_vino': paese, 'regione_vino': regione}


NOTA_MS = ("Menù cartaceo riprodotto e trascritto dal sito menustory.com, collezione privata di menù ufficiali "
           "(la fonte cita come origine articoli di Gallica e dell'Illustration). ")
NOTA_COL = ("Il banchetto si tenne nell'allora territorio francese ({t}); il paese indicato è quello del luogo. "
            "L'ospitante è francese o locale come scritto sulla carta. ")

M = []

# ---------------------------------------------------------------- ALGERIA 1903 (Loubet)
M.append({
    'paese': 'Algeria', 'data': '1903-04-26',
    'ospitante': "Consiglio municipale e Camera di commercio di Bône (oggi Annaba)",
    'ospite': "Émile Loubet, presidente della Repubblica francese (viaggio ufficiale in Algeria e Tunisia)",
    'occasione': "Banchetto offerto al presidente francese durante il viaggio in Algeria (aprile 1903)",
    'luogo': "Bône (oggi Annaba), Algeria francese",
    'piatti': [
        "Potage Perle Dauphinoise (zuppa)",
        "Hors-d'oeuvre",
        "Grand Buisson de Crevettes à la Bônoise (gamberi alla maniera di Bône)",
        "Filets de Sole Normande (sogliola)",
        "Filet de Boeuf à la Périgueux (filetto di manzo)",
        "Jambon Glacé de Vernoux (prosciutto)",
        "Sorbets Kirsch et Marasquin",
        "Haricots Verts Sauce Mousseline",
        "Chapons Truffés (cappone tartufato)",
        "Pâté de Foie Gras",
        "Salade Algérienne",
        "Bombe Franco-Russe (dolce gelato)",
        "Dessert"],
    'vini': [
        V('Crûs du Pays, rouges et blancs', None, None, 'non_noto', 'Algeria'),
        V('Château Laffitte 1874', 'Château Lafite', 1874, 'rosso', 'Francia', 'Bordeaux (Pauillac)'),
        V('Château Margaux 1893', 'Château Margaux', 1893, 'rosso', 'Francia', 'Bordeaux (Margaux)'),
        V('Château Yquem 1890', 'Château d\'Yquem', 1890, 'dolce', 'Francia', 'Bordeaux (Sauternes)'),
        V('Romanée', None, None, 'rosso', 'Francia', 'Borgogna'),
        V('Chambertin', None, None, 'rosso', 'Francia', 'Borgogna'),
        V('Corton', None, None, 'rosso', 'Francia', 'Borgogna'),
        V('Pommery et Greno', 'Pommery & Greno', None, 'spumante', 'Francia', 'Champagne'),
        V('Louis Roederer', 'Louis Roederer', None, 'spumante', 'Francia', 'Champagne'),
        V('Veuve Clicquot', 'Veuve Clicquot', None, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_LOUBET], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_MS + NOTA_COL.format(t='Algeria') +
            "Il menù è un libretto illustrato di 12 pagine disegnato da André Brouillat, stampato da Devambez.",
    'appunti': "Righe 758-788 del testo menustory di Loubet. Elenco vini preso dopo 'Vins'. Bône = Annaba. "
               "Il giorno dopo (27/4) Loubet era a Tunisi: vedi la voce Tunisia 1903-04-27.",
})
M.append({
    'paese': 'Tunisia', 'data': '1903-04-27',
    'ospitante': "Émile Loubet, presidente della Repubblica francese",
    'ospite': "Il Bey di Tunisi (sovrano del protettorato francese)",
    'occasione': "Colazione offerta dal presidente francese al Bey durante il viaggio in Tunisia",
    'luogo': "Residenza di Francia a Tunisi",
    'piatti': [
        "Bouchées princières",
        "Turban de filets de soles à la Tunisienne (sogliola)",
        "Filet de boeuf à la Montauban (filetto di manzo)",
        "Suprême de volaille au Xérès (petto di pollo)",
        "Spooms au champagne (sorbetto)",
        "Cailles de vignes rôties sur canapés (quaglie)",
        "Salade",
        "Asperges sauce mousseline",
        "Médaillons de langoustes à la Néva (aragosta)",
        "Parfait au marasquin",
        "Meringues glacées"],
    'vini': [],
    'fonti': [U_LOUBET], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_MS + NOTA_COL.format(t='Tunisia, protettorato francese') +
            "La carta (22,5 x 33 cm) è illustrata da O. Guillonnet e incisa da Devambez; la fonte cita articoli del Figaro e del Gaulois del 28 aprile 1903. "
            "I vini non sono scritti sulla carta.",
    'appunti': "Righe 789-806 del testo menustory di Loubet. Nome del Bey non scritto nella fonte.",
})

# ---------------------------------------------------------------- ALGERIA 1930 (Doumergue, centenario)
NOTA_DOUM_ALG = (NOTA_MS + NOTA_COL.format(t='Algeria') +
                 "Il viaggio presidenziale (4-12 maggio 1930) celebrava il centenario della conquista francese dell'Algeria. ")
M.append({
    'paese': 'Algeria', 'data': '1930-05',
    'ospitante': "non indicato dalla fonte (cena al Palazzo di Mustapha, Algeri)",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese (viaggio per il centenario dell'Algeria)",
    'occasione': "Cena con programma musicale, primo giorno del viaggio in Algeria",
    'luogo': "Palazzo di Mustapha, Algeri",
    'piatti': [
        "Les Hors-d'oeuvre",
        "Le Loup de Djerba sauce Lotos (branzino)",
        "Le Canard aux olives (anatra con olive)",
        "La Gazelle des sables Bayadère (gazzella)",
        "La crème Calypso",
        "Les desserts", "Les fruits", "Le moka", "Les liqueurs"],
    'vini': [
        V('Volnay Hospices de Beaune', 'Hospices de Beaune', None, 'rosso', 'Francia', 'Borgogna'),
        V('Meursault Hospices de Beaune', 'Hospices de Beaune', None, 'bianco', 'Francia', 'Borgogna'),
        V('Mumm Cordon Rouge', 'G.H. Mumm', None, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_ALG + "Il menù (24 x 28 cm) porta la dicitura 'non datato': è collocato dalla fonte nella serata del 4 maggio.",
    'appunti': "Righe 844-862 del testo menustory di Doumergue. Data scritta '1930-05' perche' il menu e' 'non daté'; il programma musicale e' del 4 maggio.",
})
M.append({
    'paese': 'Algeria', 'data': '1930-05-05',
    'ospitante': "Delegazioni finanziarie dell'Algeria",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Banchetto per il centenario dell'Algeria",
    'luogo': "Algeri",
    'piatti': [
        "Le Consommé double",
        "Le Loup du Golfe sauce Andalouse (branzino)",
        "Le Caneton du Sahel braisé au Clicquot (anatroccolo brasato)",
        "Les Fonds d'Artichauts Grand Duc (carciofi)",
        "L'Agneau de lait rôti Berbère (agnello da latte)",
        "Le Foie Gras de Strasbourg en Belle-Vue",
        "La Salade Printemps",
        "Le Parfait Grand Marnier",
        "Les Diablotins", "Les Fruits"],
    'vini': [
        V('Kébir Impérial (Cuvée du Centenaire)', None, None, 'non_noto', 'Algeria'),
        V('Domaine de la Trappe', 'Domaine de la Trappe (Staouëli)', None, 'non_noto', 'Algeria'),
        V('Targui, Grands Vins', None, None, 'non_noto', 'Algeria'),
        V('Vin de Sauternes del marchese di Lur Saluces 1922', 'Marchese di Lur Saluces', 1922, 'dolce', 'Francia', 'Bordeaux (Sauternes)'),
        V('Bourgogne rouge, Grande réserve Moillard 1919', 'Moillard', 1919, 'rosso', 'Francia', 'Borgogna'),
        V('Champagne Moët et Chandon White Star', 'Moët & Chandon', None, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_ALG + "Menù di 17 x 24,2 cm. I vini sono divisi dalla carta in 'Grands Vins d'Algérie' e grandi vini francesi.",
    'appunti': "Righe 864-891. La fonte cita come origine un articolo del Petit Parisien (Gallica).",
})
M.append({
    'paese': 'Algeria', 'data': '1930-05-07',
    'ospitante': "Prefettura di Costantina",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Colazione 'intima' durante il viaggio per il centenario",
    'luogo': "Prefettura (Hôtel Circa), Costantina",
    'piatti': [
        "Le Saumon du Rhin et les Crevettes de Bône à la Maréchale (salmone e gamberi)",
        "La Poularde à la Sévigné (pollastra)",
        "Les Coeurs de Palmier de Srikda",
        "Les Noisettes d'Agneau Thérèse et les Croquettes Sweet-Corn (agnello)",
        "La Salade Centenaire",
        "Les Fraises Melba",
        "La Macédoine Fructidor",
        "La Corbeille de Fruits"],
    'vini': [
        V('Clos de la Vierge', None, None, 'non_noto', 'Algeria'),
        V('Clos Parmentier', None, None, 'non_noto', 'Algeria'),
        V('Staouëli', 'Domaine de Staouëli', None, 'non_noto', 'Algeria'),
        V('Targui', None, None, 'non_noto', 'Algeria'),
        V('Tsmara', None, None, 'non_noto', 'Algeria'),
        V('Brut Impérial 1906', 'Moët & Chandon (dedotto dal nome)', 1906, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_ALG + "Menù di 16 x 24,6 cm. La carta nomina cinque vini algerini e uno spumante millesimato 1906.",
    'appunti': "Righe 924-945. Il treno presidenziale arrivo' a Costantina alle 9 del 7 maggio.",
})
M.append({
    'paese': 'Algeria', 'data': '1930-05-07',
    'ospitante': "Consiglio generale, Consiglio municipale e Camera di commercio di Costantina",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Cena offerta al presidente durante il viaggio per il centenario",
    'luogo': "Liceo maschile, Costantina",
    'piatti': [
        "Consommé Parfait",
        "Darne de Bar Nîmoise (trancio di branzino)",
        "Double d'Agneau aux Primeurs (agnello)",
        "Chaud-Froid de Poularde Berny (pollastra)",
        "Haricots verts beurre noisette",
        "Glace Pralinée",
        "Assiette de Friandises",
        "Corbeille de Fruits"],
    'vini': [
        V('Tsmara, rosso o bianco', None, None, 'non_noto', 'Algeria'),
        V('Royal Kébir', None, None, 'non_noto', 'Algeria'),
        V('Kébir Rosé', None, None, 'rosato', 'Algeria'),
        V('Impérial Kébir', None, None, 'non_noto', 'Algeria'),
        V('Champagne Moët & Chandon White Star', 'Moët & Chandon', None, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_ALG + "Dopo la cena la fonte ricorda una festa orientale nell'antico palazzo del bey Hadj Ahmed. Menù di 16 x 24,6 cm; intestazione 'Vins supérieurs d'Algérie'.",
    'appunti': "Righe 946-969.",
})
M.append({
    'paese': 'Algeria', 'data': '1930-05-08',
    'ospitante': "Consiglio municipale e Camera di commercio di Bône (oggi Annaba)",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Banchetto di chiusura del viaggio in Algeria per il centenario",
    'luogo': "Liceo femminile, Bône (oggi Annaba)",
    'piatti': [
        "Consommé Centenaire",
        "Buisson de Crevettes du Golfe de Bône sauce Algérienne (gamberi)",
        "Noisettes de veau Touring (vitello)",
        "Asperges en branche sauce mousseline",
        "Chaud-froid de Poularde de Bresse Néva (pollastra)",
        "Salade mignonnette",
        "Parfait aux fraises",
        "Sablés Amandines",
        "Corbeille de fruits"],
    'vini': [
        V('Cap de Garde (cru regionale)', None, None, 'non_noto', 'Algeria'),
        V('Guébar (cru regionale)', None, None, 'non_noto', 'Algeria'),
        V('Monville (cru regionale)', None, None, 'non_noto', 'Algeria'),
        V('Oued-el-Kébir (cru regionale)', None, None, 'non_noto', 'Algeria'),
        V('Champagne Charles Heidsieck', 'Charles Heidsieck', None, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_ALG + "Alla sera il presidente si imbarcò per la Francia sulle navi Duquesne e Suffren. Menù di 12,3 x 20,6 cm con l'orario della serata.",
    'appunti': "Righe 994-1023. Banchetto alle 19.45; imbarco alle 22.",
})

# ---------------------------------------------------------------- TUNISIA 1931 (Doumergue, cinquantenario del protettorato)
NOTA_DOUM_TUN = (NOTA_MS + NOTA_COL.format(t='Tunisia, protettorato francese') +
                 "Il viaggio presidenziale (aprile 1931) festeggiava il cinquantenario del protettorato francese in Tunisia. ")
M.append({
    'paese': 'Tunisia', 'data': '1931-04-10',
    'ospitante': "Il Bey di Tunisi",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Gran cena ufficiale con scambio dei brindisi, viaggio per il cinquantenario del protettorato",
    'luogo': "Palazzo del Bey, Dar el-Bey, Tunisi",
    'piatti': [
        "Le consommé Régence",
        "Les Filets de Soles Deauville (sogliola)",
        "La Selle d'Agneau Parisienne (sella d'agnello)",
        "Les Fonds d'Artichauts Choiseul (carciofi)",
        "La Poularde de Bresse à la Broche (pollastra allo spiedo)",
        "La Salade Lorette",
        "Les Poires Tamyris",
        "Les Friandises", "Les Fruits"],
    'vini': [],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_TUN + "La carta misura 13,6 x 19 cm; i vini non sono scritti. L'Illustration del 18 aprile 1931 racconta che il presidente tornò al palazzo del Bey per la cena ufficiale e che fino a quasi le 11 si scambiarono i brindisi.",
    'appunti': "Righe 1148-1164.",
})
M.append({
    'paese': 'Tunisia', 'data': '1931-04-11',
    'ospitante': "Il residente generale di Francia a Tunisi, Manceron, e la moglie",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Banchetto alla Residenza generale, viaggio per il cinquantenario del protettorato",
    'luogo': "Palazzo della Residenza di Francia, Tunisi",
    'piatti': [
        "Le Consommé à l'Africaine",
        "Les Tranches de Thon à la Tunisienne (tonno)",
        "Le Couscous à la Gazelle (cuscus con gazzella)",
        "Les Oranges Frappées aux Fraises",
        "Le Pintadon de Bresse Alcantara (faraona)",
        "La Salade",
        "La Pâtisserie à la Pistache",
        "Les Fromages", "Les Fruits", "Les Desserts"],
    'vini': [],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_TUN + "La carta (10,5 x 16,5 cm) unisce piatti francesi e tunisini (cuscus, tonno alla tunisina). I vini non sono scritti.",
    'appunti': "Righe 1165-1181. Ospitanti scritti 'M. et Mme Manceron'.",
})
M.append({
    'paese': 'Tunisia', 'data': '1931-04-13',
    'ospitante': "Municipalità di Sfax",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Colazione offerta dal comune durante il viaggio per il cinquantenario",
    'luogo': "Sfax, Tunisia",
    'piatti': [
        "Oeufs à la Gelée (uova in gelatina)",
        "Crevettes roses à la russe (gamberi)",
        "Noix de Veau Forestière, Pommes Noisettes (vitello)",
        "Dindonneau à la Broche, Petits Pois à la Française (tacchino)",
        "Bombe Moka Pralinée",
        "Gaufrettes",
        "Panier de Fruits",
        "Café, Fine Renault"],
    'vini': [
        V('Carthage Blanc', None, None, 'bianco', 'Tunisia'),
        V('Carthage Rouge', None, None, 'rosso', 'Tunisia'),
        V('Targui Blanc', None, None, 'bianco', 'Algeria'),
        V('Pommard', None, None, 'rosso', 'Francia', 'Borgogna'),
        V('Champagne Charles Heidsieck', 'Charles Heidsieck', None, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_TUN + "Menù di 10,6 x 18 cm. Dopo il pranzo il presidente visitò la foresta di ulivi e ripartì in treno per Gabès (L'Illustration, 18 aprile 1931).",
    'appunti': "Righe 1195-1236. Targui assegnato all'Algeria per il nome (vino algerino del periodo): deduzione.",
})
M.append({
    'paese': 'Tunisia', 'data': '1931-04-16',
    'ospitante': "Municipalità di Biserta",
    'ospite': "Gaston Doumergue, presidente della Repubblica francese",
    'occasione': "Ultimo banchetto del viaggio in Tunisia",
    'luogo': "Biserta, Tunisia",
    'piatti': [
        "Les Hors-d'Oeuvres Printaniers",
        "La Cassolette Parisienne",
        "Les Buissons de Crevettes (gamberi)",
        "Le Baron d'Agneau Choron (agnello)",
        "Les Fonds d'Artichauts Cussy (carciofi)",
        "La Pintade rôtie Broche (faraona)",
        "Les Haricots verts fins Maître d'Hôtel",
        "La Salade Mimosa",
        "La Bombe Africaine",
        "Les Friandises", "Les Fruits", "Café, Liqueurs"],
    'vini': [
        V('Mornag blanc', None, None, 'bianco', 'Tunisia', 'Mornag'),
        V('Mornag rouge', None, None, 'rosso', 'Tunisia', 'Mornag')],
    'fonti': [U_DOUM], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_DOUM_TUN + "Dopo il pranzo il Bey accompagnò a piedi il presidente fino alla banchina d'imbarco; il presidente salì poi sul Colbert. Menù di 9,3 x 18,9 cm, stampato a Biserta.",
    'appunti': "Righe 1251-1262. In coda alla carta: 'Fingousier - Archevêché' (probabilmente liquori; non inseriti come vini).",
})

# ---------------------------------------------------------------- LIBANO 2016 (ambasciata di Francia a Beirut)
M.append({
    'paese': 'Libano', 'data': '2016-02-22',
    'ospitante': "Ambasciata di Francia a Beirut (ospitante non indicato dalla fonte)",
    'ospite': "non indicato dalla fonte",
    'occasione': "Cena all'ambasciata di Francia (menù tra quelli dell'epoca Hollande)",
    'luogo': "Ambasciata di Francia, Beirut",
    'piatti': [
        "Bavarois aux deux saumons (bavarese di salmone)",
        "Filet de faisan au sautoir, jus truffé (fagiano)",
        "Mousseline de céleri",
        "Gelée de Litchi",
        "Minestrone exotique",
        "Sorbet passion"],
    'vini': [
        V('Bordeaux - Les Hauts de Smith 2012', 'Château Smith Haut Lafitte', 2012, 'non_noto', 'Francia', 'Bordeaux'),
        V("Bordeaux - L'Hospitalet de Gazin 2010", 'Château Gazin', 2010, 'rosso', 'Francia', 'Bordeaux (Pomerol)')],
    'fonti': [U_HOLL], 'tipo_fonte': 'archivio', 'affidabilita': 'bassa',
    'note': NOTA_MS + "Il menù (11 x 15 cm) è in francese; la fonte non dice chi fosse il festeggiato né chi offrisse la cena.",
    'appunti': "Riga 636 del testo menustory di Hollande. Cantine dedotte dai nomi (Les Hauts de Smith = secondo vino di Smith Haut Lafitte; L'Hospitalet de Gazin = secondo vino di Château Gazin, Pomerol). Il tipo del primo vino non e' scritto.",
})

# ---------------------------------------------------------------- Francia 2006 (Tunisia come ospite)
M.append({
    'paese': 'Francia', 'data': '2006-05-03',
    'ospitante': "Dominique de Villepin, primo ministro francese",
    'ospite': "Mohamed Ghannouchi, primo ministro della Tunisia",
    'occasione': "Colazione ufficiale in onore del primo ministro tunisino",
    'luogo': "Hôtel de Matignon, Parigi",
    'piatti': [
        "Turbot de l'Atlantique rôti à l'anis étoilé et ses fagots de Loris (rombo)",
        "Filet de Boeuf du Limousin en habits verts, jus de viande à la fleur de thym (filetto di manzo)",
        "Farandole de légumes printaniers",
        "Plateau de fromages",
        "Fraisier et son coulis de fruits rouges"],
    'vini': [
        V('Corton-Charlemagne Grand Cru 2000 (Bruno Clair)', 'Bruno Clair', 2000, 'bianco', 'Francia', 'Borgogna (Corton-Charlemagne)'),
        V('Château Léoville-Poyferré 1999 (Saint-Julien)', 'Château Léoville-Poyferré', 1999, 'rosso', 'Francia', 'Bordeaux (Saint-Julien)'),
        V('Champagne Laurent-Perrier Grand Siècle 1995', 'Laurent-Perrier', 1995, 'spumante', 'Francia', 'Champagne')],
    'fonti': [U_CHIRAC], 'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': NOTA_MS + "Il menù (13 x 20 cm) è quello della colazione di Matignon; la voce è registrata sotto la Francia perché ospitante.",
    'appunti': "Righe 763-775 del testo menustory di Chirac. Questa data non era nel giro 4.",
})

# ---------------------------------------------------------------- USA 1969 (Hussein)
M.append({
    'paese': 'Stati Uniti', 'data': '1969-04-08',
    'ospitante': "Richard Nixon, presidente degli Stati Uniti",
    'ospite': "Re Hussein di Giordania (con il principe ereditario Hassan, Henry Kissinger, William Rogers e Melvin Laird)",
    'occasione': "Cena ristretta (meno di 30 invitati) per il re di Giordania",
    'luogo': "Sala da pranzo di famiglia, Casa Bianca, Washington",
    'piatti': [
        "Entrecôte Mirabeau con patate e asparagi in salsa olandese (costata di manzo)",
        "Filet of halibut royale (filetto di halibut)",
        "Cucumber mousse (mousse di cetriolo)",
        "Strawberry vacherin (meringata alle fragole)"],
    'vini': [],
    'fonti': ['https://www.whitehousehistory.org/photos/fotoware?id=3FD54148D74446D5+862F6D91BC8ABB28'],
    'tipo_fonte': 'archivio', 'affidabilita': 'media',
    'note': "Il menù, disegnato dall'ufficio di calligrafia della Casa Bianca, è conservato nella collezione dello chef Henry Haller (White House Historical Association). "
            "La scheda elenca i piatti ma non i vini e non indica l'ordine esatto delle portate.",
    'appunti': "La pagina riassume il menu in testo; la scansione della carta e' su archives.whitehousehistory.org (Henry Haller Collection 1126479). Non letta l'immagine: da verificare ordine e vini.",
})

M.sort(key=lambda x: (x['paese'], x['data']))
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(M, f, ensure_ascii=False, indent=1)
print('scritti', len(M), 'menu in', os.path.normpath(OUT))
