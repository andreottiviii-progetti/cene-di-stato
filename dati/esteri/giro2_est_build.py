# -*- coding: utf-8 -*-
"""Costruisce giro2_est.json dalle schede raccolte (giro 2, paesi dell'Est).
Le schede stanno nella lista CENE; si rilancia dopo ogni aggiunta."""
import json, os

CENE = []

def v(vino, cantina, annata, tipo, paese_vino, regione_vino):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
            "paese_vino": paese_vino, "regione_vino": regione_vino}

# ---------------- POLONIA ----------------
CENE.append({
 "paese": "Polonia", "data": "2026-03-10",
 "ospitante": "Karol Nawrocki (presidente della Polonia) e Marta Nawrocka",
 "ospite": "Carlo XVI Gustavo (re di Svezia) e regina Silvia, visita di Stato",
 "occasione": "Pranzo/cena di Stato in onore della coppia reale svedese",
 "luogo": "Palazzo Presidenziale, Sala delle Colonne, Varsavia",
 "piatti": ["Czereśnie z foie gras (ciliegie con foie gras)",
            "Wędzony pstrąg z Ojcowskiego Parku Narodowego z kawiorem, musem chrzanowym i jabłkiem łąckim (trota affumicata del Parco di Ojców con caviale, mousse di rafano e mela di Łącko)",
            "Comber z jelenia z pierogiem nadziewanym mięsem, gołąbkiem z kaszą gryczaną, gruszką z delikatnym czekoladowym musem (lombata di cervo con pierogi di carne, involtino di cavolo con grano saraceno, pera con mousse al cioccolato)",
            "Sernik małopolski z morelą i lawendą (cheesecake della Piccola Polonia con albicocca e lavanda)"],
 "vini": [v("Gewurztraminer", "Srebrna Góra", 2023, "bianco", "Polonia", "Podkarpacie/Małopolska (da verificare)"),
          v("Merlot", "Winnica Wieliczka", 2022, "rosso", "Polonia", "Małopolska (da verificare)"),
          v("Prunus Cerasus", "The Big Fellow", 2021, "altro", "Polonia", None)],
 "fonti": ["https://www.se.pl/wiadomosci/lekkie/obiad-na-czesc-szwedzkiej-krolewskiej-pary-wiemy-co-zaserwuja-w-palacu-prezydenckim-krolowi-i-krolowej-aa-KJKV-k5xC-fmkc.html",
           "https://www.eska.pl/news/polityka/krol-karol-xvi-gustaw-i-krolowa-sylwia-na-obiedzie-w-palacu-prezydenckim-wiemy-co-zaserwowal-kucharz-karola-nawrockiego-aa-9Geq-mysp-PEDU.html"],
 "tipo_fonte": "stampa", "affidabilita": "alta",
 "note": "[aperta] Due articoli aperti e concordi (Super Express e Eska, che cita Super Express). Menu dei piatti dal Super Express; i tre vini sono citati nell'articolo Eska come vini di vigneti polacchi. Chef: Łukasz Miecznikowski. Regioni dei vini non scritte nelle fonti: lasciate indicative, da verificare. Prunus Cerasus 2021 di The Big Fellow e' probabilmente un vino di ciliegia (non verificato)."
})

