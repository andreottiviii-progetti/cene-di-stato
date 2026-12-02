# -*- coding: utf-8 -*-
"""Giro 5, sigla "americhe": le voci (dati) dei menu. Usato da giro5_americhe_build.py.
Metodo: pagine di stampa/archivi aperte una per una + dataset NYPL "What's on the menu?" (pubblico dominio)
gia' scaricato in locale (programmi giro5_americhe_nypl.py e giro5_americhe_nypl_voci.py)."""

NYPL = "https://menus.nypl.org/menus/"
LISTA = []


def v(vino, cantina=None, annata=None, tipo="altro", paese=None, regione=None):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
            "paese_vino": paese, "regione_vino": regione}


def add(**k):
    LISTA.append(k)


# ------------------------------------------------------------------ COSTA RICA
add(paese="Costa Rica", data="2014-05-08",
    ospitante="Luis Guillermo Solís, presidente della Repubblica entrante",
    ospite="Circa 200 invitati: principe delle Asturie Felipe di Borbone e capi delle delegazioni straniere (presidenti di Bolivia, El Salvador, Honduras, Panama, Repubblica Dominicana, Ecuador)",
    occasione="Pranzo dopo il passaggio dei poteri e la consegna della fascia presidenziale",
    luogo="Antigua Aduana, San José (la stessa fonte nomina anche il Club Unión; cucina dell'Hotel Intercontinental)",
    piatti=["Ensalada de palmito (insalata di palmito)", "Ensalada de pejibaye (insalata di pejibaye, frutto di una palma)",
            "Atún de corte nacional (tonno)", "Lomito de corte nacional (filetto di manzo)",
            "Trilogía de chiverre, guayaba y coco con mango (tris di zucca chiverre, guaiava e cocco con mango)"],
    vini=[v("Vino (scelta ancora da definire al momento dell'articolo)", tipo="altro")],
    fonti=["https://www.diarioextra.com/noticia/principe-de-asturias-comera-atun-y-lomito/"],
    tipo_fonte="stampa", affidabilita="media",
    note="Menù annunciato dalla direttrice del protocollo prima del pranzo; il vino non era ancora scelto e non è indicato dalla fonte.",
    appunti="Diario Extra (CR). Metadati della pagina contraddittori (2/12/2026 e 5/5/2014): la data 8/5/2014 viene dal contenuto (passaggio di mano di 'giovedì', Stadio Nazionale) e dal calendario. Luogo ambiguo: Club Unión o Antigua Aduana. Menù solo annunciato, non verificato a cena avvenuta.")

add(paese="Costa Rica", data="2022-05-08",
    ospitante="Rodrigo Chaves, presidente della Repubblica",
    ospite="Gabinetto e delegazioni internazionali invitate all'insediamento",
    occasione="Cocktail dopo l'insediamento del presidente",
    luogo="Antigua Aduana, San José",
    piatti=["Tartar de atún siciliano (tartare di tonno)", "Tartar de pejibaye (tartare di pejibaye)",
            "Toureado de lomo (filetto di manzo)", "Patí caribeño con salsa del chef (calzone speziato caraibico)",
            "Pincho de lomo de cerdo con salsa de tamarindo (spiedino di maiale al tamarindo)",
            "Mil hojas de zuchinni con queso de cabra (millefoglie di zucchine e caprino)",
            "Gazpacho de melón con jamón serrano", "Trufas de mocha", "Trufas de chocolate",
            "Pannacotta de vainilla y frutos rojos"],
    vini=[], fonti=["https://www.teletica.com/nacional/tartar-de-pejibaye-pati-y-lomo-de-cerdo-el-menu-del-traspaso-de-poderes_310872"],
    tipo_fonte="stampa", affidabilita="media",
    note="Cocktail di buffet (bocconi e dolci) per gabinetto e delegazioni; la stampa non nomina vini né bevande. In dono agli ospiti un caffè di alta quota.",
    appunti="Teletica. La pagina riporta 8/5/2022 ore 11:45 (insediamento di Chaves). Piatti nell'ordine pubblicato, senza divisione per portata.")

