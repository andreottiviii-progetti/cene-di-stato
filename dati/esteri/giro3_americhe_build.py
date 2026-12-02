# -*- coding: utf-8 -*-
"""Giro 3, sigla "americhe": costruisce giro3_americhe.json.
Rilanciabile: si aggiungono voci in LISTA e si riesegue (sovrascrive il json).
Fonti: NYPL "What's on the menu?" (dataset aperto, pubblico dominio, scaricato in locale),
stampa argentina/cilena/messicana/brasiliana/spagnola, pagine di cantine.
"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "giro3_americhe.json")


def v(vino, cantina=None, annata=None, tipo="altro", paese=None, regione=None):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
            "paese_vino": paese, "regione_vino": regione}


NYPL = "https://menus.nypl.org/menus/"
LISTA = []


def add(**k):
    LISTA.append(k)


# ---------------------------------------------------------------- NYPL (archivio)
add(paese="Brasile", data="1908-01-20",
    ospitante="Governo brasiliano (ministro degli Esteri), per conto del governo",
    ospite="Ufficiali della flotta americana del Pacifico (Great White Fleet)",
    occasione="Banchetto in onore della flotta americana",
    luogo="Palácio Monroe, Rio de Janeiro",
    piatti=["Potage à l'Aurore", "Darne de Garoupa, sauce béarnaise (trancio di cernia)",
            "Selle de mouton à la Chevreuse (sella di montone)", "Chartreuse de gibier",
            "Pâté de foie gras en belle-vue", "Punch Dantzick",
            "Dinde farcie aux marrons (tacchino ripieno di castagne)", "Jambon d'York",
            "Pointes d'asperges à la romaine", "Gâteaux mille-feuilles", "Glace pralinée",
            "Desserts", "Fruits", "Café", "Liqueurs", "Cognac"],
    vini=[v("Sherry", tipo="altro", paese="Spagna"),
          v("Saint-Julien", tipo="rosso", paese="Francia", regione="Bordeaux"),
          v("Chablis", tipo="bianco", paese="Francia", regione="Borgogna"),
          v("Madère", tipo="altro", paese="Portogallo", regione="Madeira"),
          v("Dausac (grafia del menu, cru non identificato)", tipo="altro", paese="Francia"),
          v("Moulin-à-Vent", tipo="rosso", paese="Francia", regione="Beaujolais"),
          v("Clicquot (scritto \"Cliquot\")", tipo="champagne", paese="Francia", regione="Champagne"),
          v("Porto", tipo="dolce", paese="Portogallo", regione="Douro"),
          v("Pommery", tipo="champagne", paese="Francia", regione="Champagne")],
    fonti=[NYPL + "23845"], tipo_fonte="archivio", affidabilita="alta",
    note="[aperta] Menu NYPL n. 23845 (dataset aperto Menu/MenuItem/Dish, pubblico dominio), trascrizione dei piatti e dei vini dal cartoncino, menu in francese con programma dell'orchestra. Vini senza cantina né annata. Piatti e vini sono riordinati: nel dataset sono mescolati per posizione sulla pagina. Il campo sponsor dice 'offerto a nome del governo brasiliano dal ministro di Stato delle Relazioni estere'.")

add(paese="Cile", data="1906-09-03",
    ospitante="Legazione degli Stati Uniti a Santiago (invito al presidente della Repubblica e signora e a Elihu Root e signora)",
    ospite="Segretario di Stato USA Elihu Root, in visita in America del Sud, e il presidente cileno",
    occasione="Cena per la visita di Root (biglietto-segnaposto della signora Root)",
    luogo="Legazione degli Stati Uniti, Santiago",
    piatti=["Caviar en bloc", "Consommé royal", "Corbine au sauce nationale (corvina, grafia del menu)",
            "Foule chilien (grafia del menu)", "Pâté de foie gras en gelée",
            "Filet de boeuf aux champignons", "Asperges naturelles",
            "Dinde rôti, salade du pays", "Pudding à la Seattle", "Glace", "Fruits", "Café", "Liqueurs"],
    vini=[v("Sauternes 1900", annata=1900, tipo="dolce", paese="Francia", regione="Bordeaux"),
          v("Margaux 1895", annata=1895, tipo="rosso", paese="Francia", regione="Bordeaux"),
          v("Epernay Réservée (spumante di Épernay)", tipo="champagne", paese="Francia", regione="Champagne")],
    fonti=[NYPL + "25315"], tipo_fonte="archivio", affidabilita="media",
    note="[aperta] Menu NYPL n. 25315. Il campo sponsor (scritto in modo approssimativo) elenca 'presidente della Repubblica e signora e il signor Elihu Root e signora' come invitati; il luogo è la legazione USA a Santiago, quindi chi offre la cena è la legazione americana. Menu in francese con piatti cileni (corvina, 'foule chilien'). Annate dei due vini scritte sul cartoncino; cantine non indicate.")

add(paese="Brasile", data="1906-07-30",
    ospitante="Lloyd C. Griscom, ministro (ambasciatore) degli Stati Uniti",
    ospite="Segretario di Stato Elihu Root e signora",
    occasione="Cena in onore del segretario di Stato USA in visita a Rio",
    luogo="Ambasciata/legazione degli Stati Uniti, Rio de Janeiro",
    piatti=["Consommé julienne", "Bouchées à la badoise", "Loup de mer mousseline", "Tournedos gastronome",
            "Chaud-froid à l'écossaise", "Baron de pré-salé", "Cresson", "Asperges en branches, sauce d'Isigny",
            "Glace brésilienne", "Gâteau moka", "Gnocchi à la napolitaine"],
    vini=[],
    fonti=[NYPL + "23689"], tipo_fonte="archivio", affidabilita="media",
    note="[aperta] Menu NYPL n. 23689, in francese. Il dataset non riporta vini per questa cena (nessuna voce di bevanda trascritta). Cena offerta dalla delegazione americana, non dal governo brasiliano.")

add(paese="Cuba", data="1906-03-31",
    ospitante="Organizzatori: gen. Pedro E. Betancourt e dott. Abdón Trémols",
    ospite="Gen. Domingo Méndez Capote, vicepresidente eletto della Repubblica di Cuba",
    occasione="Banchetto in onore del vicepresidente eletto",
    luogo="L'Avana",
    piatti=["Hors d'oeuvre", "Bisque d'écrevisses", "Pargo à la Chambord (dentice)",
            "Filet de boeuf à la financière", "Punch au kirsch", "Dindonneaux rôtis au jus",
            "Salade russe", "Biscuit glacé", "Fruits", "Café", "Liqueurs", "Sigari \"Castañeda\""],
    vini=[v("Sauternes", tipo="dolce", paese="Francia", regione="Bordeaux"),
          v("Chambertin", tipo="rosso", paese="Francia", regione="Borgogna"),
          v("Xerez (Jerez)", tipo="altro", paese="Spagna", regione="Andalusia"),
          v("Champagne Moët & Chandon", cantina="Moët & Chandon", tipo="champagne", paese="Francia", regione="Champagne")],
    fonti=[NYPL + "26116"], tipo_fonte="archivio", affidabilita="media",
    note="[aperta] Menu NYPL n. 26116, in francese, con lunga lista di commensali e programma del concerto. Banchetto politico privato in onore di un vicepresidente eletto, non cena di Stato in senso stretto. Vini senza annata.")

add(paese="Cuba", data="1906-05-31",
    ospitante="Colonia spagnola di Cuba",
    ospite="Re Alfonso XIII e Vittoria Eugenia di Battenberg (nozze celebrate a Madrid il 31/5/1906)",
    occasione="Banchetto per le nozze reali spagnole",
    luogo="L'Avana",
    piatti=["Crème d'asperges à la Régence", "Petites corbeilles suprême de volaille", "Poisson garni à la Charles-Quint",
            "Épigrammes d'agneau aux artichauts", "Chaud-froid de perdreaux aux truffes", "Petits pois à l'anglaise",
            "Pièce de boeuf au cresson", "Salade mignon", "Glace à la Battenberg", "Parfait Bourbon", "Fruits, fromages"],
    vini=[v("Xérès \"Viña Palmas\" (grafia del menu: 'Vina Plmas')", cantina="Marqués de Bonanza", tipo="altro", paese="Spagna", regione="Jerez"),
          v("Bordeaux 1878 Château Haut-Brion", cantina="Château Haut-Brion", annata=1878, tipo="rosso", paese="Francia", regione="Bordeaux"),
          v("Château d'Yquem 1884 (scritto 'Chateau Iquen')", cantina="Marquis de Lur-Saluces", annata=1884, tipo="dolce", paese="Francia", regione="Sauternes"),
          v("Chambertin 1890", cantina="Jules Garnier", annata=1890, tipo="rosso", paese="Francia", regione="Borgogna"),
          v("Johannisberger 1877", cantina="M. Dietrich", annata=1877, tipo="bianco", paese="Germania", regione="Rheingau"),
          v("Moët & Chandon (White seal)", cantina="Moët & Chandon", tipo="champagne", paese="Francia", regione="Champagne"),
          v("Louis Roederer (Grand vin sec)", cantina="Louis Roederer", tipo="champagne", paese="Francia", regione="Champagne")],
    fonti=[NYPL + "24543"], tipo_fonte="archivio", affidabilita="media",
    note="[aperta] Menu NYPL n. 24543. NON è una cena di Stato: banchetto della comunità spagnola dell'Avana (Cuba era già repubblica indipendente). Incluso perché ha vini con cantina e annata molto precisi (1877-1890). Menu in francese, resto del materiale in spagnolo.")

add(paese="Stati Uniti", data="1907-12-21",
    ospitante="Delegazioni alla Conferenza di pace centroamericana (Guatemala, Honduras, Nicaragua, El Salvador, Costa Rica)",
    ospite="Delegati e invitati della Conferenza",
    occasione="Cena delle delegazioni della Conferenza di pace centroamericana",
    luogo="New Willard Hotel, Washington",
    piatti=["Astrakhan caviar", "Lynnhaven oysters", "Celery, salted nuts, radishes, olives", "Clear green turtle (zuppa di tartaruga)",
            "Potomac bass sauté meunière", "Mignon of lamb with new green peas", "Lobster à la Newburg",
            "Punch, crème Yvette", "Roast quail", "Chiffonade salad", "Plombière marron", "Cakes", "Coffee", "Cigars, cigarettes"],
    vini=[v("Rüdesheimer", tipo="bianco", paese="Germania", regione="Rheingau"),
          v("Mumm's Extra Dry", cantina="G.H. Mumm", tipo="champagne", paese="Francia", regione="Champagne"),
          v("Rye whiskey", tipo="liquore", paese="Stati Uniti"),
          v("Scotch whiskey", tipo="liquore", paese="Regno Unito", regione="Scozia"),
          v("White Rock (acqua)", tipo="altro", paese="Stati Uniti"),
          v("Liqueurs", tipo="liquore")],
    fonti=[NYPL + "14457"], tipo_fonte="archivio", affidabilita="media",
    note="[aperta] Menu NYPL n. 14457. Cena diplomatica a Washington, non della Casa Bianca; messa qui per l'area America centrale. Senza annate.")

# ---------------------------------------------------------------- Argentina e dintorni
add(paese="Argentina", data="2016-03-23",
    ospitante="Mauricio Macri (presidente) e Juliana Awada",
    ospite="Barack Obama (presidente USA), visita ufficiale",
    occasione="Cena di gala per Obama (circa 400 invitati)",
    luogo="Centro Cultural Kirchner, Buenos Aires",
    piatti=["Tiradito de higo, burratita, verdes tiernos, speck ahumado y focaccia de aceitunas (fichi, burrata, speck affumicato, focaccia alle olive)",
            "Jarrete de cordero horneado lentamente, papas \"dominó\", crema de berenjena ahumada y ensalada de tomates \"antiguos\" (stinco di agnello)",
            "Pavlova de duraznos frescos y ananá, con helado de mascarpone y vainilla"],
    vini=[v("Chardonnay", cantina="Catena Zapata", tipo="bianco", paese="Argentina", regione="Mendoza"),
          v("Malbec", cantina="Catena Zapata", tipo="rosso", paese="Argentina", regione="Mendoza")],
    fonti=["https://www.lagaceta.com.ar/nota/675464/nacional/macri-obama-su-visita-momento-perfecto.html",
           "https://www.infocampo.com.ar/?p=347204"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] La Gaceta e Infocampo, catering di Eat (Tommy Perlberger e Josie Bridge). Vini: solo cantina e vitigno, mai etichetta né annata. Il titolo di Infocampo parla di 'cordero horneado' e 'torre de trucha', ma il corpo dell'articolo descrive stinco di agnello e non cita trota: tengo la versione del corpo. Altri giornali (Cronista, La Patilla) ricordano la serata del tango.")

add(paese="Argentina", data="2016-03-23",
    ospitante="Mauricio Macri (presidente)",
    ospite="Barack Obama (presidente USA)",
    occasione="Pranzo a buffet prima della cena di gala",
    luogo="Casa Rosada, Buenos Aires",
    piatti=["Langostinos con guacamole", "Lomo marinado con chimichurri", "Salmón con crema de limón",
            "Burrata y jamón con oliva", "Rúcula con parmesano", "Tortas surtidas"],
    vini=[],
    fonti=["https://www.infocampo.com.ar/?p=347204"], tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Infocampo: pranzo a buffet curato dallo chef Dante Liporace. Nessun vino citato.")

add(paese="Argentina", data="2019-03-25",
    ospitante="Mauricio Macri e Juliana Awada",
    ospite="Re Felipe VI e regina Letizia di Spagna, visita di Stato",
    occasione="Cena di gala in onore dei sovrani spagnoli",
    luogo="Centro Cultural Kirchner, Buenos Aires",
    piatti=["Centolla patagónica con papas crocantes, crema de berro, palta y granada (granchio reale della Patagonia, crema di crescione, avocado, melograno)",
            "Trucha de lago con boniatos, morillas, endibias y uvas (in alternativa cordero con la stessa guarnizione)",
            "Soufflé de dulce de leche con helado y salsa de vainilla; postre especial con frutas de estación"],
    vini=[v("Angélica Zapata Chardonnay", cantina="Catena Zapata", tipo="bianco", paese="Argentina", regione="Mendoza"),
          v("Angélica Zapata Malbec", cantina="Catena Zapata", tipo="rosso", paese="Argentina", regione="Mendoza")],
    fonti=["https://www.infogastronomica.com.ar/vino-argentino-centolla-patagonica-y-trucha-de-lago-las-delicias-con-las-que-agasajaron-a-los-reyes-de-espana/",
           "https://news.agrofy.com.ar/noticia/180068/sabores-argentinos-cena-honor-cual-fue-menu-reyes-espana-argentina",
           "https://www.ambito.com/cena-gala-mensajes-campana-electoral-n5022834"],
    tipo_fonte="stampa", affidabilita="alta",
    note="[aperta] Chef Pablo Massey. Infogastronomica nomina i due vini (Angélica Zapata, Catena Zapata) senza annata; Agrofy dice solo 'Chardonnay y Malbec' senza cantina: le fonti non si contraddicono. Più menu per vegetariani e celiaci. Il trancio di trota con 'morcillas' (Agrofy) o 'morillas' (Infogastronomica): tengo 'morillas' (porcini/morchelle), dubbio sul testo.")

add(paese="Argentina", data="2018-03-06",
    ospitante="Mauricio Macri e Juliana Awada",
    ospite="Re Harald V e regina Sonja di Norvegia, visita di Stato (con 50 imprenditori norvegesi)",
    occasione="Pranzo ufficiale per i sovrani norvegesi",
    luogo="Museo della Casa de Gobierno (Casa Rosada), Buenos Aires",
    piatti=["Trucha ahumada con rösti y palta (trota affumicata, rösti, avocado)",
            "Lomo glaseado a la dijonesa con zanahorias especiales y tomate confitado",
            "Duraznos grillados con crema de pistacho y almendras crocantes"],
    vini=[v("Vini DV Catena (etichette non nominate)", cantina="Catena Zapata (linea DV Catena)", tipo="altro", paese="Argentina", regione="Mendoza"),
          v("Baron B extra brut", cantina="Baron B", tipo="spumante", paese="Argentina", regione="Mendoza")],
    fonti=["https://lanacion.com.ar/politica/que-almorzaron-macri-awada-y-los-reyes-de-noruega-nid2114604"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] La Nación, 6/3/2018 (data = giorno della notizia, 'hoy'). Il giornale dice 'vinos de DV Catena' e spumante Baron B extra brut; regione di Baron B dedotta (produttore argentino di spumanti, non verificata nel testo). Nessuna annata.")

add(paese="Mercosur", data="2012-06-28",
    ospitante="Ernesto Catena, presidente di Bodegas Escorihuela Gascón (invitati dei presidenti del vertice Mercosur)",
    ospite="Cristina Fernández de Kirchner, José Mujica, Evo Morales, governatore di Mendoza Francisco Pérez, ministri degli Esteri",
    occasione="Cena in cantina durante il vertice Mercosur di Mendoza",
    luogo="Sala del Tonel, Bodegas Escorihuela Gascón, Godoy Cruz, Mendoza",
    piatti=["Empanadas mendocinas (accoglienza)", "Sopa de humita con albahaca y crocante de parmesano",
            "Chivito de Malargüe con papas torneadas y espinacas", "Tableton mendocino con chocolate tibio y helado"],
    vini=[v("Blend Presidencial (85% Malbec, 10% Cabernet Sauvignon, 5% Syrah), creato per l'occasione", cantina="Escorihuela Gascón", annata=None, tipo="rosso", paese="Argentina", regione="Mendoza")],
    fonti=["https://mercado.com.ar/protagonistas/bodegas-escorihuela-gascon-agasaja-a-jefes-y-jefas-de-estado-del-mercosur"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Menu del ristorante 1884 (chef Francis Mallmann). L'articolo è del 2/7/2012 e indica '28 de junio' senza anno: il vertice Mercosur di Mendoza fu a fine giugno 2012. Annata del Blend non indicata; una bottiglia regalata a ciascun presidente. Il testo parla anche di 'una selezione dei migliori vini della cantina' senza nomi.")

# ---------------------------------------------------------------- Cuba, Spagna
add(paese="Cuba", data="2016-03-21",
    ospitante="Raúl Castro (presidente)",
    ospite="Barack Obama (presidente USA), visita storica",
    occasione="Cena di Stato per Obama",
    luogo="Palacio de la Revolución, L'Avana",
    piatti=["Crema dorada con ron Caney e scaglie di prosciutto (primo piatto: 'crema dorada sazonada con ron Caney, con virutas de jamón')",
            "Lechón asado al horno a la cubana con tamales y mariquitas (maialino arrosto, tamales, chips di platano)"],
    vini=[v("Milmanda 2012", cantina="Bodegas Torres", annata=2012, tipo="bianco", paese="Spagna", regione="Conca de Barberà"),
          v("Vega Sicilia Único 2007", cantina="Vega Sicilia", annata=2007, tipo="rosso", paese="Spagna", regione="Ribera del Duero")],
    fonti=["https://www.torres.es/en/news/milmanda-2012-bodegas-torres-president-castros-cuban-state-dinner-honor-president-obama"],
    tipo_fonte="cantina", affidabilita="media",
    note="[aperta] Fonte: comunicato della cantina Torres (interessata a dirlo). Il testo cita Milmanda col primo piatto e Vega Sicilia Único col secondo. Piatti tradotti dal riassunto inglese della pagina; testo originale spagnolo non verificato. Regioni dei vini non scritte nella pagina: sono quelle note dei due vini.")

add(paese="Spagna", data="2023-05-03",
    ospitante="Re Felipe VI e regina Letizia",
    ospite="Gustavo Petro (presidente della Colombia) e Verónica Alcocer, visita di Stato",
    occasione="Cena di gala della visita di Stato del presidente colombiano (circa 110 invitati)",
    luogo="Palacio Real, Comedor de Gala, Madrid",
    piatti=["Ensalada verde", "Lubina con sabores del Mediterráneo (branzino)", "Haba de cacao (dolce)"],
    vini=[],
    fonti=["https://www.vozpopuli.com/espana/petro-acude-sin-frac-protocolario-cena-con-felipe-vi-tiene-ver-elites-antidemocracia.html"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Menu del Celler de Can Roca secondo Vozpopuli (articolo del 3/5/2023, ore 22:15, che descrive la cena come chiusura del primo giorno di visita: la data della cena è quindi il 3/5, dedotta). Nessun vino citato: i Roca sono famosi per gli abbinamenti ma la fonte non li riporta. Petro e delegazione senza frac.")

add(paese="Spagna", data="2017-02",
    ospitante="Mauricio Macri (presidente argentino) e Juliana Awada",
    ospite="Re Felipe VI e regina Letizia",
    occasione="Cena di ricambio offerta da Macri ai sovrani durante la sua visita di Stato in Spagna (più di 300 invitati: Vargas Llosa, Aznar, Simeone, Tini Stoessel)",
    luogo="Palacio de El Pardo (piano terra), Madrid",
    piatti=["Locro", "Minichoripanes redondos (mini panini col chorizo)", "Guiso"],
    vini=[v("Vino argentino (non nominato)", cantina=None, annata=None, tipo="altro", paese="Argentina", regione=None)],
    fonti=["https://www.diariodecuyo.com.ar/politica/Locro-y-Antonia-en-la-cena-de-Macri-para-los-reyes-20170224-0018.html"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="[aperta] Diario de Cuyo del 24/2/2017, senza data esatta della cena (probabilmente 23/2). Il vino è citato come 'vino' senza altro; ho scritto 'argentino' perché Macri era l'ospite e la serata voleva essere argentina, ma NON è detto dalla fonte. Titolo: 'Locro y Antonia' (Antonia = la figlia di Macri). La cena di gala dei Reali al Palazzo Reale (22/2/2017) è nota, ma il menu non è stato trovato.")

add(paese="Cumbre Iberoamericana", data="2026-11-04",
    ospitante="Re Felipe VI e regina Letizia",
    ospite="Capi di Stato e di governo del XXX Vertice iberoamericano (circa 80 commensali; assenti i presidenti di Brasile, Messico e l'argentino Milei)",
    occasione="Cena di gala della XXX Cumbre Iberoamericana, dopo la cerimonia al Teatro Real",
    luogo="Palacio Real, Comedor de Gala, Madrid",
    piatti=["Consomé de bosque con plantas aromáticas y setas, crujiente de semillas, levadura tostada y champiñones",
            "Ensalada templada de ternera",
            "Pixín (rana pescatrice asturiana) con ensalada de acelgas aliñadas con vinagreta de almejas y salsa de manzanas de llagar"],
    vini=[],
    fonti=["https://www.vozpopuli.com/dolcevita/la-reina-letizia-aitana-sanchez-gijon-ayuso-y-yolanda-diaz-los-looks-en-la-gala-inaugural-de-la-cumbre-iberoamericana-y-el-menu-con-guino-asturiano-que-degustaron.html"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Vozpopuli 5/11/2026: menu 'con guiño asturiano'; l'articolo non elenca dolce né bevande. 'Pixín' è il nome asturiano della rana pescatrice (traduzione mia). Le fonti di altri giornali (Primicias, La Tribuna) confermano la cena ma il testo di La Tribuna non era leggibile (403).")

# ---------------------------------------------------------------- Brasile
add(paese="Brasile", data="2025-04-22",
    ospitante="Luiz Inácio Lula da Silva (presidente)",
    ospite="Gabriel Boric (presidente del Cile)",
    occasione="Pranzo ufficiale all'Itamaraty",
    luogo="Palácio do Itamaraty, Brasília",
    piatti=["Creme de pirarucu envolto em alga nori, finalizado com bottarga do projeto A.Mar",
            "Pirarucu grelhado na manteiga de sálvia",
            "Vatapá em cestinha, creme de camarão, castanha de caju, leite, pão e legumes salteados no dendê, sobre massa filo",
            "Frango com quiabo como recheio de pãozinho caipira com queijo",
            "Nhoque com banana-da-terra e fonduta de grana padano",
            "Creme de batata-baroa com ragu de costelinha de porco",
            "Arroz cremoso de cogumelos e alho-poró, com taioba",
            "Farofa crocante de legumes tostados, com pequi"],
    vini=[],
    fonti=["https://blogs.correiobraziliense.com.br/lianasabo/fabiana-pinheiro-do-sallva-assinou-menu-do-almoco-entre-lula-e-gabriel-boric-no-itamaraty/"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Correio Braziliense (blog Liana Sabo, 22/4/2025): menu della chef Fabiana Pinheiro (Sallva Bar & Ristorante) su invito della curatrice gastronomica dell'Itamaraty Morena Leite. L'articolo non nomina ospitante né bevande. Lula come ospitante è dedotto (visita ufficiale a Brasília).")

add(paese="G20", data="2024-11-18",
    ospitante="Luiz Inácio Lula da Silva (presidente del Brasile, presidenza di turno)",
    ospite="Leader del G20 (summit di Rio de Janeiro)",
    occasione="Pranzo di lavoro dei leader, primo giorno",
    luogo="Museu de Arte Moderna (MAM), Rio de Janeiro",
    piatti=["Tomate recheado com cuscuz nordestino, legumes salteados e folhas",
            "Pirarucu com purê de mandioca e farofa de tucupi (a scelta: espeto de costela com 'rubacão'; arroz cremoso paraibano com queijo coalho)",
            "Nhoque de mandioquinha (vegetariano)",
            "Pudim e mousse de castanha-do-pará"],
    vini=[v("Succhi tipici (cupuaçu, graviola, caju, goiaba, ananas con cymbopogon)", tipo="altro", paese="Brasile")],
    fonti=["https://diariodopara.com.br/noticias/brasil/com-janja-no-comando-cardapios-do-g20-incluem-pirarucu-e-tucupi",
           "https://istoe.com.br/cuscuz-nordestino-e-pirarucu-veja-o-que-foi-servido-em-almoco-de-lideres-do-g20"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Diário do Pará e IstoÉ. Pranzo di lavoro: niente alcol. Discordanza sulla data: Diário do Pará lo mette lunedì 18/11, il riassunto di IstoÉ dice 'segunda-feira, 19' (il 19/11/2024 era un martedì); tengo il 18. Menu supervisionato dalla first lady Janja con l'Itamaraty; chef Morena Leite (cucina del MAM).")

add(paese="G20", data="2024-11-18",
    ospitante="Luiz Inácio Lula da Silva (presidente del Brasile)",
    ospite="Leader del G20 (summit di Rio de Janeiro)",
    occasione="Cocktail/cena di ricevimento ufficiale dei leader, sera del primo giorno",
    luogo="Rio de Janeiro (Museu de Arte Moderna)",
    piatti=["Galinhada", "Arroz carreteiro", "Ravióli de tapioca", "Mini abóbora com carne-seca e couve"],
    vini=[v("Bevande alcoliche servite ma non nominate", tipo="altro")],
    fonti=["https://diariodopara.com.br/noticias/brasil/com-janja-no-comando-cardapios-do-g20-incluem-pirarucu-e-tucupi"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="[aperta] Diário do Pará: 'coquetel formal' del lunedì sera con alcol servito, senza nomi. Il governo parla di 'jantar de recepção oficial'; il luogo esatto della sera non è confermato nell'articolo.")

add(paese="G20", data="2024-11-19",
    ospitante="Luiz Inácio Lula da Silva (presidente del Brasile)",
    ospite="Leader del G20 (summit di Rio de Janeiro)",
    occasione="Pranzo dei leader, secondo giorno",
    luogo="Rio de Janeiro",
    piatti=["Moqueca baiana", "Picadinho com rösti de mandioca", "Nhoque de mandioquinha (vegetariano)"],
    vini=[],
    fonti=["https://diariodopara.com.br/noticias/brasil/com-janja-no-comando-cardapios-do-g20-incluem-pirarucu-e-tucupi"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="[aperta] Diário do Pará, martedì 19/11 dalle 15. Luogo e bevande non indicati.")

# ---------------------------------------------------------------- Messico, Cile, Paraguay
add(paese="Messico", data="2018-12-01",
    ospitante="Andrés Manuel López Obrador (appena insediato)",
    ospite="Capi di Stato stranieri (tra gli altri Felipe VI e Nicolás Maduro), partiti, imprenditori",
    occasione="Pranzo dopo la cerimonia di insediamento",
    luogo="Palacio Nacional, Salón de Tesorería, Città del Messico",
    piatti=["Ensalada de calabazas criollas en cama de pipián", "Crema de huitlacoche",
            "Costilla en salsa de achiote con esquites y molote de plátano",
            "Dulce de zapote negro con nieve de mandarina; calabaza de Castilla con crema montada de vainilla y garapiñados"],
    vini=[],
    fonti=["https://www.quien.com/politica/2018/12/02/estos-son-los-platillos-que-se-sirvieron-despues-de-la-toma-de-posesion-de-amlo"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Quién (2/12/2018). Chef Gabriela Cámara; musica della Camerata Instrumental de México. Nessuna bevanda alcolica: la giornalista Lourdes Mendoza scrisse su Twitter 'NO hay bebidas alcohólicas en la comida'. Costo totale del banchetto dichiarato dopo: oltre 41 milioni di pesos (El Universal, via Zeta Tijuana, aprile 2019, non letto per intero). El Sol de México (403) ha il titolo con huitlacoche e zapote, confermando.")

add(paese="Cile", data="2022-03-11",
    ospitante="Governo cileno / Irina Karamanos, prima dama entrante (catering coordinato da Karen Morales e Adrián Sepúlveda)",
    ospite="Delegazioni straniere e capi di Stato presenti all'insediamento di Gabriel Boric (circa 100 consiglieri)",
    occasione="Pranzo per il cambio di comando (insediamento Boric)",
    luogo="Cerro Castillo (residenza presidenziale), Viña del Mar",
    piatti=["Cuatro bocados de cóctel", "Lengua laminada con salsa de atún", "Carrilleras con porotos granados y morcilla",
            "Mote con huesillos (postre)", "Alternativa vegana: berenjena asada con hummus, con humitas"],
    vini=[],
    fonti=["https://www.df.cl/df-mas/coffee-break/lengua-porotos-granados-y-mote-con-huesillos-el-menu-que-prepara"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Diario Financiero (11/3/2022): menu della chef Carolina Bazán (restaurant Ambrosía). Il giornale non dice quali bevande. Colazione dello stesso giorno per i vicini di Cerro Castillo (non inclusa). Luogo: Cerro Castillo si trova a Viña del Mar, dedotto.")

add(paese="Cile", data="2026-03-11",
    ospitante="José Antonio Kast (presidente) e María Pía Adriasola",
    ospite="Più di 1.000 invitati: ministri, imprenditori, diplomatici, sindaci, ex presidente Frei, ecc.",
    occasione="Ricevimento per l'insediamento presidenziale",
    luogo="Palacio de La Moneda, Patio de los Naranjos, Santiago",
    piatti=["Brochetas de tomate y queso", "Sopaipillas con pebre",
            "Quattro stazioni regionali (campo, sur, costa, dulces); stazione centrale: gran pierna de jamón caramelizada",
            "In ollas de Pomaire: lasaña, cerdo con pastelera, ñoquis, risotto de cordero"],
    vini=[v("Vino cileno donato da sette cantine (non nominate)", cantina=None, annata=None, tipo="altro", paese="Cile", regione=None)],
    fonti=["https://www.df.cl/df-mas/coffee-break/empresarios-alcaldes-y-diplomaticos-y-un-menu-inspirado-en-un-recorrido"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Diario Financiero (14/3/2026): catering di Sofía Jottar, 250 persone di servizio. Il giornale dice che il vino è stato donato da sette cantine ma non le nomina. Cocktail di ricevimento, non cena di Stato.")

add(paese="Paraguay", data="2023-08",
    ospitante="Santiago Peña (presidente) e Leticia Ocampos",
    ospite="Delegazioni straniere all'insediamento (circa 170 invitati speciali)",
    occasione="Primo pranzo presidenziale dopo l'insediamento",
    luogo="Mburuvicha Róga (residenza presidenziale), Asunción",
    piatti=["Esfera de vori vori sin caldo, con crema de queso paraguayo y crocante de chipa guasu (benvenuto)",
            "Pira caldo de surubí del río Paraná, en bisque de sus propios sabores",
            "Costilla chaqueña braseada seis horas, con aligot de mandioca y poroto manteca salteado con calabaza al rescoldo",
            "Volcán de miel negra (inspirado en la torta hû), mousse de cítricos, cheesecake de queso Paraguay, dulce de mamón con caramelo de yerba mate"],
    vini=[],
    fonti=["https://www.ultimahora.com/talleyrand-presento-exquisita-fusion-de-sabores-en-primer-almuerzo-presidencial",
           "https://www.ultimahora.com/chefs-pusieron-un-pedacito-del-paraguay-en-menu"],
    tipo_fonte="stampa", affidabilita="media",
    note="[aperta] Ultima Hora, due articoli del 18 e 19/8/2023 (catering Talleyrand, chef Fabián Delgado e Mario Villamayor; menu scelto dalla prima dama). L'insediamento di Peña fu il 15/8/2023: la data del pranzo è dedotta, non scritta. Ho unito i due articoli perché i piatti coincidono (volcán de miel negra, cheesecake di formaggio). Nessuna bevanda citata.")

# ---------------------------------------------------------------- Caraibi
add(paese="Belize", data="2022-03-21",
    ospitante="Chef Sean Kuylen e squadra, per la celebrazione di San Ignacio (visita reale)",
    ospite="Principe William e Kate, duchi di Cambridge",
    occasione="Banchetto/celebrazione di cucina e cultura maya a San Ignacio",
    luogo="San Ignacio, distretto di Cayo",
    piatti=["Tortillas fatte a mano", "Due maiali interi marinati 14 ore in annatto (recado)",
            "Reina blanco (pollo ripieno di zafferano, capperi, olive e mandorle, in brodo di recado bianco)",
            "Brazo de reina (relleno negro con masa, chaya e salsa di pomodoro)"],
    vini=[],
    fonti=["https://archive.channel5belize.com/?p=232214"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="[aperta] Channel 5 Belize del 18/3/2022, descrive il programma PREVISTO per lunedì (21/3), non quello poi servito. Il testo non cita bevande e il banchetto non è una cena di Stato in senso stretto.")

add(paese="Commonwealth (CHOGM)", data="2026-11",
    ospitante="Re Carlo III e regina Camilla",
    ospite="84 delegati del Commonwealth: primi ministri, alti commissari (tra cui Gaston Browne, Feleti Teo, Anthony Albanese, Philip Davis)",
    occasione="Cena ufficiale dei capi di governo del Commonwealth (CHOGM)",
    luogo="Blue Waters Resort, Antigua e Barbuda",
    piatti=["Insalata di avocado, fagiolini, uova di quaglia e pomodorini con pesto",
            "Papillote di mahi-mahi al vapore con erbe locali, verdure di stagione e patate novelle",
            "Tarte tatin di ananas nero di Antigua con gelato alla vaniglia",
            "Dopo cena: tè Paddling Duck Bush, caffè Jamaican Blue Mountain, cioccolatini dipinti a mano"],
    vini=[v("The Commonwealth 56 (cocktail: hibiscus gin, sciroppo di miele di Buckingham Palace, limone, English Sparkling Wine)", tipo="altro", paese="Regno Unito"),
          v("Selezione di vini di Regno Unito, Nuova Zelanda, Australia e Canada (non nominati)", tipo="altro")],
    fonti=["https://www.hellomagazine.com/royalty/932928/inside-king-charles-and-queen-camilla-five-star-caribbean-dinner/"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="[aperta] Hello! del 4/11/2026; la pagina non dà la data esatta della cena (periodo del CHOGM di novembre 2026, soggiorno reale di cinque notti). Cantine e annate non indicate. Menu in italiano da riassunto inglese.")


def main():
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(LISTA, f, ensure_ascii=False, indent=1)
    with open(OUT, encoding="utf-8") as f:
        d = json.load(f)
    print(len(d), "voci scritte in", OUT)
    from collections import Counter
    c = Counter(x["paese"] for x in d)
    for p, n in sorted(c.items()):
        piatti = sum(1 for x in d if x["paese"] == p and x["piatti"])
        vini = sum(1 for x in d if x["paese"] == p and x["vini"])
        ann = sum(1 for x in d if x["paese"] == p and any(w["annata"] for w in x["vini"]))
        print(f"{p}: {n} menu, con piatti {piatti}, con vini {vini}, con annate {ann}")


if __name__ == "__main__":
    main()
