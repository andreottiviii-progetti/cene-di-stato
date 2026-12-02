# -*- coding: utf-8 -*-
"""Cene di Stato Obama (2009-2016): trascrizioni dai menu ufficiali (PDF 'press preview' di
obamawhitehouse.archives.gov, cartoncini della Obama Library) e, dove i vini non erano resi noti, dalla stampa."""
from usa_lib import W, D

OB = "Barack Obama"
OBA = "https://obamawhitehouse.archives.gov/"
LIST = []

# 24/11/2009 - India
LIST.append(D(
    "2009-11-24", OB, "Manmohan Singh (primo ministro, India)", "Cena di Stato (primo State Dinner di Obama)",
    "Casa Bianca, tenda sul South Lawn",
    ["Potato and Eggplant Salad, White House Arugula, Onion Seed Vinaigrette",
     "Red Lentil Soup with Fresh Cheese",
     "Roasted Potato Dumplings with Tomato Chutney, Chick Peas and Okra, or Green Curry Prawns, Caramelized Salsify with Smoked Collard Greens and Coconut Aged Basmati",
     "Pumpkin Pie Tart, Pear Tatin, Whipped Cream and Caramel Sauce",
     "Petits Fours and Coffee: Cashew Brittle, Pecan Pralines, Passion Fruit and Vanilla Gelees, Chocolate-Dipped Fruit"],
    [W("Sauvignon Blanc", "Modus Operandi", 2008, "bianco", regione="California (Napa Valley)"),
     W("Riesling \"Ara\"", "Brooks", 2006, "bianco", regione="Oregon (Willamette Valley)"),
     W("Grenache (scritto \"Granache\")", "Beckmen Vineyards", 2007, "rosso", regione="California (Santa Ynez)"),
     W("Sparkling Chardonnay Brut", "Thibaut Janisson", None, "bollicine", regione="Virginia (Monticello)")],
    [OBA + "files/documents/2009/november/state-dinner-press-preview.pdf"],
    "ufficiale", "alta",
    "Menu dalla cartella stampa ufficiale. Il testo scrive \"Wilamette\" e \"Granache\" (trascritti con l'ortografia corretta nella regione). Il vino di Virginia non ha annata nel menu."))

# 19/5/2010 - Messico, 19/1/2011 - Cina: vedi usa_p1b (compilato dopo la lettura delle pagine)

# 13/10/2011 - Corea del Sud (cartoncino del menu, Obama Library; nome del vitigno non scritto sul cartoncino)
LIST.append(D(
    "2011-10-13", OB, "Lee Myung-bak (presidente, Corea del Sud)", "Cena di Stato",
    "Casa Bianca",
    ["Butternut Squash Bisque, Honey Poached Cranberries, Virginia Cured Ham, Pumpkin Seed Praline, Creme Fraiche",
     "Early Fall Harvest Salad on Daikon Sheets, Masago Rice Pearl Crispies, Rice Wine Vinaigrette",
     "Texas Wagyu Beef, Orange Ginger Fondue, Sauteed Kale, Roasted Kabocha Squash",
     "Chocolate Malt Devil's Food Layers, Pear Nougatine"],
    [W("Sauvignon Blanc \"Napa\"", "Illumination", 2010, "bianco", regione="California (Napa Valley)"),
     W("\"La Cote Rousse\"", "Betz Family Winery", 2006, "rosso", regione="Washington"),
     W("Muscat Blanc \"Cluster Select\"", "Navarro", 2010, "dolce", regione="California (Anderson Valley)")],
    ["https://www.obamalibrary.gov/sites/default/files/uploads/documents/t068887811-050666-71883.pdf",
     "https://www.foodista.com/blog/2011/10/14/official-white-house-state-dinner-menu"],
    "archivio", "alta",
    "Vini letti sul cartoncino del menu scansionato (Obama Library). Il cartoncino non indica vitigno/regione di Betz (La Cote Rousse e' una Syrah di Washington: regione dedotta) ne' il tipo di Navarro (vendemmia tardiva: tipo dedotto 'dolce'). Il luogo della cena non e' stato verificato."))