# ---------------- ESTONIA ----------------
CENE.append({
 "paese": "Estonia", "data": "2023-05-02",
 "ospitante": "Alar Karis (presidente dell'Estonia) e Sirje Karis",
 "ospite": "Carlo XVI Gustavo (re di Svezia) e regina Silvia, visita di Stato",
 "occasione": "Cena di Stato in onore della coppia reale svedese",
 "luogo": "Centro culturale Viimsi Artium, Viimsi (Tallinn)",
 "piatti": ["Pond: Rutikvere farm sturgeon, wild garlic, radish (storione di allevamento Rutikvere, aglio orsino, ravanello)",
            "Farm: Muhemahe farm heritage carrot, Andre farm cheese, lions' mane (carota antica, formaggio Andre, fungo criniera di leone)",
            "Meadow: Abja county hare e Vorbuse farm rabbit, Loona mill oat, signet marigold, cabbage (lepre e coniglio, avena, calendula, cavolo)",
            "Mind: Pajumae farm whey, birch sap (siero di latte, linfa di betulla)",
            "Garden: Rahinge rhubarb, birds' milk, Kadrioru honey (rabarbaro, latte d'uccello, miele di Kadriorg)",
            "Menu del tema 'senza radici/ortaggi a radice' nella versione per alcuni ospiti: storione, aglio orsino, asparagi; fungo criniera di leone, formaggio, zucca"],
 "vini": [v("Quince sparkling wine", "Uue-Saaluse", None, "spumante", "Estonia", None),
          v("Chablis 1er Cru Vaulorent", "Billaud-Simon", 2018, "bianco", "Francia", "Borgogna (Chablis)"),
          v("Mirabilis Grande Reserva Douro Branco", "Quinta Nova", 2016, "bianco", "Portogallo", "Douro"),
          v("Rhubarb cider", "Tori cider farm", None, "altro", "Estonia", None)],
 "fonti": ["https://akadeemiake.ee/wp-content/uploads/2024/10/Hallik.pdf", "https://www.kungahuset.se/english/archive/news/2023-05-02-state-visit-to-estonia---day-1", "https://www.err.ee/1608964729/rootsi-kuningapaar-saabub-riigivisiidile-eestisse"],
 "tipo_fonte": "libro", "affidabilita": "media",
 "note": "[aperta] Allegato 5 della ricerca di M. Hallik (Akadeemiake 46, 2024), menu ricevuto dal cuoco presidenziale Taigo Lepik. Nel menu originale due nomi di vino erano cancellati: l'autrice li ha integrati con asterisco (Chablis e Mirabilis). Il menu e' in inglese, con l'avviso 'senza ortaggi a radice'. DATA E LUOGO: la ricerca di Hallik scrive '27 aprile 2023' e non dice il luogo; le pagine ufficiali (casa reale svedese kungahuset.se e ERR, aperte) dicono banchetto di Stato il 2 maggio 2023 a Viimsi Artium: ho usato queste. Una sola fonte per il menu; altre sezioni della stessa ricerca descrivono i menu storici (1925, 1939) solo come immagini non lette."
})

