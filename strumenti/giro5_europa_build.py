# Giro 5 Europa: costruisce dati/esteri/giro5_europa.json (menu di Austria, Bulgaria, Slovacchia).
# Fonti: ANNO (Biblioteca nazionale austriaca, ricerca testuale + lettura della pagina), royal-menus.com, noviny.sk.
# Per aggiungere voci: inserire un dict in MENU e rilanciare:  python -I giro5_europa_build.py
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "..", "dati", "esteri", "giro5_europa.json")

def v(vino, tipo, paese="Austria", regione=None, cantina=None, annata=None, nota=None):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
            "paese_vino": paese, "regione_vino": regione, "nota": nota}

ANNO = "https://anno.onb.ac.at/cgi-content/anno?aid=%s&datum=%s&seite=%d"

MENU = [
 {
  "paese": "Austria", "data": "1955-05-15",
  "ospitante": "Presidente federale Theodor Körner",
  "ospite": "Ministri degli Esteri delle quattro potenze (Dulles, Macmillan, Pinay, Molotov), governo federale e vertici del Parlamento",
  "occasione": "Colazione di mezzogiorno nel giorno della firma del Trattato di Stato austriaco",
  "luogo": "Cancelleria presidenziale (Amalientrakt), Hofburg, Vienna; pasto nello Spiegelsaal, caffè nel Pietra-Dura-Saal",
  "piatti": [
   "Brandteigkrapferln mit Gansleber (bignè con fegato d'oca)",
   "Kraftsuppe mit Markscheiben (brodo con midollo)",
   "Seezungenfilet mit Weißweinsoße und Spargel (filetto di sogliola con salsa al vino bianco e asparagi)",
   "Filet mit Champignons und Tomaten, Schmelzkartoffeln (filetto con funghi e pomodori, patate)",
   "Gefüllte Hühner, grüner Salat mit harten Eiern (pollo ripieno, insalata verde con uova sode)",
   "Eiscreme (gelato)",
   "Mokka (caffè)"],
  "vini": [
   v("Dürnsteiner Katzensprung", "bianco", regione="Wachau", nota="tipo dedotto dal luogo di produzione"),
   v("Retzer Rotwein", "rosso", regione="Weinviertel (Retz)"),
   v("Hochriegl brut", "bollicine", cantina="Hochriegl", nota="spumante austriaco")],
  "fonti": [ANNO % ("wku", "19550514", 2), ANNO % ("wku", "19550514", 1)],
  "tipo_fonte": "stampa", "affidabilita": "media",
  "note": "Menù e vini pubblicati dal quotidiano Wiener Kurier il giorno prima come programma della colazione ufficiale per la firma del Trattato di Stato.",
  "appunti": "Wiener Kurier 14/5/1955 pag. 2 (testo letto sull'immagine della pagina; edizione sabato-domenica). Il pasto è detto 'Lunch' a pag. 1 e 'Frühstück' (ore 13.15) a pag. 2. Menù annunciato, non verificato a posteriori. Tipo di 'Dürnsteiner Katzensprung' dedotto (Dürnstein, Wachau = bianco). Cantina di 'Retzer Rotwein' non indicata."
 },
 {
  "paese": "Austria", "data": "1955-05-15",
  "ospitante": "Governo federale austriaco (cancelliere Julius Raab)",
  "ospite": "Ministri degli Esteri delle quattro potenze (Dulles, Macmillan, Pinay, Molotov) e delegazioni; circa 35 ospiti stranieri e 50 austriaci",
  "occasione": "Banchetto di Stato per la firma del Trattato di Stato austriaco, seguito alle 21 da un ricevimento",
  "luogo": "Castello di Schönbrunn, Vienna (inizio alle 19)",
  "piatti": [
   "Bouillon en tasse (consommé in tazza)",
   "Gelierte Fogoschplatte, Mayonnaise mit Sardellencreme (luccioperca in gelatina con maionese e crema di acciughe)",
   "Junge Enten à la nivernaise (anatroccoli alla nivernese)",
   "Junge Gemüsegarnitur (verdure novelle)",
   "Sellerieäpfelsalat in Mayonnaise (insalata di sedano rapa e mele in maionese)",
   "Eiskaffee mit Schlagobers (caffè freddo gelato con panna)"],
  "vini": [],
  "fonti": [ANNO % ("wku", "19550514", 2), ANNO % ("dwp", "19550513", 11), ANNO % ("ibn", "19550514", 2)],
  "tipo_fonte": "stampa", "affidabilita": "media",
  "note": "Menù annunciato dalla stampa viennese alla vigilia; il servizio era dell'azienda Gerstner-Köberl, con circa 85 coperti. I vini del banchetto non risultano nelle fonti lette.",
  "appunti": "Versione del Wiener Kurier 14/5/1955 pag. 2 (testo letto sull'immagine). Una versione precedente, Die Weltpresse 13/5/1955 pag. 11, indicava: zuppa di gamberi (Krebssuppe), luccioperca freddo, anatre del Neusiedler See con verdure e insalate, crema con fragole fresche, moka; costo previsto circa 150 scellini a coperto; capocuoco Stephan Blinegger, piatti portati in recipienti termici da Vienna. Il menù cambiò quindi tra il 13 e il 14 maggio: non verificato quale sia stato servito. Vini non cercati nei giornali del 16-17 maggio (da fare)."
 },
 {
  "paese": "Austria", "data": "1954-11-29",
  "ospitante": "Presidente federale Theodor Körner",
  "ospite": "Haile Selassie I, imperatore d'Etiopia",
  "occasione": "Visita di Stato dell'imperatore d'Etiopia in Austria",
  "luogo": "Hofburg, Vienna (Cancelleria presidenziale)",
  "piatti": [
   "Canapés russes (tartine alla russa)",
   "Consommé princesse (consommé alla principessa)",
   "Champignons farcis (funghi ripieni)",
   "Selle de veau rôti (sella di vitello arrosto)",
   "Légumes variés (verdure miste)",
   "Salade niçoise (insalata nizzarda)",
   "Crème glacée (gelato)",
   "Mocca (caffè)"],
  "vini": [],
  "fonti": [ANNO % ("nku", "19541127", 3)],
  "tipo_fonte": "stampa", "affidabilita": "media",
  "note": "Menù del 'Dejeuner' scelto dalla Cancelleria presidenziale tra varie proposte e pubblicato dal quotidiano Neuer Kurier due giorni prima; in cucina lavorava lo chef Albert Kofranek con quattro cuochi. Nessun vino indicato.",
  "appunti": "Neuer Kurier 27/11/1954 pag. 3 (testo letto sull'immagine). Il giornale dice 'Montag Mittag' = lunedì 29/11/1954. Menù annunciato. Lo stesso articolo ricorda che l'imperatore amava i fagiani (non nel menù). Altri pasti della visita (Hotel Ambassador, Galasoiree al Redoutensaal) non cercati."
 },
 {
  "paese": "Austria", "data": "1955-06-26",
  "ospitante": "Presidente federale Theodor Körner",
  "ospite": "Jawaharlal Nehru, primo ministro dell'India",
  "occasione": "Breve visita di Stato di Nehru a Vienna; colazione per 23 persone",
  "luogo": "Spiegelsaal della Cancelleria presidenziale, Hofburg, Vienna",
  "piatti": [
   "Grüne Erbsensuppe (zuppa di piselli verdi)",
   "Gebratener Salm mit Buttersoße (salmone arrosto con salsa al burro)",
   "Gebratenes Huhn mit Curryreis (pollo arrosto con riso al curry)",
   "Gefüllte Champignons mit grünem Salat (funghi ripieni con insalata verde)",
   "Eiscreme (gelato)"],
  "vini": [
   v("Succo d'uva non fermentato (ungegorener Traubensaft)", "analcolico"),
   v("Succhi di frutta e di verdura", "analcolico")],
  "fonti": [ANNO % ("ibn", "19550627", 1)],
  "tipo_fonte": "stampa", "affidabilita": "alta",
  "note": "Il menù fu adattato al gusto e alle abitudini dell'ospite; come bevande solo succo d'uva non fermentato e succhi di frutta e verdura, senza alcol.",
  "appunti": "Innsbrucker Nachrichten 27/6/1955 pag. 1, agenzia APA (testo letto sull'immagine). Nehru arrivò domenica 26/6 alle 10 da Varsavia. La sera Raab diede un Diner nel Ministerratssaal della Cancelleria federale (menù non cercato; Oberösterreichische Nachrichten 28/6/1955 pag. 1)."
 },
 {
  "paese": "Bulgaria", "data": "1917-10-12",
  "ospitante": "Zar Ferdinando I di Bulgaria",
  "ospite": "Kaiser Guglielmo II di Germania",
  "occasione": "Cena per la visita del Kaiser in Bulgaria durante la prima guerra mondiale",
  "luogo": "Palazzo di caccia reale di Tsarska Bistritsa, monti di Rila",
  "piatti": [
   "Grüne Erbsensuppe (zuppa di piselli freschi)",
   "Pastetchen auf Reichen Art (pasticcio di selvaggina al tartufo)",
   "Gemsrücken, Cumberland (sella di camoscio con salsa Cumberland)",
   "Endivien gedünstet (indivia stufata)",
   "Köstliches von Walsee (specialità di Walsee)",
   "Nachtisch (dessert)"],
  "vini": [],
  "fonti": ["https://www.royal-menus.com/copy-of-royal-menus-tsar-boris-iii"],
  "tipo_fonte": "archivio", "affidabilita": "media",
  "note": "Menù storico in tedesco dalla collezione royal-menus.com ('Tsars of Bulgaria'); nessun vino sul cartoncino.",
  "appunti": "Pagina aperta il 2/12/2026. Gli indirizzi della collezione non corrispondono ai titoli (lo slug 'tsar-boris-iii' contiene la cena di Ferdinando). 'Köstliches von Walsee' reso come 'specialità di Walsee' senza verifica del piatto."
 },
 {
  "paese": "Bulgaria", "data": "1935-03-03",
  "ospitante": "Zar Boris III e zarina Giovanna di Bulgaria",
  "ospite": "non indicato dalla fonte",
  "occasione": "Colazione per la festa della Liberazione (anniversario del Trattato di Santo Stefano del 1878)",
  "luogo": "Palazzo reale, Sofia",
  "piatti": [
   "Банички съ мозъкъ (banitsa con cervella, formaggio bianco e funghi)",
   "Рилска пъстърва съ шампанско (trota del Rila al champagne)",
   "Агнешки бутъ гарниранъ (coscia d'agnello guarnita)",
   "Грахъ съ масло (piselli al burro)",
   "Кремъ Надежда (crema Nadežda, dal nome della principessa)",
   "Плодове (frutta)"],
  "vini": [],
  "fonti": ["https://www.royal-menus.com/copy-of-royal-menus-king-saxony-188"],
  "tipo_fonte": "archivio", "affidabilita": "media",
  "note": "Menù scritto in bulgaro (e non in francese come d'uso a corte) per l'occasione patriottica; nessun vino sul cartoncino.",
  "appunti": "royal-menus.com, pagina aperta il 2/12/2026; lo slug 'king-saxony-188' non corrisponde al contenuto. Ospiti non elencati. La pagina descrive 'saddle of lamb' per 'бутъ' (coscia)."
 },
 {
  "paese": "Slovacchia", "data": "2026-01-13",
  "ospitante": "Presidente Peter Pellegrini",
  "ospite": "Ex presidenti Rudolf Schuster, Ivan Gašparovič, Andrej Kiska e Zuzana Čaputová",
  "occasione": "Tradizionale pranzo di Capodanno con gli ex capi di Stato",
  "luogo": "Palazzo presidenziale, Bratislava",
  "piatti": [
   "Paté z mladého králika, s marhuľovou marmeládou a brioškou (paté di giovane coniglio con marmellata di albicocche e brioche)",
   "Vývar z hovädzieho chvosta s jullienne zeleninou a sviežou pažítkou (brodo di coda di bue con julienne di verdure e erba cipollina)",
   "Trhaná hovädzia hruď s hruškami, koreňovou zeleninou a zemiakmi (petto di manzo sfilacciato con pere, radici e patate); in alternativa Teľacie ossobuco so šafránovým rizotom a citrusovou gremolatou (ossobuco di vitello con risotto allo zafferano e gremolata agli agrumi)",
   "Pistáciový tiramisu s kakaovým chipsom (tiramisù al pistacchio con chips di cacao)",
   "Kvalitná káva (caffè)"],
  "vini": [],
  "fonti": ["https://www.noviny.sk/slovensko/1156160-v-prezidentskom-palaci-sa-stretli-byvale-hlavy-statu-okrem-diskusie-si-pochutnali-na-delikatnom-menu",
            "https://www.tasr.sk/tasr-clanok/TASR:2026011300000355"],
  "tipo_fonte": "stampa", "affidabilita": "alta",
  "note": "Pranzo ufficiale e non banchetto di Stato; l'articolo non cita vini né altre bevande oltre al caffè.",
  "appunti": "noviny.sk aperto il 2/12/2026. Terza portata: scelta tra manzo e vitello. TASR non aperta (solo titolo in ricerca). Un altro pranzo (16/6/2025, 28 ospiti, primo anniversario) non ha menù pubblicato."
 },
]

def main():
    campi = ["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note","appunti"]
    for m in MENU:
        assert all(k in m for k in campi), m["data"]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(MENU, f, ensure_ascii=False, indent=1)
    print("scritto", os.path.abspath(OUT), len(MENU), "menu")
main()