# 7/6/2011 - Germania (vini non resi noti)
LIST.append(D(
    "2011-06-07", OB, "Angela Merkel (cancelliera, Germania)", "Cena di Stato (la Merkel e' capo di governo)",
    "Casa Bianca, Rose Garden",
    ["White House Garden Chopped Salad, Fine Herbs, White House Honey Gastrique",
     "Tuna Tartare with Rye Crisps, Pickled Young Carrots and Mustard Oil, Spring Pea Salad, Shaved Ham and Ginger Snaps",
     "Petite Filet with Maryland Crab Ravioli, Wild Ramp Puree",
     "Apple Strudel, Golden Raisins and Topfen"],
    [],
    ["https://www.drvino.com/?p=9106",
     "https://www.decanter.com/wine-news/white-house-banquet-wines-revealed-32070/"],
    "stampa", "media",
    "Il menu ufficiale dice solo \"An American wine will be paired with each course\": i vini non furono resi noti (lo conferma Decanter: 'menu pubblicato, vini no'). Menu trascritto da Dr Vino, che riporta il testo ufficiale."))

# 14/3/2012 - Regno Unito
LIST.append(D(
    "2012-03-14", OB, "David Cameron (primo ministro, Regno Unito)", "Visita ufficiale con cena di Stato",
    "Casa Bianca, tenda sul South Lawn",
    ["Crisped Halibut with Potato Crust, Shaved Brussels Sprouts, Applewood Smoked Bacon",
     "Spring Garden Lettuces, Shallot Dressing, Shaved Breakfast Radish, Cucumbers and Avocados",
     "Bison Wellington, Red Wine Reduction, French Beans, Cipollini Onion",
     "Warm Meyer Lemon Steamed Pudding with Idaho Huckleberry Sauce and Newtown Pippin Apples"],
    [W("Brut (aperitivo)", "Thibaut-Janisson", None, "bollicine", regione="Virginia"),
     W("Chardonnay \"Ma Belle Fille\"", "Peter Michael", 2009, "bianco", regione="California (Sonoma)"),
     W("Cabernet Sauvignon", "Leonetti", 2008, "rosso", regione="Washington (Walla Walla Valley)"),
     W("Russian River Cuvee", "Iron Horse", 2007, "bollicine", regione="California (Russian River Valley)")],
    [OBA + "sites/default/files/2012ukstatedinner.pdf",
     "https://www.decanter.com/wine-news/white-house-banquet-wines-revealed-32070/"],
    "stampa", "media",
    "Il menu ufficiale riporta solo \"An American wine will be paired with each course\". I vini furono rivelati da un invitato (CellarTracker) e riportati da Decanter; la Casa Bianca aveva deciso di non pubblicarli dopo le polemiche sul Quilceda Creek della cena per Hu Jintao. La regione di Peter Michael (Sonoma) e di Iron Horse (Russian River) e' dedotta dal nome in etichetta."))

# 11/2/2014 - Francia
LIST.append(D(
    "2014-02-11", OB, "Francois Hollande (presidente, Francia)", "Visita di Stato con cena di Stato",
    "Casa Bianca, tenda sul South Lawn",
    ["American Osetra Caviar, Fingerling Potato Veloute, Quail Eggs, Crisped Chive Potatoes",
     "The Winter Garden Salad: Petite Mixed Radish, Baby Carrots, Merlot Lettuce, Red Wine Vinaigrette",
     "Dry-aged Rib Eye Beef, Jasper Hill Farm Blue Cheese, Charred Shallots, Oyster Mushrooms, Braised Chard",
     "Hawaiian Chocolate-Malted Ganache, Vanilla Ice Cream and Tangerines"],
    [W("\"La Proportion Doree\"", "Morlet", 2011, "bianco", regione="California (Napa Valley)"),
     W("Red Blend", "Chester-Kidder (scritto \"Chester - Kidder\")", 2009, "rosso", regione="Washington (Columbia Valley)"),
     W("\"Blanc de Chardonnay\"", "Thibaut-Jannison", None, "bollicine", regione="Virginia (Monticello)")],
    [OBA + "sites/default/files/image/state_dinner_2_2014.pdf"],
    "ufficiale", "alta",
    "Menu ufficiale. Il menu scrive \"Thibaut-Jannison\" (la cantina e' Thibaut-Janisson). Il tipo di 'La Proportion Doree' (bianco) e' dedotto: e' un Chardonnay-Semillon di Morlet."))

