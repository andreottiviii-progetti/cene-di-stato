# -*- coding: utf-8 -*-
"""Giro 3, fonti_trasversali, lotto 2: Kremlino sovietico (New East Archive), Vaticano, Breslau, Svezia, Belgio, Russia 2025."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from giro3_fonti_trasversali_dati1 import v, RM  # noqa: E402

MENU = []

NE = "https://www.new-east-archive.org/features/show/4404/national-taste-cold-war-political-leaders-khrushchev-brezhnev-gorbachev"
NOTA_NE = ("[aperta] New East Digital Archive, articolo 'National taste: Cold War political leaders' (menu del Cremlino riprodotti). "
           "Nessuna bevanda alcolica stampata: solo caffe', te', frutta. Attenzione: la fonte indica Krusciov come ospitante dei pasti del 1966-71, "
           "ma Krusciov fu deposto nel 1964, quindi l'ospitante e' probabilmente Breznev/Kosygin/Podgorny: ospitante scritto 'dirigenza sovietica'. ")

kremlin = [
    ("1966-07-20", "Re Hassan II del Marocco", "Colazione per il re del Marocco",
     ["Caviale nero e rosso con limone e burro", "Assortimento di pesce", "Roast beef con salsa piccante", "Insalata",
      "Crema di funghi", "Salmone alla orientale", "Agnello alla marocchina", "Verdure fresche", "Torta all'ananas a strati"], ""),
    ("1968-04-29", "Presidente jugoslavo Josip Broz Tito", "Cena per il presidente della Iugoslavia",
     ["Caviale", "Rasstegai (pasticcini di pesce)", "Granchi freschi con assortimento di pesce", "Fagiano arrosto con frutta",
      "Insalata primaverile", "Borscht di Mosca o crema di asparagi", "Trota al vapore con champignon",
      "Schnitzel di tacchino con verdure", "Gelato alla frutta"], "Te', caffe', mandorle, frutta. "),
    ("1970-06-30", "Presidente della Repubblica Araba Unita Gamal Abdel Nasser", "Ricevimento per il presidente della RAU",
     ["Caviale", "Coulibiac", "Assortimento di pesce", "Vitello farcito", "Insalata", "Zuppa di sterlet", "Zuppa di sottaceti alla Leningrado",
      "Salmone atlantico con salsa piccante", "Spiedini di agnello", "Gelato alla fragola"], ""),
    ("1971-10-12", "Presidente egiziano Anwar Sadat", "Ricevimento per il presidente dell'Egitto",
     ["Caviale", "Pane kolach con pesce", "Assortimento di pesce", "Assortimento di selvaggina e pollame", "Insalata",
      "Borscht leggero con crostini piccanti", "Crema di granchio", "Storione al forno", "Sella di agnello su riso", "Baked Alaska"], ""),
    ("1972-06-27", "Presidente cubano Fidel Castro", "Cena per il presidente di Cuba",
     ["Caviale", "Coulibiac con vyaziga", "Salmone atlantico in gelatina con gamberoni", "Filetto con strati di vitello",
      "Insalata con cetrioli leggermente sotto sale", "Brodo con crespelle", "Spiedino di storione stellato",
      "Agnello arrosto con verdure", "Plombir ai mirtilli rossi"], ""),
    ("1973-06-23", "Presidente degli Stati Uniti Richard Nixon", "Cena per il presidente degli Stati Uniti",
     ["Caviale (con burro)", "Coulibiac con funghi", "Assortimento di mare (granchio, ostriche, balyk, salmone atlantico, salmone, gamberoni)",
      "Uccelli di bosco (gallo cedrone, pernice, fagiano, quaglia)", "Cetrioli e pomodori freschi", "Cetrioli leggermente sotto sale",
      "Borscht con pampushka", "Solyanka di storione", "Storione stellato con champignon", "Stufato russo di carne e patate", "Mousse di fragole"],
     "Caffe', te', frutta, biscotti. DATA DUBBIA: il 23 giugno 1973 Breznev era in visita negli Stati Uniti; l'evento vero (Mosca? San Clemente?) non e' chiaro. "),
    ("1975-06-23", "Re Baldovino del Belgio", "Ricevimento per il re del Belgio",
     ["Caviale", "Rasstegai", "Assortimento di pesce", "Piatto di pernice con frutta e mirtilli rossi", "Insalata",
      "Crema di porcini", "Trota con champignon", "Petto di tacchino con mele al forno"], ""),
    ("1976-01-21", "Segretario di Stato USA Henry Kissinger", "Cena per il segretario di Stato americano",
     ["Caviale", "Rasstegai", "Lamprede in salsa di senape", "Assortimento di carni", "Verdure fresche", "Crema di funghi",
      "Spiedino di storione", "Roast beef", "Insalata di arance"], ""),
    ("1988-05-30", "Presidente degli Stati Uniti Ronald Reagan", "Cena per il presidente degli Stati Uniti (vertice di Mosca)",
     ["Caviale", "Pasticcini rasstegai", "Pesce assortito", "Filetto di tacchino farcito al limone con frutta", "Zuppa di pesce alla Suzdal",
      "Crema di asparagi", "Lucioperca al forno con polpa di granchio", "Lombata di vitello stufata con verdure", "Parfait di crema alla frutta con noci"],
     "Te', caffe', frutta, dolci. "),
]
for data, ospite, occ, piatti, extra in kremlin:
    MENU.append({
        "paese": "Unione Sovietica", "data": data,
        "ospitante": "Dirigenza sovietica (la fonte scrive Krusciov o Breznev; per il 1988 Gorbaciov)",
        "ospite": ospite, "occasione": occ, "luogo": "Cremlino, Mosca (sede dedotta dalla serie)",
        "piatti": piatti, "vini": [],
        "fonti": [NE], "tipo_fonte": "archivio", "affidabilita": "media",
        "note": NOTA_NE + extra + "Piatti tradotti dall'inglese del sito.",
    })

MENU.append({
    "paese": "Russia", "data": "2025-05-08",
    "ospitante": "Presidente Vladimir Putin",
    "ospite": "Capi di Stato e di governo di una trentina di paesi (80o anniversario della Vittoria)",
    "occasione": "Ricevimento/banchetto al Cremlino per il Giorno della Vittoria",
    "luogo": "Cremlino, Mosca",
    "piatti": [
        "Insalata di granchio con fragole", "Borscht classico con vitello",
        "Zuppa di pesce della Carelia con ravioli di storione e caviale di storione e luccio",
        "Filetti di ippoglosso con verdurine miniatura", "Medaglioni di cervo con funghi di bosco",
        "Anatra caramellata con asparagi", "Torta di mele con gelato alla vaniglia e sorbetto di camemoro",
    ],
    "vini": [v("Vini della Crimea e della Russia meridionale (regione del Kuban), etichette non indicate", None, None, "altro", "Russia", "Crimea / Kuban")],
    "fonti": ["https://tass.com/society/1955235"],
    "tipo_fonte": "stampa", "affidabilita": "media",
    "note": "[aperta] TASS (agenzia ufficiale russa), articolo datato 'Mosca, 8 maggio' senza anno: dall'80o anniversario della Vittoria si deduce il 2025. Nessuna etichetta di vino. Fonte di Stato: tono celebrativo.",
})

MENU.append({
    "paese": "Vaticano", "data": "1903-03-02",
    "ospitante": "Papa Leone XIII",
    "ospite": "Oltre 50 cardinali (e probabilmente principi ospiti a Roma per il giubileo)",
    "occasione": "Cena per il giubileo d'argento del pontificato, la sera prima della messa del 3 marzo",
    "luogo": "Palazzo Apostolico, Citta' del Vaticano",
    "piatti": [
        "Potage Balzac", "Timbales Milanaise", "Filet de boeuf Gladiateur", "Poulardes aux truffes",
        "Delices de becasses a la gelee", "Petits pois a la Francaise", "Cailles farcies sur croutons",
        "Pate de Colmar (tartine di acciughe)", "Glace Plombiere",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/copy-of-royal-menus-veiii-1905-pr"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Menu datato 2 marzo 1903. Nessun vino stampato; la pagina dice solo che il vino abituale del papa era un Bordeaux fornito da suore della Gironda (non legato a questa cena).",
})

MENU.append({
    "paese": "Germania", "data": "1906-09-07",
    "ospitante": "Kaiser Guglielmo II e imperatrice Augusta Vittoria",
    "ospite": "Winston Churchill (allora sottosegretario alle Colonie) e la delegazione britannica, con il duca di Connaught",
    "occasione": "Pranzo reale (Koenigliche Mittagstafel) dopo le manovre militari vicino a Breslavia",
    "luogo": "Palazzo Reale, Breslavia (Wroclaw)",
    "piatti": [
        "Mecklenburgische Suppe (crema di cavolfiore)", "Steinbutten (rombo)", "Gedaempfte Rinderstuck mit Gemuese",
        "Frische Gaensleber en Bellevue (fegato d'oca in gelatina di porto)", "Rehschnitten auf Ungarische Art (capriolo alla paprika)",
        "Poularden in Gallert, Salat", "Haselnussbombe", "Kaesestangen",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/kaisers-11/7"],
    "tipo_fonte": "collezione/asta", "affidabilita": "media",
    "note": "[aperta] " + RM + ". Nessun vino ne' bevanda stampata (il porto e' solo nella gelatina).",
})

MENU.append({
    "paese": "Svezia", "data": "1897-09-19",
    "ospitante": "Re Oscar II e regina Sofia",
    "ospite": "Principe ereditario (futuro Gustavo V) e principessa ereditaria Vittoria, per l'anniversario di nozze",
    "occasione": "Colazione per i 25 anni di regno del re e l'anniversario degli eredi (la pagina e' incoerente sul festeggiato)",
    "luogo": "Palazzo Reale, Stoccolma",
    "piatti": [
        "Consomme en tasses et canapes", "Oeufs mignons (uova d'anatra su ragu' di piselli e tartufo in fondo di carciofo)",
        "Selle de pre-sale bordelaise", "Cotelettes Pajarsky, salade", "Souffle de pommes", "Dessert",
    ],
    "vini": [],
    "fonti": ["https://www.royal-menus.com/copy-of-royal-menus-hofburg-1869-1"],
    "tipo_fonte": "collezione/asta", "affidabilita": "bassa",
    "note": "[aperta] " + RM + ". La pagina con nome 'hofburg-1869' contiene in realta' questo menu svedese del 1897. Banchetto di famiglia reale, non di Stato. Nessun vino.",
})

MENU.append({
    "paese": "Belgio", "data": "2024-10-15",
    "ospitante": "Re Filippo e regina Matilde del Belgio",
    "ospite": "Presidente Emmanuel Macron e signora Brigitte Macron",
    "occasione": "Cena offerta dai sovrani belgi durante la loro visita di Stato in Francia, attorno alla mostra 'Surrealismo'",
    "luogo": "Centre Pompidou, Parigi",
    "piatti": [],
    "vini": [v("Bollicine Le Chant d'Eole (spumante belga)", "Le Chant d'Eole", None, "spumante", "Belgio", None)],
    "fonti": ["https://www.parismatch.be/lifestyle/food/2024/10/15/incroyable-des-bulles-belges-servies-lors-dun-diner-pendant-la-visite-detat-du-roi-philippe-et-de-la-reine-mathilde-en-france-EUUZ7UE7YNE5XFPAF5ZB6VTJFA/"],
    "tipo_fonte": "cantina", "affidabilita": "media",
    "note": "[aperta] Paris Match Belgique (15/10/2024) su annuncio della cantina Le Chant d'Eole. Nessun piatto nell'articolo. Interessa come caso di cantina che comunica 'servito alla cena di Stato': l'altro lato di una visita di Stato (qui e' il paese ospite che offre la cena nel paese visitato).",
})