# ---------------- CROAZIA ----------------
CENE.append({
 "paese": "Croazia", "data": "2013-06-30",
 "ospitante": "Ivo Josipovic (presidente della Croazia) e Zoran Milanovic (primo ministro)",
 "ospite": "Ospiti d'onore non nominati, cena per l'ingresso della Croazia nell'UE",
 "occasione": "Cena ufficiale di gala per l'adesione all'Unione europea (non una visita di Stato)",
 "luogo": "Klovicevi dvori, Zagabria",
 "piatti": ["Topli kruh od sest zitarica iz lokalnih mlinova s paskom soli (pane caldo a sei cereali con sale di Pag)",
            "Autenticni kozji i ovciji sirevi iz razlicitih regija s mladim organskim povrcem (formaggi caprini e ovini con verdure bio)",
            "Tri incuna (marinirani, konfitirani i slani) uz mladi licki krumpir i svjeze povrce (tre acciughe: marinata, confit e sotto sale, con patate della Lika)",
            "Janjetina ispod peke s bobom, grahom i kupusom, divljim koromacem i smiljem (agnello sotto la campana con fave, fagioli, cavolo e finocchio selvatico)",
            "Salenjak s marelicama i zacinima (dolce tipico della Croazia continentale con albicocche e spezie)"],
 "vini": [v("Tomac Classic", "Tomac", None, "spumante", "Croazia", "Plesivica"),
          v("Gran Malvasia", "Coronica", 2009, "bianco", "Croazia", "Istria"),
          v("Grasevina Goldberg", "Belje", 2011, "bianco", "Croazia", "Baranja/Slavonia"),
          v("Zlatan Posip", "Zlatan Otok", 2010, "bianco", "Croazia", "Dalmazia (Hvar)"),
          v("Merlot Laguna Festigia", "Laguna", 2010, "rosso", "Croazia", "Istria"),
          v("Stina Plavac mali", "Stina", 2010, "rosso", "Croazia", "Dalmazia"),
          v("De Gotho Pinot crni", "Kutjevo", 2012, "rosso", "Croazia", "Slavonia"),
          v("Zelenac izborna berba bobica", "Krauthaker", 2009, "dolce", "Croazia", "Slavonia"),
          v("Traminac Principovac izborna berba", "Principovac", 2010, "dolce", "Croazia", None)],
 "fonti": ["https://www.index.hr/vijesti/clanak/Pogledajte-jelovnik-Evo-cime-ce-Josipovic-i-Milanovic-pocastiti-goste!/686160.aspx"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (Index.hr). Un'altra pagina (dnevnik.hr) con il menu ha dato 403 e non e' stata letta; un riassunto di ricerca la cita con piccole differenze di annata. Per diversi vini l'articolo non scrive la cantina: l'ho dedotta dal nome del vino (Coronica, Zlatan Otok, Laguna, Stina, Principovac) quindi e' da verificare. L'ordine dei vini segue le portate."
})
CENE.append({
 "paese": "Croazia", "data": "2018-02-12",
 "ospitante": "Kolinda Grabar-Kitarovic (presidente della Croazia)",
 "ospite": "Aleksandar Vucic (presidente della Serbia) con delegazione, visita ufficiale",
 "occasione": "Cena ufficiale in onore del presidente serbo",
 "luogo": "Residenza presidenziale del Pantovcak, Zagabria",
 "piatti": ["Antipasti: prsut, kulen, prstuta, ren, formaggio con panna acida, fegatini di pollo e funghi alla griglia (prosciutto, salame piccante, prosciutto affumicato, rafano)",
            "Zagorska juha (zuppa alla maniera dello Zagorje)",
            "Lepre arrosto, tacchino arrosto con contorni, gnocchi, mlinci fatti in casa, insalate varie",
            "Strukli al forno, strudel di mele e di visciole con salsa alla vaniglia"],
 "vini": [v("Chardonnay", None, None, "bianco", "Croazia", None),
          v("Dingac", None, None, "rosso", "Croazia", "Dalmazia (Peljesac)"),
          v("Senator", None, None, "spumante", "da verificare", None)],
 "fonti": ["https://www.kurir.rs/vesti/politika/2994163/foto-u-toku-je-sluzbena-vecera-u-zagrebu-evo-sta-je-na-meniju"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (Kurir, stampa serba). Cantine e annate non scritte. Il testo parla di 'sampanjac/champagne Senator': non e' chiaro il produttore (potrebbe essere uno spumante croato o altro): da verificare. Regione del Dingac (Peljesac) e' nota generale, non dalla pagina."
})

# ---------------- SLOVENIA ----------------
CENE.append({
 "paese": "Slovenia", "data": "2019-06-05",
 "ospitante": "Borut Pahor (presidente della Slovenia)",
 "ospite": "Capi di Stato del vertice dell'Iniziativa dei Tre Mari (60 invitati)",
 "occasione": "Cena ufficiale del presidente al vertice dei Tre Mari (non visita di Stato bilaterale)",
 "luogo": "Lubiana",
 "piatti": ["Filet marinirane piranske brancin z pomarancno redukcijo na grahovem pireju, mlade solate s pinjolami in bazilikino kremo s paradiznikom (filetto marinato di branzino di Pirano, riduzione d'arancia, pure' di piselli)",
            "Domaci zlikrofi na krompirjevi peni z zeliscnim oljem in omako iz zorjenega ovcjega sira (zlikrofi, ravioli sloveni, con schiuma di patate e salsa di pecorino stagionato)",
            "Medaljon telecje frikandoje z veloute omako na brokolijevi kremi, polnjen zavitek z jurcki v listnatem testu s konicami beluzgov in romanesco z lesniki (medaglione di vitello con vellutata, fagottino ai porcini, asparagi e romanesco)",
            "Mandljeva tartaleta z ribezom, pena z jagodnim nadevom in pehtranova krema z gozdnimi sadezi (crostata di mandorle e ribes, mousse alla fragola, crema di dragoncello)"],
 "vini": [v("Chardonnay", None, None, "bianco", "Slovenia", None),
          v("Duet", None, None, "rosso", "Slovenia", None),
          v("Rumeni muskat", None, None, "bianco", "Slovenia", None)],
 "fonti": ["https://www.rtvslo.si/n/490505"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (RTV Slovenija). Cantine e annate non indicate. 'Duet' e' un nome di vino sloveno (probabile taglio rosso: da verificare, tipo non scritto nella pagina). Pranzo/cena di vertice multilaterale, non banchetto di Stato bilaterale."
})

# ---------------- TURCHIA ----------------
CENE.append({
 "paese": "Turchia", "data": "2026-07",
 "ospitante": "Recep Tayyip Erdogan (presidente della Turchia)",
 "ospite": "Leader della NATO, vertice di Ankara",
 "occasione": "Cena di gala del vertice NATO (non visita di Stato bilaterale)",
 "luogo": "Ankara (luogo preciso non indicato)",
 "piatti": ["Tas uzerinde pide, Trabzon tereyagi ve Hizan petek bali (pide cotta su pietra con burro di Trebisonda e miele di favo di Hizan)",
            "Denizli kozlenmis yogurt ile zeytinyagli sebzeler (verdure brasate nell'olio con yogurt bruciacchiato di Denizli)",
            "Urla sakizli enginar ve Tokat asma yapragi ile levrek (branzino con carciofi al mastice di Urla e foglie di vite di Tokat)",
            "Firik ve mantarli (firik con spugnole)",
            "Yavas pismis dana kaburga (costine di manzo brasate lentamente)",
            "Ayas fume domates salcali manti (mantı con concentrato di pomodoro affumicato di Ayas)",
            "Sutlu baklava, antep fistigi kopugu ve Maras bergamot dondurmasi (baklava al latte con schiuma di pistacchio e gelato al bergamotto)"],
 "vini": [],
 "fonti": ["https://www.dailysabah.com/turkiye/nato-summit-menus-showcase-turkiyes-culinary-heritage/news"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Chef: Fatih Tutak (due stelle Michelin). Nessun alcolico servito nella cena di gala (regola dichiarata dall'articolo: niente alcol); una colonna di stampa dice che le bevande non sono note. Data esatta del vertice non scritta nella pagina (articolo del 10 luglio 2026, foto dell'8-9 luglio)."
})
CENE.append({
 "paese": "Turchia", "data": "2026-07",
 "ospitante": "Emine Erdogan (first lady)",
 "ospite": "Coniugi dei leader NATO, vertice di Ankara",
 "occasione": "Pranzo per le first lady e i first gentleman durante il vertice NATO",
 "luogo": "Villa di Cankaya (Cankaya Kosku), Ankara",
 "piatti": ["Erzincan tulum peyniri ve el yapimi bal (formaggio tulum di Erzincan con miele)",
            "Trabzon yayla tereyagi; Antalya hibes; tarhana; Urla sakizli enginar; Bodrum bakla; dolma di fiori di zucca; yaprak sarma contemporanea; insalata con nettarine e formaggio Armola di Seferihisar",
            "Scelta: costine di manzo brasate con firik, oppure cernia con salsa al mastice di Cesme",
            "Mousse di yogurt al cioccolato bianco con yogurt egeo e frutti di bosco"],
 "vini": [],
 "fonti": ["https://www.dailysabah.com/turkiye/nato-summit-menus-showcase-turkiyes-culinary-heritage/news"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Pranzo, non cena. Bevande non menzionate; ambiente della presidenza descritto da una colonna di stampa come senza alcol (non verificato da fonte ufficiale). Chef citato: Osman Sezener."
})

# ---------------- AZERBAIGIAN ----------------
CENE.append({
 "paese": "Azerbaigian", "data": "2024-08",
 "ospitante": "Ilham Aliyev (presidente dell'Azerbaigian)",
 "ospite": "Vladimir Putin (presidente della Russia), visita di Stato",
 "occasione": "Ricevimento/cena di addio alla fine della visita di Stato",
 "luogo": "Palazzo Gulustan, Baku",
 "piatti": ["Caviale nero, kuku (frittata alle erbe)",
            "Lavangi di melanzane assortito; insalata di melanzane fritte",
            "Ayranashi (zuppa fredda tradizionale a base di yogurt)",
            "Dushbara fritti (ravioli in brodo, qui fritti)",
            "Qutab con carne ed erbe",
            "Dolma di foglie di vite e di pistacchio (elenco troncato dalla pagina)"],
 "vini": [],
 "fonti": ["https://turan.az/en/politics/what-putin-and-his-delegation-were-treated-to-at-the-farewell-dinner-783740"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Pagina parzialmente a pagamento: elenco dei piatti troncato, bevande non visibili. Un altro articolo (modern.az) dice che alle visite di capi di Stato si servono sempre tè azero, succo di melagrana, acque minerali e 'vini locali' senza nomi. Data esatta nel mese di agosto 2024 (visita 18-19 agosto), da confermare."
})
CENE.append({
 "paese": "Azerbaigian", "data": "2024",
 "ospitante": "Ilham Aliyev (presidente dell'Azerbaigian)",
 "ospite": "Aleksandr Lukashenko (presidente della Bielorussia), visita ufficiale",
 "occasione": "Pranzo ufficiale a Shusha",
 "luogo": "Shusha",
 "piatti": ["Assortimento di verdure e formaggi",
            "Qatiq-ash (zuppa di yogurt, cucina di Shusha)",
            "Lavangi di storione; kuku",
            "Pip dolma in foglie di carpino",
            "Pollo fritto con cipolle; manzo su saj; kebab di agnello al tandoor; kebab assortiti",
            "Boyana pilaf e dashma pilaf (cucina di Shusha)",
            "Panna cotta senza zucchero e dolci nazionali"],
 "vini": [],
 "fonti": ["https://modern.az/en/reportaj/544977/presidential-chefs-of-state-banquets-invisible-people"],
 "tipo_fonte": "stampa", "affidabilita": "bassa",
 "note": "[aperta] Il menu e' citato da un articolo generale (modern.az) che lo attribuisce al servizio stampa di Lukashenko; giorno esatto non indicato, bevande non indicate. Pranzo, non banchetto di Stato in senso stretto."
})

CENE.append({
 "paese": "Estonia", "data": "1939-02-24",
 "ospitante": "Konstantin Pats (presidente dell'Estonia)",
 "ospite": "Ospiti dell'anniversario (diplomatici e autorita', non elencati)",
 "occasione": "Cena per il 21 anniversario dell'indipendenza dell'Estonia (non una visita di Stato)",
 "luogo": "Palazzo di Kadriorg, Tallinn",
 "piatti": ["Artisokikreem pirukatega (crema di carciofi con piccoli pasticci)",
            "Loheloige humrite ja truhvlitega (trancio di salmone con aragosta e tartufi)",
            "Metskitseselg segasalatiga (sella di capriolo con insalata mista)",
            "Kalkunirind taidetult musta kalamarjaga (petto di tacchino farcito con caviale nero)",
            "Sparglivorm samipinjonid (sformato di asparagi con champignon, lettura incerta)",
            "Roquefordi kupsis (biscotto al Roquefort)",
            "Kerge jaatis lehekupsisega (gelato leggero con sfoglia)",
            "Puuvili (frutta)", "Maiustised (dolcetti)"],
 "vini": [],
 "fonti": ["https://akadeemiake.ee/wp-content/uploads/2024/10/Hallik.pdf"],
 "tipo_fonte": "archivio", "affidabilita": "media",
 "note": "[aperta] Cartoncino del menu riprodotto come immagine nell'Allegato 2 della ricerca di M. Hallik (archivio Karl Soonpaa, Museo di storia estone); letto a vista: ortografia di alcune voci incerta. Il cartoncino non riporta vini; la ricerca dice che l'enoteca di Kadriorg nel 1940 aveva 834 vini (soprattutto Borgogna rossi e bianchi tedeschi), ma non quali furono serviti. Programma di concerto allegato."
})
CENE.append({
 "paese": "Estonia", "data": "1925-01-14",
 "ospitante": "Governo/presidenza dell'Estonia (ospitante non indicato)",
 "ospite": "Non indicato",
 "occasione": "Pranzo/cena ufficiale (occasione non indicata; menu in francese)",
 "luogo": "Tallinn",
 "piatti": ["Consomme Princesse (consome' Princesse)",
            "Petits pates (piccoli pasticci)",
            "Filet de saumon, sauce Joinville (filetto di salmone con salsa Joinville)",
            "Cotelette d'agneau aux legumes (costoletta d'agnello con verdure)",
            "Coq de bruyere (gallo cedrone)",
            "Salade (insalata)",
            "Tomates farcies (pomodori ripieni)",
            "Gateau mille-feuilles glace (millefoglie glassata)",
            "Cafe (caffe')"],
 "vini": [],
 "fonti": ["https://akadeemiake.ee/wp-content/uploads/2024/10/Hallik.pdf"],
 "tipo_fonte": "archivio", "affidabilita": "bassa",
 "note": "[aperta] Cartoncino in francese riprodotto nell'Allegato 1 della ricerca di M. Hallik (menu del 14 gennaio 1925; la data del 31 agosto 1922 e' cancellata sul cartoncino). Ospitante, ospiti e occasione non indicati; letto a vista. Utile solo come esempio storico di cucina francese ai banchetti estoni."
})

# ---------------- REPUBBLICA CECA ----------------
IPRIMA1 = "https://cnn.iprima.cz/candat-i-ovar-aneb-z-dejin-prezidentske-kuchyne-toho-casu-bez-recepci-36408"
IPRIMA2 = "https://cnn.iprima.cz/z-prezidentske-kuchyne-pavel-sni-vsechno-masaryka-jidlo-obtezovalo-zeman-ctil-ovar-199763"
CENE.append({
 "paese": "Repubblica Ceca", "data": "1987-04-06",
 "ospitante": "Gustav Husak (presidente della Cecoslovacchia)",
 "ospite": "Michail Gorbaciov (segretario generale del PCUS), visita ufficiale",
 "occasione": "Banchetto in onore di Gorbaciov (cena alle 19:30)",
 "luogo": "Castello di Praga",
 "piatti": ["Candat s humrovou majonezou (lucioperca con maionese al burro di aragosta)",
            "Hovezi vyvar s prazskym svitkem (brodo di manzo con rotolino alla praghese)",
            "Kureci prsa s ananasem a sunkovou ryzi (petto di pollo con ananas e riso al prosciutto)",
            "Plátky z svickove plnene husim jatrem, hranolky, zeleninovy salat (fettine di filetto/lombo ripiene di fegato d'oca, patatine, insalata di verdure)"],
 "vini": [v("Vino di Mikulov (non specificato)", None, None, "altro", "Cecoslovacchia", "Moravia (Mikulov)"),
          v("Spumante di Starý Plzenec", "Starý Plzenec", None, "spumante", "Cecoslovacchia", "Boemia")],
 "fonti": [IPRIMA1, IPRIMA2],
 "tipo_fonte": "archivio", "affidabilita": "alta",
 "note": "[aperta] Due articoli aperti e concordi (CNN Prima), che citano il menu dall'archivio della Cancelleria presidenziale. Bevande: vodka, birra, vino di Mikulov, spumante di Starý Plzenec e brandy slovacco 'Karpatská brandy špeciál'. Vino e annata non precisati nel menu."
})
CENE.append({
 "paese": "Repubblica Ceca", "data": "1985-10-07",
 "ospitante": "Gustav Husak (presidente della Cecoslovacchia)",
 "ospite": "Hafez al-Assad (presidente della Siria), visita ufficiale",
 "occasione": "Pranzo ufficiale in onore del presidente siriano",
 "luogo": "Castello di Praga",
 "piatti": ["Hovezi vyvar se syrovymi tycinkami (brodo di manzo con stecche di formaggio)",
            "Plnena kureci prsa s ananasem, vareny brambory (petto di pollo ripieno con ananas e patate lesse)",
            "Masovy spejle s hranolky (spiedino di carne con patatine)",
            "Prazsky dort (torta 'Praha')"],
 "vini": [v("Rulandske (bianco e rosso, di Mikulov)", None, None, "bianco", "Cecoslovacchia", "Moravia (Mikulov)")],
 "fonti": [IPRIMA1],
 "tipo_fonte": "archivio", "affidabilita": "media",
 "note": "[aperta] Una sola pagina aperta (CNN Prima, menu d'archivio riassunto). Bevande: vodka Stolicnaja come aperitivo, birra Plzensky Prazdroj, vini bianco e rosso di Mikulov (Rulandské), spumante, brandy. Tipo 'bianco' indicativo: la fonte parla di bianco e rosso."
})
CENE.append({
 "paese": "Repubblica Ceca", "data": "1939-06-28",
 "ospitante": "Emil Hacha (presidente)", "ospite": "Cena per soli uomini, ospiti non indicati",
 "occasione": "Cena ufficiale (20:30) al Castello",
 "luogo": "Castello di Praga",
 "piatti": ["Hovezi polevka (brodo di manzo)", "Kreveti a losos v aspiku (gamberetti e salmone in gelatina)",
            "Srnci hrbet s brusinkami (lombata di capriolo con mirtilli rossi)", "Fazolky na masle (fagiolini al burro)",
            "Cokoladova bomba (bomba al cioccolato)"],
 "vini": [], "fonti": [IPRIMA1], "tipo_fonte": "archivio", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (CNN Prima). Vini non riportati. Epoca del Protettorato: usare con cautela come esempio storico."
})
CENE.append({
 "paese": "Repubblica Ceca", "data": "1940-02-08",
 "ospitante": "Emil Hacha (presidente)", "ospite": "Konstantin von Neurath (protettore del Reich)",
 "occasione": "Ricevimento/pranzo in onore di von Neurath",
 "luogo": "Castello di Praga",
 "piatti": ["Brodo", "Candat a langustky v aspiku (luccio e scampi in gelatina)",
            "Daněci kyta s brusinkami (coscia di daino con mirtilli rossi)", "Cokoladova bomba (bomba al cioccolato)"],
 "vini": [], "fonti": [IPRIMA1], "tipo_fonte": "archivio", "affidabilita": "bassa",
 "note": "[aperta] Una pagina aperta (CNN Prima), piatti riassunti; vini non riportati. Epoca del Protettorato. Il 'luccio' potrebbe essere lucioperca: la traduzione del termine ceco 'candat' e' lucioperca."
})
CENE.append({
 "paese": "Repubblica Ceca", "data": "1947-03-07",
 "ospitante": "Edvard Benes (presidente della Cecoslovacchia)", "ospite": "Non indicato",
 "occasione": "Pranzo/cena ufficiale, menu in francese",
 "luogo": "Praga (Castello)",
 "piatti": ["Bouillon", "Mousse de jambon en gelee (mousse di prosciutto in gelatina)", "Dinde roti (tacchino arrosto)", "Creme aux framboises (crema ai lamponi)"],
 "vini": [], "fonti": [IPRIMA2], "tipo_fonte": "archivio", "affidabilita": "bassa",
 "note": "[aperta] Una pagina aperta (CNN Prima). Occasione, ospiti e luogo non precisati con certezza; vini non riportati."
})
CENE.append({
 "paese": "Repubblica Ceca", "data": "2026-01-07",
 "ospitante": "Petr Pavel (presidente della Repubblica Ceca)",
 "ospite": "Andrej Babis (primo ministro), senza mogli",
 "occasione": "Pranzo di Capodanno presidente-premier (non banchetto di Stato)",
 "luogo": "Castello di Praga",
 "piatti": ["Terina z veprového jazyka s krenem, horcici a perlickami stribrnych cibulek (terrina di lingua di maiale con rafano, senape e cipolline)",
            "Grilovany candat s tymianovou omackou, zamecky brambory a pyre z cocky (lucioperca alla griglia con salsa al timo, patate e purea di lenticchie)",
            "Zloutkovy krem s vanilkou (crema ai tuorli alla vaniglia)", "Caffe' e te'"],
 "vini": [v("Sauvignon, pozdni sber", None, 2023, "bianco", "Repubblica Ceca", None)],
 "fonti": ["https://www.blesk.cz/clanek/830426"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (Blesk). Pranzo tra presidente e premier, non per ospiti stranieri: lo metto solo come esempio di menu del Castello. Cantina non indicata. Una nota di stampa (sintesi di ricerca) cita per un altro pranzo di Capodanno il rosso Gryllus 2017 di Novy Saldorf: non verificato."
})

# ---------------- ROMANIA ----------------
CENE.append({
 "paese": "Romania", "data": "2026-05-13",
 "ospitante": "Nicusor Dan (presidente della Romania) e Karol Nawrocki (presidente della Polonia), copresidenza",
 "ospite": "Mark Rutte (NATO), Volodymyr Zelensky e leader del fianco orientale della NATO",
 "occasione": "Pranzo/cena ufficiale del vertice B9 (non visita di Stato bilaterale)",
 "luogo": "Palazzo Cotroceni, Bucarest",
 "piatti": ["Friptura de vita si foie gras (arrosto di manzo e foie gras)", "Mousse de piersica (mousse di pesca)",
            "Menu separato per Rutte: solo carne di manzo e frutti rossi come dolce"],
 "vini": [], "fonti": ["https://www.antena3.ro/actualitate/mark-rutte-nu-a-vrut-foie-gras-si-mousse-de-piersica-la-summitul-b9-si-a-cerut-un-alt-meniu-ce-au-mancat-la-pranz-participantii-788031.html"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (Antena 3). L'articolo mescola 'pranzo' e 'cena': non chiaro quale. Elenco dei piatti probabilmente incompleto; vini non menzionati."
})
CENE.append({
 "paese": "Romania", "data": "2025-05-26",
 "ospitante": "Nicusor Dan (presidente della Romania)",
 "ospite": "Invitati all'insediamento (autorita', artisti, influencer)",
 "occasione": "Ricevimento per l'insediamento del presidente (non banchetto di Stato)",
 "luogo": "Palazzo Cotroceni, Bucarest",
 "piatti": ["Buffet: formaggi romeni, salata de vinete, humus, verdure fresche, salumi",
            "Sarmale de post si cu carne (involtini di cavolo, di magro e di carne)", "Pastrama fragede de berbecut (pastrama di montone)",
            "Pastrav la gratar (trota alla griglia)", "Pulpe de pui rumenite; somon la cuptor; fasole batuta cu ciolan afumat",
            "Macarons, amandine, eclere cu crema de ciocolata, negrese, prajituri cu fructe"],
 "vini": [], "fonti": ["https://www.bzi.ro/meniu-de-lux-la-investitura-lui-nicusor-dan-ce-feluri-de-mancare-au-gustat-invitatii-5268563"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (BZI). Bevande: 'vinuri romanesti e spumanti', whisky, cognac, vermut, analcolici, senza nomi di vino. Buffet di insediamento, quindi poco pertinente: lo segnalo solo come esempio di cucina presidenziale romena."
})

# ---------------- UNGHERIA ----------------
CENE.append({
 "paese": "Ungheria", "data": "1993-05",
 "ospitante": "Arpad Goncz (presidente dell'Ungheria) e autorita' ungheresi (ospitante preciso non indicato)",
 "ospite": "Elisabetta II e principe Filippo, visita di Stato",
 "occasione": "Pranzo durante la visita di Stato (Bugac, Grande Pianura)",
 "luogo": "Csarda (locanda) di Bugac",
 "piatti": ["Friss pogacsa (focaccine fresche, accoglienza)",
            "Hideg kacsa- es libasult (antipasto: arrosto freddo di anatra e oca)",
            "Okorsutes (manzo arrostito)", "Bogracsgulyas (gulasch nel paiolo)", "Hazi sutemenyek (dolci fatti in casa)"],
 "vini": [v("Fehér asztali bor / 'jo magyar borok' (non specificato)", None, None, "bianco", "Ungheria", None)],
 "fonti": ["https://444.hu/2022/09/09/ii-erzsebet-1993-ban-friss-pogacsat-es-feher-asztali-bort-kapott-a-bugaci-csardaban"],
 "tipo_fonte": "stampa", "affidabilita": "media",
 "note": "[aperta] Una pagina aperta (444.hu, 2022). Vini senza nome ne' cantina: 'vino bianco da tavola' e 'buoni vini ungheresi'. La stessa pagina dice che nella visita ci fu anche una cena di gala nella Sala di caccia del Parlamento, ma senza piatti ne' vini."
})
CENE.append({
 "paese": "Ungheria", "data": "1993-05-05",
 "ospitante": "Jozsef Antall (primo ministro) e signora (da verificare)",
 "ospite": "Elisabetta II e principe Filippo, visita di Stato",
 "occasione": "Pranzo ufficiale al ristorante Gundel durante la visita di Stato",
 "luogo": "Ristorante Gundel, Budapest",
 "piatti": ["Ricostruzione 2024 (non il menu originale certo): salmone rosa affumicato con asparagi bianchi e salsa alla salvia",
            "Doppio brodo di piccione con corona di carote e olio al prezzemolo",
            "Vitello 'a la Queen Elizabeth' con purè a corona, riso, fegato d'oca e funghi",
            "Miniatura di parfait alle fragole su cialda a forma di corona"],
 "vini": [],
 "fonti": ["https://welovebudapest.com/en/article/2024/06/26/gastro-experience-the-gundel-celebrity-s-menu-queen-elizabeth-ii-2024/"],
 "tipo_fonte": "stampa", "affidabilita": "bassa",
 "note": "[aperta] Articolo sponsorizzato del 2024: il menu elencato e' quello 'Four Crowns' ricostruito dallo chef Viktor Moldovan sulla base di quello del 1993, quindi non e' garantito identico all'originale. Ospitante (Antall) preso da un riassunto di ricerca, non dalla pagina aperta. Bevande: la regina chiese un gin tonic, Filippo una birra; nessun vino citato."
})

def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "giro2_est.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(CENE, f, ensure_ascii=False, indent=1)
    with open(out, encoding="utf-8") as f:
        d = json.load(f)
    print(len(d), "cene scritte")

if __name__ == "__main__":
    main()