# 28/4/2015 - Giappone
LIST.append(D(
    "2015-04-28", OB, "Shinzo Abe (primo ministro, Giappone)", "Visita ufficiale con cena di Stato",
    "Casa Bianca, East Room",
    ["Toro Tartare and Caesar Sashimi Salad; Smoked Salmon, Grilled Chicken, Koji",
     "Vegetable Consomme En Croute and Shikai Maki; Bamboo Shoots, Wailea Hearts of Palm, Pineapple Tempura, Cured Ham",
     "American Wagyu Beef Tenderloin, Spring Vegetables, Maui Onion Veal Jus",
     "Silken Custard Cake, Kuromitsu Sauce, Fresh Fruit, Abekawa Mocha; A Sip of Tea; Matcha Strawberry Square, Sencha Tea Cup, Tea and Lemon Cakes, Sweet Tea Chocolates"],
    [W("Dassai 23 (brindisi di sake)", "Asahi Shuzo", None, "non_noto", paese="Giappone", regione="Yamaguchi"),
     W("Chardonnay \"Ryo-fu\"", "Freeman", 2013, "bianco", regione="California (Sonoma)"),
     W("Pinot Noir \"Joli Coeur\"", "Morlet", 2010, "rosso", regione="California (Napa Valley)"),
     W("\"Russian River Cuvee\"", "Iron Horse", 2007, "bollicine", regione="California (Russian River Valley)")],
    [OBA + "sites/default/files/image/files/state_dinner_japan_2015.pdf"],
    "ufficiale", "alta",
    "Menu ufficiale. Il brindisi iniziale e' con sake giapponese (unico vino non americano). Regioni di Freeman, Morlet e Iron Horse dedotte dai nomi in etichetta."))

# 25/9/2015 - Cina
LIST.append(D(
    "2015-09-25", OB, "Xi Jinping (presidente, Cina)", "Visita di Stato con cena di Stato",
    "Casa Bianca, East Room",
    ["Wild Mushroom Soup with Black Truffle and Shaoxing Wine",
     "Butter Poached Maine Lobster with Spinach, Shiitake and Leek Rice Noodle Rolls",
     "Grilled Cannon of Colorado Lamb with Garlic Fried Milk and Baby Broccoli",
     "Poppyseed Bread and Butter Pudding with Meyer Lemon Curd and Lychee Sorbet; A Stroll Through the Garden (mignardises)"],
    [W("Viognier \"Oregon\"", "Penner-Ash", 2014, "bianco", regione="Oregon"),
     W("Merlot \"Vintner Select\"", "Pride Mountain", 2012, "rosso", regione="California (Napa Valley / Sonoma)"),
     W("Cremant Demi-Sec", "Schramsberg", 2011, "bollicine", regione="California (Napa Valley)")],
    [OBA + "sites/default/files/image/wh_state_dinner_china_2015.pdf",
     "https://www.thedrinksbusiness.com/2015/09/obama-serves-30-screwcap-wine-at-state-dinner/"],
    "ufficiale", "alta",
    "Menu ufficiale. Lo Shaoxing (vino di riso cinese) compare solo come ingrediente della zuppa, non come vino servito: non e' elencato tra i vini. Regione di Pride Mountain e Schramsberg dedotta dal nome."))

# 13/5/2016 - cena Nordica (cinque capi di Stato e di governo)
LIST.append(D(
    "2016-05-13", OB,
    "Sauli Niinisto (Finlandia), Erna Solberg (Norvegia), Stefan Lofven (Svezia), Lars Lokke Rasmussen (Danimarca), Sigurdur Ingi Johannsson (Islanda)",
    "Cena di Stato per il vertice USA-Paesi nordici",
    "Casa Bianca, tenda sul South Lawn",
    ["Canapes: Chicken and Waffles; Duroc Pork Belly with Granny Smith Apple Salad; Venison Tartare with Truffle Vinaigrette; Deviled Eggs with Ossetra Caviar; Langoustine Roll with Spiced Beets; Aquavit Seafood Cocktail; Baby Radish with Vermont Butter and Maldon Salt",
     "Salt Cured Ahi Tuna, Pickled Young Radish, Watermelon-Juniper Granita",
     "Tomato Tartare, Cardamom Yogurt, Micro Lettuces, Citrus Vinaigrette",
     "Red Wine Braised Beef Short Ribs, Hot Kale Salad, Thyme Dumplings",
     "Caramel Almond Mille Feuille, Vanilla Bean Chantilly and Lingonberry Cream"],
    [W("Dry Riesling \"Estates\"", "Trisaetum", 2014, "bianco", regione="Oregon (Willamette Valley)"),
     W("Fume Blanc \"Estate\"", "Grgich Hills", 2013, "bianco", regione="California (Napa Valley)"),
     W("\"Rendezvous\"", "RdV", 2010, "rosso", regione="Virginia")],
    [OBA + "sites/default/files/image/nordic_state_dinner_051216.pdf"],
    "ufficiale", "alta",
    "Menu ufficiale. Regioni dedotte dai nomi delle cantine (Trisaetum: Willamette Valley; Grgich Hills: Napa; RdV: Virginia). La Wikipedia elenca questa cena come 'cena di Stato' multipla."))

