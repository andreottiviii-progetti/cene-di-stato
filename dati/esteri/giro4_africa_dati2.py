# -*- coding: utf-8 -*-
# Giro 4 Africa, dati 2: cene date da paesi non africani a capi di Stato africani (vertici).
def V(vino, cantina, annata, tipo, paese, regione): return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo, "paese_vino": paese, "regione_vino": regione}
MENU = [
 {
  "paese": "Stati Uniti", "data": "2014-08-05",
  "ospitante": "Barack Obama, presidente degli Stati Uniti, e Michelle Obama",
  "ospite": "50 capi di Stato e di governo africani e il presidente della Commissione dell'Unione Africana (circa 400 invitati)",
  "occasione": "Cena del vertice Stati Uniti-Africa (U.S.-Africa Leaders Summit), con concerto di Lionel Richie",
  "luogo": "Grande tenda sul South Lawn, Casa Bianca, Washington",
  "piatti": [
   "Chilled spiced tomato soup, socca crisps, coriander oil and micro cilantro (zuppa fredda speziata di pomodoro, cracker di farina di ceci, olio al coriandolo)",
   "Chopped farmstand vegetable salad, soured cream dressing, crispy onions, pumpkinseed vinaigrette (insalata tritata di verdure dell'orto, salsa di panna acida, cipolle croccanti, vinaigrette ai semi di zucca)",
   "Grilled dry-aged beef, chermoula and crispy plantains; braised summer greens; sweet potatoes; coconut milk (manzo frollato alla griglia con chermoula e platano fritto, verdure estive brasate, patate dolci, latte di cocco)",
   "Cappuccino fudge cake, Madagascar vanilla scented papaya, salted caramel sauce (torta fudge al cappuccino, papaya alla vaniglia del Madagascar, salsa al caramello salato)"
  ],
  "vini": [
   V("Sauvignon Blanc 'Napa Valley'", "Black Coyote (Ernest Bates, ora Vanessa Robledo)", 2013, "bianco", "Stati Uniti", "California (Napa Valley)"),
   V("Pinot Noir 'Las Alturas'", "Vision Cellars (Mac McDonald)", 2010, "rosso", "Stati Uniti", "California (Santa Lucia Highlands)"),
   V("Brut 'Monticello'", "Thibaut-Janisson", None, "spumante", "Stati Uniti", "Virginia")
  ],
  "fonti": [
   "http://media.npr.org/documents/2014/aug/menu.pdf",
   "https://www.npr.org/sections/thesalt/2014/08/05/337998149/obama-hosts-white-house-dinner-for-african-heads-of-state",
   "https://www.decanter.com/wine-news/opinion/the-editors-blog/obama-promotes-african-american-winemakers-at-summit-7888"
  ],
  "tipo_fonte": "ufficiale", "affidabilita": "alta",
  "note": "Programma ufficiale della Casa Bianca (PDF diffuso da NPR), letto io: sostituisce le prime informazioni di stampa (NPR parlava di wagyu e di sole due vini; il cartoncino dice manzo frollato alla griglia e aggiunge un terzo vino, lo spumante della Virginia). Decanter conferma le due cantine di proprietà afroamericana (Black Coyote e Vision Cellars) scelte per il vertice. Cena a tavoli per circa 400 invitati, con 50 capi di Stato africani e il presidente della Commissione UA; concerto di Lionel Richie. [aperta]"
 },
]

MENU += [
 {
  "paese": "Stati Uniti", "data": "1994-10-04",
  "ospitante": "Bill Clinton, presidente degli Stati Uniti, e Hillary Rodham Clinton",
  "ospite": "Nelson Mandela, presidente del Sudafrica (con la figlia Zindzi Mandela-Hlongwane)",
  "occasione": "Cena di Stato per il primo presidente nero del Sudafrica, seguita da un concerto di Whitney Houston nel Giardino delle Rose",
  "luogo": "East Room, Casa Bianca, Washington",
  "piatti": [
   "Layered late summer vegetables with lemongrass and red curry (verdure di fine estate a strati, citronella e curry rosso)",
   "Halibut with sesame crust, carrot juice broth (halibut in crosta di sesamo, brodo di succo di carota)",
   "Bibb endive and watercress with New York wild ripened cheese (indivia Bibb e crescione con formaggio stagionato di New York)",
   "Granadilla sherbet, lychees and raspberries, apple sabayon, cookies (sorbetto di granadilla, litchi e lamponi, zabaione di mele, biscotti)"
  ],
  "vini": [
   V("Viognier", "Joseph Phelps", 1993, "bianco", "Stati Uniti", "California"),
   V("Chardonnay", "Peter Michael", 1991, "bianco", "Stati Uniti", "California (Sonoma)"),
   V("Tête de Cuvée", "Piper Sonoma", 1985, "spumante", "Stati Uniti", "California (Sonoma)")
  ],
  "fonti": [
   "https://www.clintonlibrary.gov/education/ceremonial-head-state",
   "https://www.clintonlibrary.gov/sites/default/files/images/mandelastatedinnermenu.jpg",
   "https://stories.state.gov/dinner-is-served/eat/halibut/"
  ],
  "tipo_fonte": "archivio", "affidabilita": "alta",
  "note": "Cartoncino ufficiale della Casa Bianca (Clinton Presidential Library): letto io sull'immagine, con data martedì 4 ottobre 1994. Il sito della biblioteca spiega che curry rosso e halibut sono un omaggio alla cucina sudafricana, mentre il formaggio di New York è prodotto americano. Granadilla = frutto della passione. Il sito del Dipartimento di Stato conferma halibut con crosta di sesamo. Nei dati USA già esistenti questa cena non risultava. [aperta]"
 },
]
