# -*- coding: utf-8 -*-
# Costruisce giro3_africa.json. Rilanciabile: aggiungere voci alla lista MENU.
import json, os
QUI = os.path.dirname(os.path.abspath(__file__))

MENU = [
 {
  "paese": "Kenya", "data": "2023-10-31",
  "ospitante": "William Ruto, presidente del Kenya, con la First Lady Rachel Ruto",
  "ospite": "Re Carlo III e la regina Camilla (visita di Stato in Kenya)",
  "occasione": "Banchetto di Stato per la visita di Stato del Re",
  "luogo": "State House, Nairobi",
  "piatti": [
   "Beetroot carpaccio with goat cheese foam and hazelnut crumble (carpaccio di barbabietola, spuma di caprino, granella di nocciole)",
   "Cream of roasted butternut, chestnut and truffle soup (crema di zucca butternut arrosto, castagne e tartufo)",
   "Malindi lobster and seared seafood ravioli in bisque with sherry reduction (aragosta di Malindi e ravioli ai frutti di mare, bisque, riduzione allo sherry)",
   "Pan-seared salmon with champagne beurre blanc (salmone scottato, salsa al burro bianco allo champagne)",
   "Chicken Wellington (solo al tavolo d'onore) / beef Wellington (altri tavoli), chateau potatoes, minted asparagus, red wine and mustard reduction",
   "Watercress and stilton salad with candied apples and walnuts (insalata di crescione e stilton, mele candite, noci)",
   "Lemon and raspberry sorbet (sorbetto al limone e lampone, per pulire il palato)",
   "Dessert plate: chocolate cake, earl grey tea crumble, mousse (dolci in stile keniano e britannico)",
   "Petit fours (tartufi al cioccolato, macaron) con caffè o tè keniano"
  ],
  "vini": [
   {"vino": "Tè o caffè keniano (servito con i petit fours)", "cantina": None, "annata": None, "tipo": "altro", "paese_vino": "Kenya", "regione_vino": None}
  ],
  "fonti": [
   "https://citizen.digital/article/state-house-serves-scrumptious-8-course-meal-for-visiting-king-charles-and-queen-camilla-n330440",
   "https://www.the-star.co.ke/news/2023-10-31-king-charles-visit-eight-course-meal-served-at-state-banquet/",
   "https://nairobinews.nation.africa/?p=270582"
  ],
  "tipo_fonte": "stampa", "affidabilita": "alta",
  "note": "[aperta] Citizen Digital letto per intero (il titolo dice 'otto portate' ma l'elenco ne ha nove: ordine di servizio non certo, l'elenco qui segue il giornale con alcuni riordini). The Star e Nairobi News confermano il pollo/manzo Wellington ma non si sono potuti aprire (404/403). Nessun vino nominato: la stampa dice solo che gli ospiti potevano scegliere la bevanda; un sunto di ricerca parla di 'red wine reduction' solo come salsa. Menù non pubblicato dalla State House: ricostruito dalla stampa keniana. Traduzioni in parentesi mie."
 },
 {
  "paese": "Kenya", "data": "2026-05-11",
  "ospitante": "William Ruto, presidente del Kenya, con la First Lady Rachel Ruto",
  "ospite": "Capi di Stato e di governo africani e francesi al vertice Africa Forward (Africa-Francia), con il presidente Macron in visita a Nairobi",
  "occasione": "Banchetto di Stato per l'Africa Forward Summit 2026 (vertice Africa-Francia)",
  "luogo": "State House, Nairobi",
  "piatti": [
   "Spirit of Kenya Hibiscus Royale: hibiscus and tea infusion with goat cheese snow and cassava crisp (benvenuto)",
   "Amuse-bouche: orange carrot, sweet pickled beet and hibiscus gelée",
   "Canapés: smoked trout rillette with yuzu and brioche crisp; cassava gougère with Comté-style cheese; grilled banana and chicken liver parfait with coffee dust; avocado lime royale; Kenyan nyama choma sliders",
   "Course 1: Malindi lobster and Hass avocado mille-feuille (abbinato a tè verde Kiriti, Central Highlands)",
   "Course 2: Rift Valley tomato consommé with pan-seared sea bass and salmon (abbinato a Purple White Tea, Kirinyaga)",
   "Main: Timau lamb shank, slow-cooked, with mushroom glaze, smoked sukuma wiki and millet ugali (abbinato a Purple Simba Tea)",
   "Savoury course: sea bass and salmon with lemongrass beurre blanc and sweet potato mash (abbinato a Purple Oolong Tea)",
   "Dessert 'Umoja 47': pistachio dacquoise, white chocolate mousse, orange curd, strawberry-mint crémeux",
   "Petit fours con caffè e tè: macadamia praline, coffee jaggery truffle, vanilla-tea sablé"
  ],
  "vini": [
   {"vino": "Champagne Duval-Leroy Brut Réserve", "cantina": "Duval-Leroy", "annata": None, "tipo": "champagne", "paese_vino": "Francia", "regione_vino": "Champagne"},
   {"vino": "Côtes du Rhône bianchi (produttore non indicato)", "cantina": None, "annata": None, "tipo": "bianco", "paese_vino": "Francia", "regione_vino": "Valle del Rodano"},
   {"vino": "Bordeaux rossi (produttore non indicato)", "cantina": None, "annata": None, "tipo": "rosso", "paese_vino": "Francia", "regione_vino": "Bordeaux"},
   {"vino": "Spirit of Kenya Hibiscus Royale (infuso di ibisco e tè con spuma di caprino)", "cantina": None, "annata": None, "tipo": "altro", "paese_vino": "Kenya", "regione_vino": None},
   {"vino": "Tè pregiati keniani in abbinamento ai piatti: Kiriti green tea, Purple White Tea, Purple Simba Tea, Purple Oolong Tea", "cantina": None, "annata": None, "tipo": "altro", "paese_vino": "Kenya", "regione_vino": "Central Highlands / Kirinyaga"}
  ],
  "fonti": [
   "https://www.breakingkenyanews.com/2026/05/13/state-house-banquet-what-visiting-heads-of-state-were-served-at-africa-france-summit-dinner/",
   "https://www.vividvoicenews.com/2026/05/12/what-visiting-heads-of-state-ate-at-rutos-lavish-africa-france-summit-state-dinner/",
   "https://www.the-star.co.ke/news/2026-05-13-what-was-on-the-plate-at-state-house-banquet",
   "https://fr.allafrica.com/stories/202605120253.html"
  ],
  "tipo_fonte": "stampa", "affidabilita": "alta",
  "note": "[aperta] Menù completo letto in due siti che riprendono l'articolo di The Star (la pagina originale dà 404 al fetch). I due testi coincidono sui piatti. I vini sono elencati in modo generico (nessuna annata né produttore tranne Duval-Leroy); l'elenco di The Star dice 'Côte du Rhône whites' e 'Bordeaux reds' senza abbinamento ai piatti. Le portate sono abbinate a tè, non a vino. Data 11 maggio 2026 (lunedì sera) da AllAfrica e dalle didascalie. Piatti in inglese come da fonte."
 },
 {
  "paese": "Kenya", "data": "2015-07-25",
  "ospitante": "Uhuru Kenyatta, presidente del Kenya, con la First Lady Margaret Kenyatta",
  "ospite": "Barack Obama, presidente degli Stati Uniti (visita in Kenya)",
  "occasione": "Cena di Stato in onore del presidente Obama",
  "luogo": "State House, Nairobi",
  "piatti": [
   "Petit four (aperitivo)",
   "Roulade of grilled Kenyan vegetables on a salad of cherry tomato (ruota di verdure grigliate su insalata di pomodorini)",
   "Granita of minted tomato (granita di pomodoro alla menta)",
   "Cannon of lamb or supreme of chicken, with minted broccoli and asparagus (carré d'agnello o petto di pollo; per i vegetariani lasagna di verdure)",
   "Chocolate mocha mousse (dessert)",
   "Coconut-coloured macaroons con tè o caffè keniano",
   "Piatti tradizionali keniani, tra cui patate dolci (secondo un cronista)"
  ],
  "vini": [
   {"vino": "Nederburg Cabernet Sauvignon", "cantina": "Nederburg", "annata": None, "tipo": "rosso", "paese_vino": "Sudafrica", "regione_vino": None},
   {"vino": "Nederburg Sauvignon Blanc", "cantina": "Nederburg", "annata": None, "tipo": "bianco", "paese_vino": "Sudafrica", "regione_vino": None},
   {"vino": "Moët & Chandon champagne", "cantina": "Moët & Chandon", "annata": None, "tipo": "champagne", "paese_vino": "Francia", "regione_vino": "Champagne"},
   {"vino": "Tusker Lager, Tusker Malt, Tusker Lite (birre keniane)", "cantina": "Tusker (East African Breweries)", "annata": None, "tipo": "altro", "paese_vino": "Kenya", "regione_vino": None},
   {"vino": "Succhi misti di frutti di bosco e tropicali, bibite", "cantina": None, "annata": None, "tipo": "altro", "paese_vino": "Kenya", "regione_vino": None}
  ],
  "fonti": [
   "https://diasporamessenger.com/2015/07/uhuru-served-president-state-dinner/",
   "https://www.capitalfm.co.ke/news/2015/07/heres-what-was-on-the-menu-at-obama-state-banquet/",
   "https://allafrica.com/stories/201507271234.html"
  ],
  "tipo_fonte": "stampa", "affidabilita": "media",
  "note": "[sintesi] Piatti: pagina di Diaspora Messenger aperta e letta (ma senza i dettagli broccoli/asparagi e 'supreme of chicken', che vengono da un sunto di ricerca su Capital FM/AllAfrica). Vini: nomi di prodotto (Nederburg Cabernet Sauvignon e Sauvignon Blanc, Moët & Chandon, birre Tusker) presi dal sunto di ricerca che cita Capital FM; le pagine Capital FM e AllAfrica danno 403 e non sono state aperte, e Diaspora Messenger non cita vini. Nessuna annata. Il menù era stato pubblicato come immagine dall'account X di State House Kenya. Per Nederburg la regione non è nel testo (sono vini del Sudafrica)."
 },
]

if __name__ == "__main__":
    out = os.path.join(QUI, "giro3_africa.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(MENU, f, ensure_ascii=False, indent=1)
    with open(out, encoding="utf-8") as f:
        d = json.load(f)
    print(len(d), "menù scritti e riletti")