# 2/8/2016 - Singapore
LIST.append(D(
    "2016-08-02", OB, "Lee Hsien Loong (primo ministro, Singapore)", "Visita ufficiale con cena di Stato",
    "Casa Bianca, East Room",
    ["Maryland Blue Crabs, Calamansi Curd, Crisped Root Vegetables, Spiced Crab Tuile",
     "Local Tomato Salad, Cucumber, Pickled Green Mangoes and Papaya, Soursop Sorbet, Lime Basil",
     "American Wagyu Beef with Marrow Crust, Roasted Yam, Wilted Kale and Heirloom Carrots",
     "Peach Sangria, White House Honey Brittle, Chamomile Anglaise"],
    [W("Sauvignon Blanc \"Sybarite\"", "Margerum", 2014, "bianco", regione="California (Santa Barbara)"),
     W("Chardonnay \"Sebastiano\"", "Pence", 2013, "bianco", regione="California (Santa Barbara)"),
     W("Pinot Noir \"Deer Meadows\"", "Waits-Mast", 2012, "rosso", regione="California (Mendocino)"),
     W("\"Noblesse Oblige\" Sparkling Rose", "Wolffer Estate", 2012, "bollicine", regione="New York (Long Island)")],
    [OBA + "sites/default/files/image/files/singaporestatedinner.pdf"],
    "ufficiale", "alta",
    "Menu ufficiale. Regioni dedotte dal nome della cantina (Margerum e Pence: Santa Barbara; Waits-Mast: Mendocino; Wolffer: Long Island) e non scritte nel menu; da controllare prima di usarle."))

# 18/10/2016 - ITALIA (Renzi)
LIST.append(D(
    "2016-10-18", OB, "Matteo Renzi (presidente del Consiglio, Italia)", "Visita ufficiale con cena di Stato (ultima di Obama)",
    "Casa Bianca, tenda sul South Lawn",
    ["Sweet Potato Agnolotti with Butter and Sage",
     "Warm Butternut Squash Salad with Frisee and Pecorino di New York",
     "Beef Braciole Pinwheel with Horseradish Gremolata and Broccoli Rabe (versione vegetariana disponibile)",
     "Green Apple Crostata with Thyme Caramel and Buttermilk Gelato; Petits Fours: Sweet Corn Crema and Blackberry Cup, Concord Grape Bittersweet Chocolate Leaf, Orange Fig Slice, Pumpkin Cranberry Tart, Tiramisu"],
    [W("Vermentino \"Santa Ynez\"", "Palmina", 2015, "bianco", regione="California (Santa Barbara County)"),
     W("Sangiovese \"Napa\"", "Villa Ragazzi", 2012, "rosso", regione="California (Napa Valley)"),
     W("Zinfandel \"East Bench\"", "Ridge Vineyards", 2014, "rosso", regione="California (Dry Creek Valley)")],
    [OBA + "sites/default/files/image/italystatedinner_101716.pdf",
     "https://www.winespectator.com/webfeature/show/id/Mario-Batali-White-House-Dinner-Unfiltered",
     "https://www.ridgewine.com/about/news/a-toast-to-history-ridge-vineyards-legacy-at-the-white-house"],
    "ufficiale", "alta",
    "CENA PER OSPITI ITALIANI. Menu ufficiale con tre vini tutti californiani, due da vitigni italiani (Vermentino, Sangiovese); chef ospite Mario Batali. Regioni dedotte dal nome (Palmina e Santa Ynez; Ridge: la Ridge scrive 'East Bench', Dry Creek Valley)."))
