# -*- coding: utf-8 -*-
"""Giro 3, fonti_trasversali, lotto 3: pasti ufficiali francesi per capi di Stato stranieri, 1901-1980,
trascritti da menustory.com (Yves Francoise), pagine 'A la table du President ...'.
Formato compatto: piatti e vini separati da ';'. Il tipo del vino e' dedotto dal nome (vedi note)."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from giro3_fonti_trasversali_dati1 import v  # noqa: E402

B = "https://www.menustory.com/"
P = {
    "loubet": B + "a_la_table_du_president_emile-loubet.html",
    "fallieres": B + "a_la_table_du_president_armand-fallieres.html",
    "lebrun": B + "a_la_table_du_president_albert-lebrun.html",
    "auriol": B + "a_la_table_du_president-vincent-auriol.html",
    "coty": B + "a_la_table_du_president-rene-coty.html",
    "degaulle": B + "a_la_table_du_general-de-gaulle.html",
    "pompidou": B + "a_la_table_du_president-georges-pompidou.html",
    "giscard": B + "a_la_table_du_president-valery-giscard-destaing.html",
    "x1938": B + "19-22-07-1938_visite-royale.html",
}

CHAMP = ("champagne", "dom perignon", "dom pérignon", "mumm", "pol roger", "taittinger", "lanson", "clicquot", "cliquot",
         "heidsieck", "pommery", "roederer", "rœderer", "ruinart", "laurent perrier", "laurent-perrier", "bollinger", "philipponnat",
         "lalou", "moet", "moët", "saint marceaux", "saint-marceaux", "montebello", "abel lepitre", "crémant", "cremant")
DOLCI = ("sudiraut", "yquem", "sauternes", "suduiraut", "rieussec", "climens", "rayne vigneau", "lafaurie", "tour blanche", "tour-blanche",
         "latour blanche", "barsac", "guiraud")
LIQ = ("xerès", "xérès", "xeres", "porto", "madere", "madère", "sherry", "tia blanca", "marsala", "fine champagne",
       "cognac", "amontillado", "commendador", "rare old")
BIANCHI = ("montrachet", "meursault", "chablis", "riesling", "gewurztraminer", "gewurz", "corton charlemagne", "corton-charlemagne",
           "chevalier", "vouvray", "tokay", "traminer", "hermitage blanc", "clos blanc", "domaine de chevalier", "genevrieres",
           "geisenheimer", "moselle", "saint-julien en carafes")  # nota: saint-julien e' rosso, vedi sotto


def tipo(nome):
    n = nome.lower()
    if n.startswith("jus"):
        return "altro"
    if any(k in n for k in LIQ) and "champagne" not in n.replace("fine champagne", ""):
        return "liquore"
    if any(k in n for k in DOLCI):
        return "dolce"
    if any(k in n for k in CHAMP):
        return "champagne"
    if any(k in n for k in BIANCHI) and "saint-julien" not in n:
        return "bianco"
    if "arbois" in n:
        return "rosso"
    return "rosso"


def vini(s):
    out = []
    for w in [x.strip() for x in s.split(";") if x.strip()]:
        m = re.search(r"\b(1[89]\d\d)\b", w)
        an = int(m.group(1)) if m else None
        t = tipo(w)
        pv = "Francia"
        wl = w.lower()
        if "porto" in wl or "port " in wl or "old port" in wl:
            pv = "Portogallo"
        elif "xérès" in wl or "xeres" in wl or "tia blanca" in wl or "amontillado" in wl:
            pv = "Spagna"
        elif "commendador" in wl:
            pv = "Portogallo"
        elif "sherry" in wl:
            pv = "Spagna"
        elif "madere" in wl or "madère" in wl:
            pv = "Portogallo (Madeira)"
        elif "rare old" in wl:
            pv = "Portogallo"
        elif t == "altro":
            pv = None
        out.append(v(w, None, an, t, pv, None))
    return out


MENU = []


def add(paese, data, ospitante, ospite, occasione, luogo, piatti, vins, fonte, note="", aff="media", tf="archivio"):
    MENU.append({
        "paese": paese, "data": data, "ospitante": ospitante, "ospite": ospite, "occasione": occasione, "luogo": luogo,
        "piatti": [x.strip() for x in piatti.split(";") if x.strip()],
        "vini": vini(vins) if vins else [],
        "fonti": [fonte], "tipo_fonte": tf, "affidabilita": aff,
        "note": "[aperta] Trascrizione di menustory.com (Yves Francoise) del menu originale. Il tipo del vino e' dedotto dal nome; "
                "dove la pagina scrive solo la cantina o il vitigno, annata e produttore possono mancare. " + note,
    })


# ============================================================ BELLE EPOQUE: Loubet e Fallieres
add("Francia", "1901-09-19", "Emile Loubet, presidente della Repubblica", "Zar Nicola II e zarina Alessandra",
    "Colazione durante la visita dello zar in Francia (grandi manovre a Reims)", "Fort de Witry-les-Reims",
    "Oeufs brouilles aux Truffes; Filets de Sole a la Normande; Selle d'Agneau Champenoise; Cailles braisees aux Laitues; Jambon de Bayonne Sevigne; Canetons de Duclair rotis Rouennaise; Chartreuse de Faisans Perigourdine; Salade Mimosa; Coeurs d'Artichauts Provencale; Glaces Succes; Gaufrettes",
    "Moulin-a-vent en carafes; Chablis Moutonne en carafe; Champagne frappe; Chateau Suduiraut 1893; Chateau Haut-Brion Canivet 1878; Musigny 1885; G. H. Mumm Cordon Rouge",
    P["loubet"], "I vini non sono sul menu ma vengono dal Figaro del 20/9/1901 citato dalla pagina.")
add("Francia", "1901-09-20", "Presidente della Repubblica Emile Loubet (ospitante non scritto)", "Zar Nicola II",
    "Colazione a Compiegne durante la visita dello zar", "Compiegne",
    "Tortue Claire a la Francaise; Creme Du Barry; Rissoles Lucullus; Caisses de Laitances Dieppoise; Barbues dorees a la Vatel; Selles de Chevreuil Nemrod; Poulardes du Mans Cambaceres; Terrines d'Huitres a la Joinville; Cailles de Vigne braisees Parisienne; Citrons Granites a l'Armagnac; Faisans de Compiegne truffes rotis; Truffes au Champagne; Supreme de foies gras de Nancy; Salade Potel; Pains de Pointes d'Asperges a la Creme; Turbans d'Ananas de Versailles; Glace Fidelio; Condes Grilles",
    "Amontillado sec; Sauternes en carafes; Saint-Emilion en carafes; Chateau Yquem 1874; Chateau Laffitte 1875; Corton grand vin 1868; Porto Royal Sanderman 1847; Montebello grand Cremant; Moet et Chandon Dry Imperial 1889; Pommery et Greno sec",
    P["loubet"], "Vini dal Figaro del 21/9/1901 citato dalla pagina; menu stampato senza vini.")
add("Francia", "1901-09-21", "Presidente della Repubblica Emile Loubet (ospitante non scritto)", "Zar Nicola II e zarina Alessandra",
    "Colazione sotto la tenda dell'ippodromo, grandi manovre di Reims", "Betheny (ippodromo), vicino a Reims",
    "Melon de Tunisie au Porto; Saumons de la Loire a la Bordelaise; Cuissots de Marcassins Cevenole; Ailerons de Volaille en Bellevue; Perdreaux de Rambouillet Chasseur; Dindonneaux de Houdan truffes rotis; Pates de Foie gras glaces a la Gelee; Salade Chrysantheme; Fruits frappes au Champagne; Glaces Potel; Gaufrettes",
    "Porto Sandeman 1847; Chateau Beaulieu en carafes; Haut-Barsac en carafes; Champagne frappe en carafes; Chateau La Tour Blanche 1893; Clos d'Estournel 1887; Chambertin 1881; Moet et Chandon Dry Imperial 1889; Montebello Grand Cremant",
    P["loubet"], "Vini dal Figaro del 22/9/1901 citato dalla pagina.")
add("Francia", "1902-05-23", "Emile Loubet, presidente della Repubblica", "Zar Nicola II e zarina Alessandra",
    "Colazione a bordo dell'incrociatore Montcalm durante la visita ufficiale", "A bordo del Montcalm",
    "Oeufs brouilles aux truffes; Truite saumonee Venitienne; Cotelettes d'agneau Jardiniere; Canard farci Rouennaise; Poularde du Mans truffee sauce Perigueux; Rocher de foie gras; Salade panachee; Asperges d'Argenteuil; Glace Pompadour; Petits gateaux",
    "Champagne Veuve Clicquot-Ponsardin", P["loubet"],
    "Un'asta (Hermitage Fine Art, 2018, lotto 218) offre il menu originale di questa colazione, senza trascriverlo.")
add("Francia", "1903-10-15", "Presidente Emile Loubet (ospitante non scritto)", "Re Vittorio Emanuele III e regina Elena d'Italia",
    "Colazione per la visita di Stato del re d'Italia", "Palazzo di Versailles",
    "Huitres de Marennes; Oeufs a la Royale; Truites Saumonees glacees sauce Francaise; Poulardes du Mans Sevigne; Selle d'Agneau Richelieu; Chaud-froid de Cailles Venitienne; Marquises au Clicquot; Spooms au Lacryma Christi; Faisans rotis a la Broche; Truffes du Perigord au Champagne; Pate de Foies gras de Nancy; Salade Francillon; Petits pois a la Paysanne; Ananas de Versailles Pompadour; Glace Alhambra; Feuilletes",
    "Meursault 1885; Chablis 1re en carafes; Mercurey en carafes; Champagne Cremant en carafes; Chateau Yquem Lur Saluces 1874; Chateau Laffitte 1875; Musigny de Vogue 1881; Pommery et Greno 1889",
    P["loubet"], "Interessa per il Quirinale: ospite il re d'Italia.")
add("Francia", "1903-10-16", "Ministero degli Esteri francese (ospitante non scritto)", "Re Vittorio Emanuele III",
    "Cena al Quai d'Orsay durante la visita del re d'Italia", "Palazzo degli Affari Esteri, Parigi",
    "Huitres de Cote Rouge; Potage a la Tortue de Mer; Creme d'Argenteuil; Carpes de la Creuse a la Chambord; Gigue de Chevreuil Grand Veneur; Jeunes Dindonneaux Forestiere; Aspic de Queues de Langoustines; Filet de Behague Sevigne; Granites au Samos; Spooms au Kirsch; Faisans et Perdreaux rotis; Pluviers dores sur canapes; Truffes au Champagne; Supremes de Foie gras au Xeres; Salade Chantilly; Cepes a la Bordelaise; Petits Pois au Beurre; Mazarine de Fruits Montmorency; Glace Duchesse",
    "Montrachet 1887; Barsac en carafes; Medoc en carafes; Champagne Cremant; Saint Marceaux en carafes; Chateau Yquem Lur Saluces 1874; Chateau Laffitte 1875; Clos Vougeot 1885; Saint Marceaux 1893",
    P["loubet"])
add("Francia", "1904-04-27", "Emile Loubet, presidente della Repubblica (cena in ambasciata, a Roma)", "Re Vittorio Emanuele III e regina Elena d'Italia",
    "Cena offerta da Loubet ai sovrani durante la sua visita a Roma", "Palazzo Farnese (ambasciata di Francia), Roma",
    "Consomme a la Rossini; Potage a la d'Artois; Medaillons a la Pompadour; Truites de lac a la Jurassienne; Filet de boeuf a la Massena; Poularde de Bresse a l'ancienne; Jambon paille au vin d'Asti; Aiguillettes de Canard a la Voisin; Sorbet aux Fraises nouvelles; Cailles rotties a la Strasbourgeoise; Salade a la d'Estrees; Asperges d'Argenteuil sauce hollandaise; Timbale de Fruits a la Parisienne; Glace Balmoral; Petits Palmiers; Paille au Parmesan",
    "Porto 1847; Chateau Sudiraut 1878; Chateau Laffitte 1875; Moselle 1895; Romanee 1869; Champagne Pommery",
    P["loubet"], "Interessa per il Quirinale: cena a Roma, il re e' ospite della Francia.")
add("Francia", "1905-04-30", "Emile Loubet e signora", "Re Edoardo VII",
    "Cena all'Eliseo durante la visita del re di Gran Bretagna a Parigi", "Salle des Fetes, Eliseo",
    "Bisque d'Ecrevisses; La Poule au Pot; Cassolettes Pompadour; Truite Saumonee a la Parisienne; Jambon d'York au Xeres; Caisses de Foie gras aux Truffes; Poulets nouveaux au Cary; Sorbets; Canetons rotis a l'Orange; Chaud-froid de Vanneaux en Bellevue; Salade Nicoise; Asperges d'Argenteuil sauce Mousseline; Morilles Demi-Glace; Ananas a la Royale; Glace Moka; Petits Condes",
    "", P["loubet"], "Nessun vino sul menu.")
add("Francia", "1905-06-03", "Presidente Emile Loubet (ospitante non scritto)", "Re Alfonso XIII di Spagna",
    "Colazione militare all'Eliseo durante la visita del re di Spagna", "Palazzo dell'Eliseo, Parigi",
    "Melon glace au Porto; Truite Saumonee au Vin du Rhin; Filet de Boeuf a la Massena; Supremes de Ris de Veau a la Marechale; Canard a la Talleyrand; Granite a la Mandarinette; Sorbets au Kirsch; Poularde truffee; Jambon paille au Vin de Champagne; Salade Danicheff; Asperges d'Argenteuil sauce Mousseline; Fonds d'Artichauts a l'Italienne; Timbale de Fruits glaces au Marasquin; Bombe Nelusko; Conques feuilletees",
    "Grand Xeres 1830; Chablis Moutonne en carafes; Saint-Julien en carafes; Champagne en carafes; Chateau Latour Blanche 1890; Chateau Laffitte 1877; Mouton Rothschild 1875; Chambertin 1874; Champagne Heidsieck Dry Monopol 1898",
    P["loubet"])
add("Francia", "1905-06-04", "Ministero degli Esteri francese (ospitante non scritto)", "Re Alfonso XIII di Spagna",
    "Cena al Quai d'Orsay durante la visita del re di Spagna", "Palazzo degli Affari Esteri, Parigi",
    "Ox-Tail a la Francaise; Creme de Volaille; Cantaloups frappes; Truites argentees des Lacs a la Maconnaise; Jambons truffes Brillat-Savarin; Ris de Veau Sevigne; Noisettes de Pauillac Vert-Pre; Queues d'Ecrevisses en Pyramide; Granites a l'Alicante; Marquise au Clicquot; Chapons de la Bresse a la Perigourdine; Truffes au Marsala; Supreme de Foie gras Toulousaine; Salade Potel; Petits Pois de Clamart au Beurre d'Isigny; Croute aux Fruits Parisienne; Glace Succes; Condes; Dessert",
    "Amontillado sec; Sauternes en carafes; Saint-Emilion en carafes; Saint-Marceaux en carafes; Chateau Yquem Lur Saluces 1893; Chateau Lafite 1875; Romanee Conti 1885; Pommery Greno 1885",
    P["loubet"])
add("Francia", "1905-10-24", "Emile Loubet, presidente della Repubblica (cena in ambasciata, a Madrid)", "Re Alfonso XIII di Spagna",
    "Cena di ricambio a Madrid, ambasciata di Francia", "Ambasciata di Francia, Madrid",
    "Consomme a l'Infante; Creme Printaniere; Cassolettes a la Maintenon; Saumon braise a l'Ancienne; Selle de Veau a la Russe; Canards Rouennais Bigarade; Foie gras en croute; Sorbets au Kirsch; Punch a la Romaine; Dindonneaux truffes; Cailles en chaufroid; Salade Metternich; Petits Pois a la Francaise; Celeri a la Castillane; Glace Dauphine; Feuilles de Palmiers; Pailles au Parmesan",
    "Tisane de Champagne; Porto dore; Chateau Yquem 1890; Chateau Mouton Rotschild 1878; Richebourg 1884; Champagne Pommery",
    P["loubet"])
add("Francia", "1905-11-24", "Maurice Rouvier, presidente del Consiglio, e signora", "Re Carlo I del Portogallo",
    "Cena al Quai d'Orsay durante la visita del re del Portogallo", "Ministero degli Affari Esteri, Parigi",
    "Creme de Laitue Brunoise; Bouchees aux crevettes; Croustade a la Lucullus; Barbue a la Chambord; Filet de Boeuf Richelieu; Poulardes a la Brabanconne; Jambon d'York au Porto; Epinards au Veloute; Punch a la Romaine Granites au Clicquot; Faisans flanques de Cailles; Homards en Belle Vue; Aspic de Foie gras Salade Russe; Haricots verts Maitre d'hotel; Cardons a la Moelle; Nelusko glace; Dessert",
    "Madere 1848; Chateau Margaux 1877; Chateau La Tour Blanche 1878; Musigny 1878; Pommery et Greno",
    P["loubet"], "Il capo del governo e' l'ospitante, non il presidente.")
add("Francia", "1906-07-10", "Citta' di Parigi (presidente Fallieres nella cornice della visita)", "Re Sisowath del Cambogia",
    "Banchetto all'Hotel de Ville", "Hotel de Ville, Parigi",
    "Cantaloups frappes; Turbans de Homards a l'Indienne; Jambons d'York Forestiere; Carre de Pre-Sale a l'Orientale; Surprises du Perigord au Xeres; Granites a la Cerise; Dindonneaux de Houdan a la Broche; Pains de Canetons Lucullus; Salade; Haricots Verts aux Veloutes; Glace Asiatique; Dessert",
    "Chablis en Carafes; Macon en Carafes; Champagne en Carafes; Chateau Leoville 1891; Moet et Chandon Frappe",
    P["fallieres"], aff="bassa")
add("Francia", "1907-05-27", "Armand Fallieres, presidente della Repubblica (ospitante dedotto)", "Re Haakon VII e regina Maud di Norvegia",
    "Cena all'Eliseo durante la visita di Stato dei sovrani norvegesi", "Palazzo dell'Eliseo, Parigi",
    "Melon frappe; Consomme Theodora; Creme de volaille a l'ancienne; Truite saumonee au vin du Rhin; Poulets de grain a la Parisienne; Selles de pre-sale Forestiere; Foies gras frais glace au Xeres; Granit a l'orange; Sorbets au kummel; Dindonneaux truffes; Jambons d'York au Champagne; Salade Gauloise; Asperges d'Argenteuil sauce creme; Poires Crassanes; Friandises; Dessert",
    "Mumm Cordon Rouge 1898", P["fallieres"])
add("Francia", "1907-05-29", "Armand Fallieres, presidente della Repubblica (ospitante dedotto)", "Re Haakon VII e regina Maud di Norvegia",
    "Colazione a Versailles, Galleria delle Battaglie", "Castello di Versailles, Galerie des Batailles",
    "Hors-d'Oeuvres a la Francaise; Oeufs a la Chimay; Soles a la Joinville; Poulets de Grain Rossini; Filets de Veau a la Freneuse; Laitances de Carpe a la Diable; Mousses au Kirsch; Granites a l'Armagnac; Jambons d'York truffes au Vin du Rhin; Canetons glaces Norvegienne; Salade; Petits Pois au Beurre d'Isigny; Delices d'Abricots Trianon; Glaces Mireille; Dessert",
    "Chateau La Tour-Blanche 1894; Chablis et Thorins en carafes; Chateau-Laffitte 1875; Clos Vougeot 1887; G. H. Mumm Cordon Rouge 1898",
    P["fallieres"])
add("Francia", "1907-06-15", "Armand Fallieres e signora", "Re Federico VIII e regina di Danimarca",
    "Cena all'Eliseo durante la visita dei sovrani danesi", "Palazzo dell'Eliseo, Parigi",
    "Creme d'Ecrevisses Nantua; Consomme Valenciennes; Croustade Sevigne; Supreme de Carpes a la Chambord; Noisettes de Chezelles a la Parisienne; Poulardes Princesse; Ortolans en Chaufroid; Sorbets au Vin de Chypre; Punch a la Romaine; Pintadons truffes; Homards en Bellevue; Salade Rachel; Petits Pois a la Francaise; Fonds d'Artichauts creme Gratin; Glace Ambassadeur; Petits Palmiers; Dessert",
    "G. H. Mumm Cordon Rouge", P["fallieres"])
add("Francia", "1908-11-23", "Armand Fallieres", "Re Gustavo V e regina Vittoria di Svezia",
    "Cena all'Eliseo durante la visita dei sovrani svedesi", "Palazzo dell'Eliseo, Parigi",
    "Creme d'Ecrevisse; Consomme a la Rossini; Croustades a la Sevigne; Filets de Carpe a la Chambord; Selle d'Agneau Marie-Jeanne; Noisettes de Chevreuil Grand Veneur; Barquettes d'Ortolan en chaufroid; Sorbets au Vin de Chypre; Punch a la Romaine; Dindonneau truffe a la Broche; Langoustes en Bellevue; Salade Francillon; Cardons a la Parisienne; Champignons de Rosee; Glace Gismonda; Feuilles de Palmiers",
    "Grand Xeres 1830; Chablis Moutonne; Saint Julien; Champagne en carafes; Chateau Yquem 1889; Chateau Laffitte 1878; Chambertin 1870; G.H. Mumm cordon rouge 1900",
    P["fallieres"])
add("Francia", "1909-03-06", "Armand Fallieres", "Re Edoardo VII",
    "Cena all'Eliseo durante il passaggio del re a Parigi", "Palazzo dell'Eliseo, Parigi",
    "Huitres de Marennes; Truites Meuniere; Coeur de filet de Boeuf Richelieu; Dindonneau a la Broche; Truffes au Champagne; Foie Gras Souvaroff; Salade Rachel; Asperges de Lauris sauce Chantilly; Biscuit a la d'Estrees; Petits Palmiers",
    "Chateau Yquem 1893; Chateau Laffitte 1878; Chateau Margaux 1877; Vve Clicquot carte d'or 1899; G.H. Mumm cordon rouge 1898",
    P["fallieres"])
add("Francia", "1909-11-28", "Armand Fallieres (ospitante dedotto)", "Re Manuele II del Portogallo",
    "Cena all'Eliseo durante la visita del re del Portogallo", "Palazzo dell'Eliseo, Parigi",
    "Creme Windsor; Ox Tail Soup; Croustades a la Sevigne; Turbotin au Vin du Rhin; Noisettes de Chevreuil a la Viennoise; Selles d'Agneau Marie-Jeanne; Barquettes d'Ortolan en Chaufroid; Sorbet au Vin de Chypre; Punch a la Romaine; Dindonneaux de Houdan truffes; Jambon de Lynerik en Croute a la Gelee de Champagne; Salade Francillon; Cardons a la Parisienne; Champignons de Rosee; Glace Gismonda; Feuilles de Palmier; Dessert",
    "Porto Sandemans; Chablis Menteuse; Saint-Julien; Champagne; Chateau Yquem 1864; Mouton Rothschild 1875; Clos Vougeot 1830; G.-H. Mumm cordon rouge 1900",
    P["fallieres"])
add("Francia", "1912-06-01", "Armand Fallieres e signora", "Regina Guglielmina e principe consorte dei Paesi Bassi",
    "Cena all'Eliseo durante la visita di Stato della regina olandese", "Palazzo dell'Eliseo, Parigi",
    "Melon frappe; Creme d'Argenteuil; Consomme a la Royale; Filets de soles a la Conde; Selle de pre-sale Sevigne; Supreme de Volaille Favorite; Medaillons de foie gras Lucullus; Spooms au Cherry Brandy; Sorbets au Kirsch; Dindonneaux truffes a la broche; Jambon de Prague a la gelee de Chablis; Salade Caprice; Haricots verts au beurre; Champignons de Rosee a la Creme; Glace Primerose; Feuilletes",
    "Xeres vieux; Chablis en carafes; Saint-Julien en carafes; Champagne en carafes; Chateau Yquem 1889; Chateau Laffite 1878; Chambertin 1870; G. H. Mumm Cordon Rouge 1900",
    P["fallieres"])

# ============================================================ 1938 visita dei sovrani britannici (Lebrun)
add("Francia", "1938-07-19", "Albert Lebrun, presidente della Repubblica", "Re Giorgio VI e regina Elisabetta",
    "Cena ufficiale all'Eliseo, apertura della visita di Stato dei sovrani britannici", "Palazzo dell'Eliseo, Parigi",
    "Consomme Rubis aux Quenelles; Creme Altesse; Medaillon de Langouste a la Marigny (sul cartoncino stampato: a la Marinier); Fricandeau de Dindonneau a la Rosemonde; Petits Pois de Bordeaux a la Francaise; Delices d'Ortolans a la Rossini; Salade Vendome; Glace Copelia; Corbeilles de Fruits; Dessert",
    "Chateau Yquem 1923; Chateau Haut-Brion 1924; Chambertin 1923; Champagne Pommery brut 1928; Porto Commendador",
    P["lebrun"], "Verificato anche su un'immagine del supplemento di Paris-Soir (tre menu per le Maesta' britanniche): li' scritto 'Medaillon de langouste a la marinier' e 'Porto' senza marca; la pagina riporta 'Porto Commendador'. Menu dei cuochi Carton (Crillon), Beloeil e Guiraud (Ritz).", aff="alta")
add("Francia", "1938-07-21", "Governo francese / presidente Lebrun (ospitante non scritto sul menu)", "Re Giorgio VI e regina Elisabetta",
    "Colazione di gala nella Galleria degli Specchi, 250 invitati, servita da 92 camerieri in livrea", "Castello di Versailles, Galerie des Glaces",
    "Les Perles Fraiches de Sterlet; Le Melon Frappe; Les Delices du lac d'Annecy a la Nantua; Les Mignonnettes d'agneau Trianon; La Timbale de Cailles Farcies a la Talleyrand; Les Aiguillettes de Caneton Rouennais a la Montmorency; Salade Gauloise; Le Supreme de Poularde de Bresse au Beurre Noisette avec les Pointes d'Asperges a l'Etuvee; Les Truffes a la Mode du Perigord; La Mousse glacee Singapour; Les Peches de Montreuil Princesse; Les Frivolites",
    "Le Xeres Mackenzie Amontillado Grande Reserve; Le Chevalier-Montrachet 1926; Magnum du Chateau La Mission-Haut-Brion 1920; Hospices de Beaune Cuvee Charlotte-Dumay 1915; Le Corton-Grancey 1919; Magnum du Chateau Mouton-Rothschild 1918; Le granite au Lanson 1921; Le Chateau d'Yquem 1921; Magnum du Chateau-Latour 1904; Magnum de champagne Pol Roger 1911; Magnum de champagne G.-H. Mumm 1911; Le champagne Louis Roederer 1904; Le champagne Veuve Clicquot 1900; Le champagne Pommery 1895 (annee de naissance des souverains)",
    P["x1938"] + " (immagine 'Menus prevus' letta a mano)", "Il menu e' una delle prime vere liste di annate rare: i vini sono scelti per annate legate ai sovrani (Pommery 1895, anno di nascita). Un'altra fonte (Lyon Capitale) lo chiama cena di nove portate: sul menu e' una colazione.", aff="alta")
add("Francia", "1938-07-21", "Georges Bonnet, ministro degli Esteri, e signora", "Re Giorgio VI e regina Elisabetta (150 invitati)",
    "Cena al Quai d'Orsay", "Ministero degli Affari Esteri, Parigi",
    "Melon des Charentes frappe; Tortue Claire (sul programma: Consomme Madrilene); Truite Saumonee au Champagne; Cassolettes de Queues d'Ecrevisses; Poularde a la broche garnie d'Ortolans; Petits pois a la Francaise; Foie gras aux truffes du Perigord; Salade de Laitue; Fonds d'Artichauts au Parmesan; Glace Vendome; Corbeille de Fruits",
    "Sherry Tia Blanca; Demoiselle Montrachet 1921; Chateau Lafite 1924; Clos Vougeot 1923; Champagne Veuve Clicquot 1928; Rare old Port 1875; Grande Fine Champagne 1848",
    P["lebrun"], "Lista dalla pagina di Lebrun; il programma di Paris-Soir (immagine) ha varianti: Consomme Madrilene, Asperges d'Argenteuil, Mousse glacee Vendome, 'Cherry Tia blanc 1880', 'Chateau-Laffite 1924' e 'Grande Fine Champagne 1921' (le due letture dell'annata del cognac e dello sherry non coincidono: piano del giornale vs menu definitivo).", aff="alta", tf="archivio")
add("Francia", "1938-07-22", "Governo francese (ospitante non scritto)", "Re Giorgio VI e regina Elisabetta",
    "Colazione sul treno reale, in partenza dopo la cerimonia di Villers-Bretonneux", "Treno reale (Wagons-Lits)",
    "Homard a la Francaise Sauce Tartare; Selle d'Agneau Renaissance; Fonds d'Artichauts Colbert; Poularde a la Gelee d'Estragon; Coeurs de Laitue Maison d'Or; Peches a l'Imperatrice; Petits Fours Glaces; Corbeille de Fruits",
    "Mumm Cordon Rouge 1928; Veuve Clicquot brut 1928", P["lebrun"])
add("Francia", "1938-11-20", "Albert Lebrun", "Re Carlo II di Romania",
    "Colazione all'Eliseo durante la visita del re di Romania", "Palazzo dell'Eliseo, Parigi",
    "Langouste a la Parisienne; Cotes d'Agneau grillees aux Petits Pois; Fonds d'Artichauts au Champagne; Faisans roti sur Canape; Coeurs de Laitue Mimosa; Bombe Africaine; Dessert", "",
    P["lebrun"], "Nessun vino sul menu.")
add("Francia", "1939-04-19", "Albert Lebrun", "Re Gustavo V di Svezia",
    "Colazione all'Eliseo", "Palazzo dell'Eliseo, Parigi",
    "Bar poche sauce Tartare; Caneton Nantais a l'Orange; Asperges de Lauris sauce Mousseline; Poularde de Bresse a la Broche; Coeurs de Romaine a l'Estragon; Bombe Sarah-Bernhardt; Dessert", "",
    P["lebrun"], "Nessun vino sul menu.")
add("Francia", "1934-07-14", "Albert Lebrun", "Sultano del Marocco, gran visir e primo ministro rumeno Tatarescu",
    "Colazione all'Eliseo per il 14 luglio", "Palazzo dell'Eliseo, Parigi",
    "Melon Charentais; Saumon de la Loire froid a la Francaise; Poularde de Houdan poellee Valmondes; Petits Pois au Beurre; Caneton Rouennais froid Lamberty; Salade Mimosa; Mousse glacee aux Framboises; Dessert", "",
    P["lebrun"], "Nessun vino sul menu.")
add("Francia", "1927-10-20", "Gaston Doumergue, presidente della Repubblica", "Re Fuad I d'Egitto",
    "Cena all'Eliseo", "Palazzo dell'Eliseo, Parigi",
    "Creme Gauloise; Turbotin souffle Amiral; Poularde Turenne; Gigue de Chevreuil Saint-Hubert; Foie gras en Tortue; Salade Mimosa; Petits Pois Fermiere; Glace Pompadour; Dessert", "",
    "https://www.menustory.com/a_la_table_du_president-gaston-doumergue.html", "Nessun vino sul menu.")

# ============================================================ dopoguerra
add("Regno Unito", "1950-03-08", "Corporation of London (City di Londra)", "Vincent Auriol, presidente della Repubblica francese",
    "Cena al Guildhall durante la visita di Stato di Auriol", "Guildhall, Londra",
    "Casseroles de Homard Chablis; Supreme de Volaille Marechale; Pommes Nouvelles; Salade Beaucaire; Peches au Kirsch; Glaces; Maids of Honour; Cafe",
    "Sherry Domecq; White Burgundy Pouilly Fuisse 1947; Pomery and Greno 1943; Feueheerd Commendador; Bisquit Dubouche St Martial Grande Champagne; Liqueurs",
    P["auriol"], "Banchetto offerto dalla City, non dal re; Auriol e' ospite. Il tipo di 'White Burgundy' e' un bianco di Borgogna.")
add("Francia", "1956-06-05", "Presidente Rene Coty (ospitante non scritto)", "Re Paolo e regina Federica di Grecia",
    "Cena all'Eliseo, dopo la quale canto' la compagnia 'Les Compagnons de la Chanson' (22:00)", "Palazzo dell'Eliseo, Parigi",
    "Creme Germiny; Langouste en Belle vue; Coeur de Charolais Renaissance; Caneton glace Montmorency; Salade Rambolitaine; Fromages de France; Peches Melba; Petits Fours",
    "Traminer Grande Reserve 1953; Chateau Haut-Brion 1943; La Tache Domaine Romanee Conti 1947; Veuve Clicquot-Ponsardin 1949 en magnum",
    P["coty"])
add("Francia", "1957-04-09", "Presidente Rene Coty (menu 'offert en l'honneur de')", "Regina Elisabetta II e principe Filippo",
    "Colazione a Versailles per la visita di Stato della regina, con arie e fanfare del Sette-Ottocento della Garde Republicaine", "Castello di Versailles",
    "Cardinal des mers Armoricaine; Riz Pilaw; Coeur de Charolais Montpensier; Croustade de mousserons; Supreme de becasse Grand Siecle; Salade de Laitue; Corbeille de Carpentras; Frivolites",
    "Puligny-Montrachet les Chalumeaux 1950; Magnum du Chateau-Beychevelle 1929; Magnum Clos-Vougeot Grand Maupertuis 1945; Magnum de Champagne Charles Heidsieck 1949; Magnum de Champagne Taittinger 1949",
    P["coty"])

# ============================================================ de Gaulle
add("Francia", "1960-04-13", "Governo francese (ospitante non scritto)", "Ngo Dinh Diem, presidente del Vietnam (e personalita' vietnamite)",
    "Colazione", "Palazzo degli Affari Esteri, Parigi",
    "Bar poche sauce hollandaise; Poularde de Bresse Derby; Asperges de Lauris a l'huile; Fromages; Tarte aux fraises",
    "Hermitage 1949; Cotes Roties 1949; Mumm Cordon Rouge 1952", P["degaulle"])
add("Francia", "1960-10-11", "Charles de Gaulle", "Re Bhumibol Adulyadej e regina Sirikit della Thailandia",
    "Colazione all'Eliseo durante la visita di Stato", "Palazzo dell'Eliseo, Parigi",
    "Consomme au Xeres; Homard Belle Aurore; Faisan roti Rambolitaine; Salade Grenobloise; Charlotte Segoline",
    "Riesling 1953 Domaine Muller; Chateau Corton Grancey 1947 Domaine Latour; Bollinger 1949", P["degaulle"])
add("Francia", "1961-05-25", "Charles de Gaulle", "Re Baldovino e regina Fabiola del Belgio",
    "Pranzo ufficiale al Quai d'Orsay", "Palazzo degli Affari Esteri, Parigi",
    "Vol-au-vent toulousaine; Supremes de soles au Champagne; Baron d'agneau bouquetiere; Fromages; Biscuit glace Caprice",
    "Chassagne-Montrachet 1957; Chateau Latour 1947; Pol Roger 1952 (magnum)", P["degaulle"])
add("Francia", "1961-05-26", "Charles de Gaulle", "Re Baldovino e regina Fabiola del Belgio",
    "Pranzo a Versailles", "Castello di Versailles",
    "Creme Longchamp; Oeufs en chaud-froid Cardinal; Bouquet d'ecrevisses; Turbot de Dieppe Champenoise; Asperges d'Argenteuil; Ananas givres",
    "Dom Perignon 1952", P["degaulle"])
add("Francia", "1962-10-25", "Charles de Gaulle", "Urho Kekkonen, presidente della Finlandia",
    "Pranzo di Stato", "Hotel de Lauzun, Parigi",
    "Gratin de langoustines; Riz pilaff; Selle de pre-sale rotie; Garniture Chatelaine; Poularde Jeannette; Salade Evelyne; Fromages; Framboises Melba; Feuilletes",
    "Meursault 1959; Chateau Haut-Brion 1957 (magnum); Corton 1957; Pol Roger 1953", P["degaulle"])
add("Francia", "1963-03-26", "Charles de Gaulle", "Adolfo Lopez Mateos, presidente del Messico",
    "Cena di Stato all'Eliseo", "Palazzo dell'Eliseo, Parigi",
    "Consomme nicoise; Filets de soles Normande; Caneton a l'orange; Foie gras des Landes en gelee; Parfait glace Petit Duc",
    "Gewurztraminer 1959; Chateau Lafite Rothschild 1955; Romanee-Saint-Vivant 1953; Dom Perignon 1952", P["degaulle"])
add("Francia", "1967-06-27", "Charles de Gaulle", "Cevdet Sunay, presidente della Turchia",
    "Pranzo di Stato all'Eliseo", "Palazzo dell'Eliseo, Parigi",
    "Consomme nicoise; Saumon de la Loire bearnaise; Noix de veau Chartreuse; Caneton glace Montmorency; Nougatine glacee Marigny",
    "Gewurztraminer 1964; Chateau Leoville Barton 1959; Clos des Papes 1959; Laurent-Perrier Grand Siecle 1961", P["degaulle"])

# ============================================================ Pompidou
G = "Georges Pompidou"
E = "Palazzo dell'Eliseo, Parigi"
add("Francia", "1969-07-22", G, "Philibert Tsiranana (Madagascar) e Albert-Bernard Bongo", "Pranzo/cena all'Eliseo", E,
    "Bar braise Mariniere; Carre de veau Forestiere; Riz mascotte; Salade; Sorbet a la framboise",
    "Chevalier-Montrachet 1961; Chateau Lafite 1957; Dom Perignon 1961", P["pompidou"])
add("Francia", "1969-12-05", G, "Regina Margrethe II di Danimarca e principe Henrik", "Cena di Stato", E,
    "Turbot grille sauce Bearnaise; Selle d'agneau Vert-Pre; Petits legumes; Salade; Fromages; Nougatine Chantilly; Compote de fraises; Fruits",
    "Meursault-Genevrieres 1964; Chateau Ausone 1959; Dom Perignon 1961", P["pompidou"])
add("Francia", "1970-01-12", G, "Re Faysal dell'Arabia Saudita", "Pasto ufficiale", E,
    "Bar braise Mariniere; Selle d'agneau Choisy; Riz Mascotte; Salade; Fromages; Vacherin glace a la vanille sauce framboise; Fruits",
    "Corton Charlemagne 1964; Chateau Petrus 1962; Laurent Perrier Grand Siecle", P["pompidou"], "Il re e' musulmano: la pagina elenca comunque i vini serviti (menu originale).")
add("Francia", "1970-02-02", G, "Re Hassan II del Marocco", "Pasto ufficiale", E,
    "Turbot poche sauce Bearnaise; Baron de Pauillac roti; Riz Mascotte; Fromages; Ananas voile; Fruits",
    "Riesling Clos St Hune 1966; Chateau Pichon Lalande 1957; Laurent Perrier Grand Siecle", P["pompidou"])
add("Francia", "1970-05-22", G, "Philibert Tsiranana, presidente del Madagascar", "Pasto ufficiale", E,
    "Rougets farcis Antiboise; Cote de boeuf grillee aux herbes; Jardiniere de legumes; Salade; Fromages; Vacherin glace aux noisettes; Fruits",
    "Puligny-Montrachet 1966; Cos d'Estournel 1955; Taittinger Comtes de Champagne 1961", P["pompidou"])
add("Francia", "1970-09-04", G, "Hamani Diori (Niger) e Hubert Maga (Dahomey)", "Pasto ufficiale", E,
    "Turbot grille sauce Bearnaise; Selle d'agneau Choisy; Haricots verts Maitre d'Hotel; Salade; Fromages; Sorbet framboise; Fruits",
    "Gewurztraminer 1964; Chateau Margaux 1960; Dom Ruinart 1962", P["pompidou"])
add("Francia", "1970-09-07", G, "Ahmadou Ahidjo, presidente del Camerun", "Pasto ufficiale", E,
    "Saumon fume; Carre de veau Forestiere; Epinards a la creme; Salade; Fromages; Creme glacee a la vanille sauce framboise; Fruits",
    "Riesling 1967; Cos d'Estournel 1959; Pol Roger 1964", P["pompidou"])
add("Francia", "1970-10-23", G, "Josip Broz Tito, presidente della Iugoslavia", "Cena di Stato", E,
    "Foie gras du Perigord; Selle d'agneau Vert-Pre; Petits legumes; Salade; Fromages; Ananas voile; Fruits",
    "Chateau Rieussec 1945; Chateau Margaux 1957; Dom Perignon 1962", P["pompidou"])
add("Francia", "1970-11-04", G, "Moussa Traore, presidente del Mali", "Pasto ufficiale", E,
    "Supremes de turbot grilles sauce Hollandaise; Gigot d'agneau roti; Petits legumes; Salade; Fromages; Creme glacee vanille sauce framboise; Fruits",
    "Meursault Charmes 1967; Chateau Lafite Rothschild 1962; Laurent Perrier Grand Siecle", P["pompidou"])
add("Francia", "1970-11-09", G, "Albert-Bernard (Omar) Bongo, presidente del Gabon", "Pasto ufficiale", E,
    "Saumon fume; Gigot d'agneau roti; Petits legumes; Salade; Fromages; Glace pralinee; Fruits",
    "Chevalier Montrachet 1962; Chateau Margaux 1960; Taittinger Comtes de Champagne 1961", P["pompidou"])
add("Francia", "1970-12-14", G, "Re Hussein di Giordania", "Pasto ufficiale", E,
    "Supremes de turbot grilles sauce Hollandaise; Poularde farcie Gatinaise; Haricots verts Maitre d'Hotel; Coeurs de laitues; Fromages; Nougatine glacee aux noisettes; Fruits",
    "Meursault Charmes 1967; Chateau Margaux 1960; Dom Perignon 1962", P["pompidou"])
add("Francia", "1971-10-04", G, "Sangoule Lamizana, presidente dell'Alto Volta", "Pasto ufficiale", "Palazzo del Grand Trianon, Versailles",
    "Foie gras du Perigord; Croustades de fruits de mer Bretonne; Selle d'agneau Choisy; Haricots verts Maitre d'Hotel; Coeurs de laitues; Fromages; Nougatine glacee aux framboises",
    "Chateau Suduiraut 1966; Puligny-Montrachet 1966; Chateau Cheval Blanc 1957; Charles Heidsieck 1964", P["pompidou"])
add("Francia", "1971-12-06", G, "Etienne Eyadema, presidente del Togo", "Pasto ufficiale", "Palazzo del Grand Trianon, Versailles",
    "Foie gras du Quercy; Croutes de soles Cherbourgeoise; Poularde farcie aux morilles; Petits legumes; Coeurs de laitues; Fromages; Souffle glace aux noisettes",
    "Chateau Climens 1964; Chablis Premier Cru 1969; Chateau Lafite 1957; Laurent Perrier Grand Siecle", P["pompidou"])
add("Francia", "1973-05-14", G, "Re Faysal dell'Arabia Saudita", "Pasto ufficiale", "Palazzo del Trianon, Versailles",
    "Consomme printanier; Saumon de la Loire braise; Baron de Pauillac Vert-Pre; Jardiniere de legumes; Coeurs de laitues; Fromages; Framboises glacees Trianon; Jus de fruits",
    "Corton Charlemagne 1969; Chateau Gruaud-Larose 1962; Lanson 1969", P["pompidou"])

# ============================================================ Giscard d'Estaing
G = "Valery Giscard d'Estaing"
add("Francia", "1974-06-24", G, "Scia Mohammad Reza Pahlavi e imperatrice Farah dell'Iran", "Cena di Stato a Versailles", "Castello di Versailles",
    "Foie gras des Landes; Ris de veau aux morilles; Caneton Montmorency; Pommes Dauphine; Coeurs de laitues; Fraises des bois glacees Trianon",
    "Chateau d'Yquem 1966; Puligny-Montrachet 1971; Chateau Petit Village 1964; Dom Perignon 1966", P["giscard"])
add("Francia", "1975-10-27", G, "Emiro Khalifa bin Hamad Al Thani del Qatar", "Cena all'Eliseo", E,
    "Consomme aux profiteroles; Filets de soles Urbain Dubois; Baron de Pauillac Armenonville; Pommes moulees Savoyarde; Salade d'endives au citron; Fromages; Mousseline au chocolat sauce a la vanille",
    "Jus de fruits; Puligny-Montrachet 1971 H. Boillot; Chateau l'Angelus 1959; Taittinger Comtes de Champagne 1969", P["giscard"])
add("Francia", "1977-04-13", G, "Juvenal Habyarimana e signora (Ruanda)", "Cena all'Eliseo", E,
    "Turban de soles Urbain Dubois; Pintadeaux farcis aux cepes; Pommes gratinees Savoyarde; Salade panachee; Fromages; Tourte glacee a la vanille sauce pralinee",
    "Tokay d'Alsace 1973 Hugel; Chateau Corton-Grancey 1966 L. Latour; Lanson 1971", P["giscard"])
add("Francia", "1977-06-21", G, "Kenneth Kaunda, presidente dello Zambia", "Colazione all'Eliseo", E,
    "Belles d'Argenteuil sauce creme aux herbes; Poularde sautee au curry; Riz nature et pommes en l'air; Coeurs de laitues; Fromages; Souffle glace aux pralines",
    "Vouvray Clos du Bourg 1971; Chateau Talbot 1964", P["giscard"])
add("Francia", "1977-08-17", G, "Hassan Gouled, presidente di Gibuti", "Cena all'Eliseo", E,
    "Consomme en gelee Madrilene; Feuillete aux truffes; Turbot braise Grandgousier; Pommes a la menthe; Salade; Fromages; Vacherin glace groseille; Jus de fruits",
    "Meursault Genevrieres 1973; Chateau Talbot 1964", P["giscard"])
add("Francia", "1977-10-26", G, "Emiro Khalifa bin Hamad Al Thani del Qatar", "Colazione all'Eliseo", E,
    "Royales de St-Pierre a la Parisienne sauce au caviar; Aiguillettes de caneton au Margaux; Panache de champignons aux herbes; Salade Argenteuil; Fromages; Tourte glacee aux noisettes sauce au pralin",
    "Jus de fruits; Riesling Clos Ste Hune; Nuits St-Georges 1972", P["giscard"], "Per Riesling Clos Sainte-Hune la pagina non indica l'annata.")
add("Francia", "1978-05-18", G, "Leopold Sedar Senghor e signora (Senegal)", "Cena all'Eliseo", E,
    "Foie gras de Sarlat en piece; Mousse de saumon fourree aux ecrevisses; Pintadeau farci a la pistache; Flan de pommes aux raisins; Coeurs de laitues aux herbes; Framboises glacees Trianon",
    "Chateau de Rayne Vigneau 1971; Chassagne-Montrachet 1973; Chateau la Gaffeliere 1967; Champagne Philipponnat 1971", P["giscard"])
add("Francia", "1978-05-22", G, "Capi di Stato africani alla Conferenza franco-africana (circa 20)", "Cena all'Eliseo", E,
    "Escalopes de St-Pierre Floralie sauce Isigny aux herbes; Poulardes de Bresse farcies Gatinaise; Fricassee de champignons; Salade panachee mimosa; Fromages; Charlotte aux Williams",
    "Jus de fruits; Clos blanc de Vougeot 1976; Chateau l'Angelus 1961; Taittinger Comtes de Champagne 1970", P["giscard"])
add("Francia", "1978-05-23", G, "Capi di Stato africani alla Conferenza franco-africana", "Colazione a Versailles", "Castello di Versailles",
    "Foie gras en corbeille; Filets de sole Urbain Dubois; Pintadeau Forestiere; Cepes et pommes Noisettes; Salade de saison; Vacherin Lyonnais",
    "Jus de fruits; Chateau Suduiraut 1967; Puligny-Montrachet 1971; Chateau Bourgneuf 1966; Veuve Clicquot Ponsardin 1971", P["giscard"])
add("Francia", "1978-05-29", G + " e signora", "Re Khaled dell'Arabia Saudita", "Cena di Stato a Versailles", "Castello di Versailles",
    "Foie gras frais du Perigord; Saumon glace en Bellevue; Coeurs de filet de boeuf en feuillete sauce Perigueux; Gratin Forezien; Coeur de laitues aux pointes d'asperges; Charlotte Trianon coulis de fraise",
    "Tokay d'Alsace 1973; Hermitage blanc 1976; Chateau Gruaud-Larose 1964; Laurent Perrier Grand Siecle", P["giscard"])
add("Francia", "1978-07-11", G, "Mohamed Siad Barre, presidente della Somalia", "Colazione all'Eliseo", E,
    "Brioches d'oeufs brouilles aux langoustines; Selle d'agneau en persillade Vert-Pre; Jardiniere de legumes nouveaux; Salade de laitue et pulpe de tomates; Fromages; Sorbet a la fraise des bois",
    "Jus de fruits; Tokay d'Alsace 1973; Chateau Talbot 1970", P["giscard"])
add("Francia", "1978-07-20", G + " e signora (cena in ambasciata, a Lisbona)", "Antonio Ramalho Eanes e signora (Portogallo)", "Cena offerta durante la visita in Portogallo",
    "Ambasciata di Francia, Lisbona",
    "Foie gras du Perigord; Bar grille au fenouil; Selle d'agneau Vert-Pre; Bouquetiere de legumes; Salade de saison; Charlotte marbree",
    "Chateau Lafaurie-Peyraguey 1975; Corton Charlemagne 1971 Latour; Chateau Gruaud-Larose 1970; Taittinger Comtes de Champagne 1970", P["giscard"])
add("Francia", "1978-11-14", G, "Daniel arap Moi, presidente del Kenya", "Colazione all'Eliseo", E,
    "Royales de St-Pierre Cancalaise; Baron d'agneau a la Maraichere; Chartreuse de choux-fleurs; Laitues aux fines herbes; Fromages; Saint-Honore",
    "Clos blanc de Vougeot 1976; Chateau l'Angelus 1961; Mumm Cordon Rouge 1971", P["giscard"])
add("Francia", "1978-12-11", G + " e signora", "Re Hussein e regina Noor di Giordania", "Cena a Versailles", "Palazzo del Trianon, Versailles",
    "Lobe de foie gras des Landes truffe; Selle d'agneau rotie en persillade; Bergere de legumes; Salade aux herbes; Fromages; Nougatine de vanille aux marrons glaces",
    "Jus de fruits; Chateau Suduiraut 1967; Chateau Gruaud-Larose 1964; Taittinger Comtes de Champagne 1970", P["giscard"])
add("Francia", "1979-03-23", G, "William Tolbert, presidente della Liberia (scritto 'Colbert' sulla pagina)", "Colazione ufficiale", "Parigi (sede non scritta)",
    "Oeufs poches Parisienne aux langoustines; Fricassee de turbot et St-Jacques aux fines herbes; Jardiniere de legumes nouveaux; Fromages; Souffle glace aux noisettes",
    "Vin nature de Champagne; Arbois 1970; Champagne Rene Lalou 1973", P["giscard"])
add("Francia", "1979-06-01", G, "Siaka Stevens, presidente della Sierra Leone", "Colazione all'Eliseo", E,
    "Oeufs poches Argenteuil; Loup farci aux anchois; Pommes a la menthe; Fromages; Bombe Maris-Louise",
    "Domaine de Chevalier 1973; Beaune Clos des Feves 1969; Dom Ruinart 1971", P["giscard"])
add("Francia", "1980-06-16", G + " e signora", "Re Carlo XVI Gustavo e regina Silvia di Svezia", "Cena a Versailles", "Castello di Versailles",
    "Asperges de Lauris; Loup farci aux bulbes de fenouil sauce Champagne; Baron d'agneau de lait a la Ferney; Haricots verts pommes croquettes; Salade Romaine a la Ciboulette; Charlotte aux framboises Reine Christine",
    "Chevalier-Montrachet 1976; Chateau Lafite-Rothschild 1966; Dom Ruinart 1971", P["giscard"])