add(paese="Costa Rica", data="2024-11-11",
    ospitante="Rodrigo Chaves, presidente della Repubblica (governo costaricano)",
    ospite="Nayib Bukele, presidente di El Salvador, in visita; imprenditori e invitati nazionali",
    occasione="Cena di Stato per la visita del presidente salvadoregno",
    luogo="Sala principale del Teatro Nacional, San José",
    piatti=[],
    vini=[v("Vino bianco Pinot (52 bottiglie fornite dal ministero degli Esteri per il brindisi)", tipo="bianco")],
    fonti=["https://crhoy.com/nacionales/presidencia-pidio-al-bcie-pagar-cena-para-bukele-organizo-y-armo-lista-de-invitados/",
           "https://semanariouniversidad.com/pais/empresarios-presidentes-de-camaras-dirigentes-de-futbol-y-donantes-de-campana-fueron-invitados-a-cena-de-gala-que-chaves-dedico-a-bukele/"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="Cena offerta dal governo e pagata dalla banca centroamericana BCIE (circa 30.000 dollari); i piatti non sono stati resi noti e del vino è noto solo il tipo.",
    appunti="Data 11 (CRHoy) o 12 novembre (Semanario Universidad). Un giornale dice Pinot, un altro Pinot Grigio: scritto 'Pinot'. Catering: La 22 Gastronomía del Oeste. La Sala Costituzionale ha ordinato di rendere pubblici costi e invitati. Nessun menù trovato.")

# ------------------------------------------------------------------ ECUADOR
add(paese="Ecuador", data="2017-05",
    ospitante="Lenín Moreno, presidente entrante (chef Carlos Gallardo de la Puente)",
    ospite="Circa quindici capi di Stato e di governo delle delegazioni straniere per il passaggio dei poteri",
    occasione="Pranzo per le delegazioni al cambio di comando",
    luogo="Quito (sede non indicata dalla fonte)",
    piatti=["Camarón blanco, atún y trucha andina marinados con babaco, menta y rosas blancas, en gazpacho frío de tomate de árbol con muesli tostado, camote, remolacha frita y oblea de ají (gambero bianco, tonno e trota andina in gazpacho freddo di tomate de árbol)",
            "Pechuga de pintada (gallina di Guinea) en salsa de hongos e ishpingo, con puré de verde en tres texturas (puré di platano verde); ensalada de mango, lechugas baby, tomate cherry y caramelo de maracuyá",
            "Esfera ligera de chocolate con aroma de maqueño, coulis de mortiño, bayas, pétalos de rosa de Tisaleo y cristales de taxo; panes rellenos de frutos secos, bayas y manteca de cacao (sfera di cioccolato con salsa di mortiño e petali di rosa)"],
    vini=[], fonti=["https://www.expreso.ec/actualidad/producto-nacional-menu-invitados-especiales-81488.html"],
    tipo_fonte="stampa", affidabilita="media",
    note="Menù di soli prodotti ecuadoriani (cacao, gambero, trota andina, frutti locali); la stampa non nomina vini.",
    appunti="Expreso (22/5/2017): il pranzo è 'domani'; il cambio di comando di Moreno fu il 24/5/2017, quindi data più probabile 23-24/5: scritto solo 2017-05. I nomi dei piatti vengono da un riassunto in inglese della pagina: 'pintada' per guinea fowl è mia dicitura, da verificare sul testo spagnolo. Testo integrale originale non letto.")

# ------------------------------------------------------------------ REPUBBLICA DOMINICANA
add(paese="Repubblica Dominicana", data="2020-08-16",
    ospitante="Luis Abinader, presidente della Repubblica",
    ospite="Invitati all'insediamento, tra cui il segretario di Stato USA Mike Pompeo e il presidente di Haiti Jovenel Moïse",
    occasione="Pranzo per l'insediamento del presidente (primo mandato)",
    luogo="Salón Las Cariátides, Palazzo Nazionale, Santo Domingo",
    piatti=["Crema Vichyssoise (porro, cipolla, patata, latte e panna)",
            "Ensalada mixta con uvas y queso de cabra",
            "Medallones de langosta sobre nidal de rúcula (medaglioni di aragosta su nido di rucola)",
            "Sea Bass a la plancha con espárragos frescos (branzino alla piastra)",
            "Costillas de cordero al romero con toque de menta (costolette d'agnello al rosmarino)",
            "Tarta de hongos y queso de cabra", "Arroz con plátano maduro y piñones",
            "Soufflé de coco horneado en canasticas de masa filo", "Sublime de Blueberry",
            "Panes, casabe y catibías (pane, pane di manioca e frittelle di manioca)"],
    vini=[], fonti=["https://www.diariolibre.com/actualidad/almuerzo-por-toma-de-posesion-de-abinader-costo-mas-de-rd-10000-por-plato-PO21498241"],
    tipo_fonte="stampa", affidabilita="alta",
    note="Servizio in quattro tempi per 100 persone, fornito da Virginia Schiffino Gourmet Catering (preventivo di circa un milione di pesos). La stampa non nomina i vini.",
    appunti="Diario Libre, 17/9/2020, dal preventivo reso pubblico. Una ricerca web iniziale lo attribuiva al 2024: la fetch mostra invece l'insediamento del 16/8/2020. Per l'insediamento 2024 (16/8/2024, pranzo nello stesso salone, ricevimento alla Fortaleza Ozama il 15/8) nessun menù trovato.")

# ------------------------------------------------------------------ TRINIDAD E TOBAGO
add(paese="Trinidad e Tobago", data="2009-04-18",
    ospitante="Governo di Trinidad e Tobago (primo ministro Patrick Manning), per il Vertice delle Americhe",
    ospite="Capi di Stato e di governo del Vertice delle Americhe e i loro coniugi (tra cui il presidente USA Barack Obama)",
    occasione="Cena ufficiale del Quinto Vertice delle Americhe, con spettacolo culturale",
    luogo="Trinidad (Port of Spain; sede esatta non indicata dalla fonte)",
    piatti=["Home-made plantain, cassava and bhaji cakes with apple papaya chutney (frittelle di platano, manioca e bhaji con chutney di mela e papaya)",
            "Traditional Trinidadian corn soup with savory dumplings and local provisions (zuppa di mais con gnocchi salati)",
            "Lime Sorbet (sorbetto al lime)",
            "Grilled tenderloin of beef with arugula mashed potatoes, Trinidadian tomato chokha and spicy tamarind sauce (filetto di manzo alla griglia, purè alla rucola, chokha di pomodoro e salsa piccante al tamarindo)",
            "\"Kiss of the Hummingbird\" cake with mango ice cream (torta con gelato al mango)"],
    vini=[], fonti=["https://www.cbsnews.com/news/food-fit-for-a-president"],
    tipo_fonte="stampa", affidabilita="media",
    note="Menù riportato da CBS News nella rassegna dei pasti ufficiali del presidente Obama; vini non indicati.",
    appunti="CBS 'Food Fit for a President'. La pagina non nomina l'ospitante: 'governo di Trinidad e Tobago' è dedotto (paese ospite del vertice). Data: la pagina dice 18/4/2009, il vertice fu 17-19/4. Le cene inaugurali del vertice a Cartagena 2012 (Castello di San Felipe) e a Panamá 2015 (Panamá Viejo) hanno menù tenuto riservato: non pubblicato.")

# ------------------------------------------------------------------ GIAMAICA
add(paese="Giamaica", data="2002-02-18",
    ospitante="Governatore generale della Giamaica",
    ospite="Regina Elisabetta II (visita per il Giubileo d'oro) e invitati",
    occasione="Ricevimento per la Regina, con stazioni di cucina ispirate alle parrocchie giamaicane",
    luogo="Giardini di King's House, Kingston",
    piatti=["Mini bammies with escoveitch fish fillets (Port Royal) (piccole focacce di manioca con pesce marinato)",
            "Spicy Black River shrimp on skewers; crab on bammy crackers (Middle Quarters)",
            "Jerk chicken and jerk pork skewers with roast or fried breadfruit, jerk sausage, hard dough bread, boiled janga (Boston Jerk, Portland)",
            "Mini johnny cakes with ackee and saltfish; yam skewers with roast saltfish; roast corn rounds (Faith's Pen, St Ann)",
            "Salads, fruit skewers, curried goat, roti (Gutters, St Elizabeth)",
            "Rum- and liqueur-filled truffles; pones, blue draws, grater cakes, coconut and peanut drops, rum cakes, mini tarts, scones, cheesecakes (Devon House)"],
    vini=[v("Vino (non specificato)", tipo="altro"), v("Rum punch e fruit punch (barra libera)", tipo="altro", paese="Giamaica")],
    fonti=["https://jamaicaobserver.com/2002/02/20/feeding-her-majesty"],
    tipo_fonte="stampa", affidabilita="media",
    note="Ricevimento all'aperto con cucina dell'hotel Le Meridien Pegasus (chef Leon Meredith). Bevande: punch al rum, punch di frutta e vini senza nomi.",
    appunti="Jamaica Observer 20/2/2002 ('Monday evening' = 18/2/2002). Anfitrione non nominato nell'articolo (Governatore generale dedotto dal luogo). Non è una cena di Stato in senso stretto: tenuto per i piatti nazionali.")

add(paese="Giamaica", data="2002-02-19",
    ospitante="Governatore generale della Giamaica (King's House)",
    ospite="Regina Elisabetta II",
    occasione="Pranzo e cena della Regina durante la visita (cucina di casa a King's House)",
    luogo="King's House, Kingston",
    piatti=["Lunch: jerk lamb roast; salad; pineapple-filled pastries with mango and strawberry coulis (agnello arrosto al jerk, insalata, pasticcini all'ananas con salsa di mango e fragola)",
            "Dinner: ginger-marinated chicken breast on sautéed red and green peppers with ginger cream; vegetables; herb-braised potatoes (petto di pollo marinato allo zenzero su peperoni, crema allo zenzero)",
            "Banana and mango mousse; Blue Mountain coffee (mousse di banana e mango, caffè Blue Mountain)"],
    vini=[], fonti=["https://jamaicaobserver.com/2002/02/20/feeding-her-majesty"],
    tipo_fonte="stampa", affidabilita="media",
    note="Menù dei pasti serviti alla Regina a King's House il 19 febbraio 2002; ci fu anche una cena per circa 130 invitati speciali, di cui la stampa non dà il menù.",
    appunti="Stesso articolo; pasti 'di casa', non banchetto. Nessun vino nominato.")

# ------------------------------------------------------------------ NYPL (archivio)
add(paese="Repubblica Dominicana", data="1889-09-01",
    ospitante="Non indicato (cena in onore del presidente Ulises Heureaux)",
    ospite="Ulises Heureaux, presidente della Repubblica Dominicana",
    occasione="Cena in onore del presidente, annotata a mano da un ospite americano dell'albergo",
    luogo="Hotel Philipot, Santo Domingo",
    piatti=["Potage tapioca Crécy (zuppa di tapioca)", "Hors d'oeuvre assortis", "Poisson sauce blanche aux câpres (pesce con salsa bianca ai capperi)",
            "Pâtés de foie gras truffés", "Poulets sautés aux champignons (pollo saltato ai funghi)", "Macédoine de légumes",
            "Filets de bœuf au beurre d'anchois (filetto di manzo al burro d'acciuga)", "Petits pois au beurre", "Dinde rôti (tacchino arrosto)",
            "Asperges à l'huile", "Salade russe", "Desserts assortis"],
    vini=[], fonti=[NYPL + "23257"], tipo_fonte="archivio", affidabilita="media",
    note="Menù in francese conservato dalla Biblioteca pubblica di New York; il cartoncino non riporta vini. Cena d'albergo in onore del presidente, non offerta dal governo.",
    appunti="NYPL menu n. 23257 (dataset aperto, pubblico dominio). Ospitante '?' nel dataset; informazione dalla nota a mano di Nathan Appleton. Grafie normalizzate (Asperjes = Asperges).")

add(paese="Bahamas", data="1898-01-19",
    ospitante="Membri della Legislatura delle Bahamas",
    ospite="Henry M. Flagler (imprenditore ferroviario e alberghiero)",
    occasione="Banchetto in onore di Flagler, con vini abbinati alle portate",
    luogo="Royal Victoria Hotel, Nassau",
    piatti=["Cream of chicken à la reine (crema di pollo)", "Broiled Margate fish, maître d'hôtel (pesce alla griglia)", "Pommes parisienne",
            "Quail en casserole (quaglie in casseruola)", "Filet of beef, bardé Richelieu", "Macédoine fruits au Madère",
            "Asparagus, sauce hollandaise", "Roman punch", "Roast turkey, cranberry sauce", "Roast beef", "Green peas", "Baked sweets (patate dolci)",
            "Boiled new potatoes", "Lettuce and tomatoes", "Vanilla ice cream", "Chocolate soufflé pudding, cream sauce", "Rolls Victoria slices",
            "Macaroons", "Bananas, oranges, nuts, figs, raisins", "Roquefort cheese, Swiss cheese, crackers", "Olives", "Coffee", "Cigars", "Liqueurs"],
    vini=[v("Sherry", tipo="altro", paese="Spagna"), v("Sauterne", tipo="dolce", paese="Francia", regione="Bordeaux"),
          v("Mumm's Extra Dry", cantina="G.H. Mumm", tipo="champagne", paese="Francia", regione="Champagne"),
          v("Château La Rose (grafia del menu)", tipo="rosso", paese="Francia", regione="Bordeaux")],
    fonti=[NYPL + "24123"], tipo_fonte="archivio", affidabilita="media",
    note="Banchetto offerto dalla Legislatura delle Bahamas, allora colonia britannica; vini serviti con le portate. Nessuna annata indicata.",
    appunti="NYPL menu n. 24123. Piatti in ordine di posizione sul cartoncino, vini mescolati nell'elenco del dataset e separati a mano. 'Château La Rose' presumibilmente Bordeaux (Larose), non verificato; cantina esatta ignota.")

add(paese="Bahamas", data="1890-04-10",
    ospitante="Cittadini di Nassau",
    ospite="Sir Ambrose Shea, governatore delle Bahamas",
    occasione="Cena in onore del governatore",
    luogo="Royal Victoria Hotel, Nassau",
    piatti=["Blue Points (ostriche)", "Green turtle à la Bahamian (tartaruga verde)", "Consommé royal", "Baked filet of red snapper, sherry wine sauce",
            "Nassau new potatoes", "Tenderloin of beef larded, mushroom sauce", "Chicken patties Montpensier", "Asparagus, sauce au beurre", "Roman punch",
            "Turkey giblet and cranberry sauce", "Grouse, grape jelly and bread sauce (gallo cedrone)", "Salade", "Boiled new potatoes", "Mashed yams",
            "Baked sweets", "Green peas", "Fried egg plant (melanzana fritta)", "Stewed tomatoes", "Green corn", "Cabinet pudding, brandy sauce",
            "Macaroons", "Mince pie", "Sponge drops", "Fruit cake", "Assorted cakes", "Vanilla ice cream", "Oranges, bananas, nuts, raisins, figs",
            "Olives", "Cheese, crackers", "Coffee", "Liqueurs"],
    vini=[v("Duc de Montebello", tipo="champagne", paese="Francia", regione="Champagne"),
          v("Amontillado Sherry", tipo="altro", paese="Spagna", regione="Jerez"),
          v("Sauterne", tipo="dolce", paese="Francia", regione="Bordeaux"),
          v("Mumm's Extra Dry", cantina="G.H. Mumm", tipo="champagne", paese="Francia", regione="Champagne"),
          v("Château La Rose (grafia del menu)", tipo="rosso", paese="Francia", regione="Bordeaux")],
    fonti=[NYPL + "26076"], tipo_fonte="archivio", affidabilita="media",
    note="Cena offerta da cittadini al governatore britannico delle Bahamas, con tartaruga verde alla bahamense. Nessuna annata indicata.",
    appunti="NYPL menu n. 26076. Dataset: 'CITIZENS OF NASSAUI'. Vini in fondo al cartoncino, separati a mano dai piatti. Non è un banchetto del governo ma un omaggio civico al governatore.")

add(paese="Panama", data="1886-02-28",
    ospitante="Anglo-American Association of the Isthmus of Panama",
    ospite="Ferdinand de Lesseps, promotore del canale di Panama",
    occasione="Banchetto in onore di de Lesseps, con vini a ogni portata e programma di brindisi",
    luogo="Panama (allora dipartimento della Colombia)",
    piatti=["Potage printanier", "Radis, olives, beurre, cornichons, saucisson de Lyon", "Corbine sauce aux huîtres (corvina con salsa di ostriche)",
            "Croquettes de volaille", "Filets de bœuf financière", "Canard aux petits pois (anatra con piselli)", "Galantine de dinde à la moderne",
            "Jambon d'York glacé", "Asperges sauce mousseline", "Haricots verts sautés", "Marcassin rôti (cinghialetto arrosto)", "Dindon truffé rôti",
            "Mouton rôti", "Crème anglo-américaine", "Biscuit de Savoie monté", "Génoise glacée à la vanille", "Pièces en nougat", "Petits gâteaux glacés et fruits"],
    vini=[v("Bordeaux (generico)", tipo="rosso", paese="Francia", regione="Bordeaux"),
          v("Xérès (sherry)", tipo="altro", paese="Spagna", regione="Jerez"),
          v("Château Léoville", cantina="Château Léoville", tipo="rosso", paese="Francia", regione="Bordeaux"),
          v("Sauternes Château Rieussec (grafia 'rienssec')", cantina="Château Rieussec", tipo="dolce", paese="Francia", regione="Bordeaux"),
          v("Bourgogne (generico)", tipo="rosso", paese="Francia", regione="Borgogna"),
          v("Pommard", tipo="rosso", paese="Francia", regione="Borgogna"),
          v("Champagne Veuve Clicquot", cantina="Veuve Clicquot", tipo="champagne", paese="Francia", regione="Champagne")],
    fonti=[NYPL + "24367"], tipo_fonte="archivio", affidabilita="media",
    note="Banchetto privato di un'associazione di residenti, non di Stato; tenuto per i vini con nome di cantina e per il luogo. Menù in francese, senza annate.",
    appunti="NYPL menu n. 24367. Ordine dei vini dal dataset; la riga 'Xeres, Chateau Leoville' potrebbe essere un solo vino o due (sherry e Léoville): separati. Nel 1886 Panama era dipartimento colombiano: paese messo 'Panama' per l'area.")

add(paese="Venezuela", data="1892-01-19",
    ospitante="Napoleón Dominici, commissario del Venezuela",
    ospite="John Rooney e amici",
    occasione="Banchetto del commissario venezuelano a New York, con bandiere americane e venezuelane",
    luogo="Delmonico's, New York",
    piatti=["Huîtres", "Consommé à la New Orleans", "Bisque d'écrevisses", "Palmettes Dominici", "Saumon de l'Oregon, sauce irlandaise",
            "Pommes de terre croquettes", "Selle d'antilope à la Guayra (sella di antilope)", "Choux-fleurs au gratin", "Petits pois à l'américaine",
            "Ailes de poulet à la General Kerwin", "Ris de veau braisés, sauce canadienne", "Haricots panachés", "Sorbet à la Venezuela",
            "Canards à tête rouge à la Rooney (anatre testa rossa)", "Salade de laitues", "Pommes à la General Bolivar", "Gelée aux reines-claudes",
            "Brisselets crème", "Glaces fantaisies", "Petits fours", "Fruits", "Café", "Liqueurs", "Cigares"],
    vini=[v("Sauternes", tipo="dolce", paese="Francia", regione="Bordeaux"),
          v("Château Couffron (grafia del menu, probabile Couffran)", tipo="rosso", paese="Francia", regione="Bordeaux"),
          v("G.H. Mumm & Co., Extra Dry", cantina="G.H. Mumm", tipo="champagne", paese="Francia", regione="Champagne")],
    fonti=[NYPL + "23069"], tipo_fonte="archivio", affidabilita="media",
    note="Banchetto del rappresentante venezuelano a New York (non in Venezuela), con piatti dai nomi venezuelani; acqua Apollinaris in tavola. Senza annate.",
    appunti="NYPL menu n. 23069 (8 pagine). Dataset: sponsor 'COMMISSIONER OF VENEZUELA NAPOLEON DOMINICI', luogo Delmonico's NY, categoria GOVT. 'Chat. Couffron' non identificato con certezza.")
