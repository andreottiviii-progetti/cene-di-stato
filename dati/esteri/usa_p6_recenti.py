# -*- coding: utf-8 -*-
"""Cene di Stato Obama (2010-2011, 2016), Trump 1, Biden e Trump 2 non ancora coperte da usa_p1_obama.py.
Fonti: PDF/cartelle stampa ufficiali (Obama), comunicati della First Lady (Trump), 'pool report' del
Ufficio della First Lady pubblicati dall'American Presidency Project (Biden), comunicati whitehouse.gov (2026)."""
from usa_lib import W, D
from usa_vini import Wl

OBA = "https://obamawhitehouse.archives.gov/"
TWH = "https://trumpwhitehouse.archives.gov/briefings-statements/"
UCSB = "https://www.presidency.ucsb.edu/documents/"
LIST = []

# ---------------- Obama ----------------
LIST.append(D(
    "2010-05-19", "Barack Obama", "Felipe Calderon (presidente, Messico)", "Visita di Stato con cena di Stato",
    "Casa Bianca",
    ["Jicama with Oranges, Grapefruit, and Pineapple, Citrus Vinaigrette",
     "Herb Green Ceviche of Hawaiian Opah, Sesame-Cilantro Cracker",
     "Oregon Wagyu Beef in Oaxacan Black Mole, Black Bean Tamalon and Grilled Green Beans",
     "Chocolate-Cajeta Tart, Toasted Homemade Marshmallows, Graham Cracker Crumble and Goat Cheese Ice Cream"],
    [W("Chardonnay \"Russian River\"", "Ulises Valdez", 2007, "bianco", regione="California (Russian River Valley)"),
     W("Cabernet Sauvignon \"Seleccion Rebecca\"", "Herrera", 2006, "rosso", regione="California (Napa Valley) (dedotta)"),
     W("\"Carlos Santana Brut\"", "Mumm Napa", None, "bollicine", regione="California (Napa Valley)")],
    ["https://www.cbsnews.com/news/food-fit-for-a-president", "https://www.huffpost.com/entry/details-emerge-on-rick-ba_n_580694",
     "https://www.drvino.com/?p=6833"],
    "stampa", "media",
    "Menu pubblicato dalla Casa Bianca e riprodotto da CBS News e HuffPost; il sito ufficiale 2010 non e' stato trovato. "
    "Discordanza: un blog di vino (Schiller Wine) indica l'annata 2008 per lo Chardonnay, il menu ufficiale riprodotto da CBS dice 2007. "
    "Regione di Herrera dedotta."))

LIST.append(D(
    "2011-01-19", "Barack Obama", "Hu Jintao (presidente, Cina)", "Visita di Stato con cena di Stato",
    "Casa Bianca",
    ["D'Anjou Pear Salad with Farmstead Goat Cheese, Fennel, Black Walnuts, and White Balsamic",
     "Poached Maine Lobster, Orange Glazed Carrots and Black Trumpet Mushrooms",
     "Lemon Sorbet",
     "Dry Aged Rib Eye with Buttermilk Crisp Onions, Double Stuffed Potatoes and Creamed Spinach",
     "Old Fashioned Apple Pie with Vanilla Ice Cream"],
    [W("Chardonnay \"Russian River\"", "Dumol", 2008, "bianco", regione="California (Russian River Valley)"),
     W("Cabernet \"Columbia Valley\"", "Quilceda Creek", 2005, "rosso", regione="Washington (Columbia Valley)"),
     W("Riesling \"Botrytis\"", "Poet's Leap (Long Shadows)", 2008, "dolce", regione="Washington")],
    [OBA + "sites/default/files/China_State_Visit.pdf", "https://www.northwestwinereport.com/2011/01/washington-wines-in-spotlight-at-white.html",
     "https://www.decanter.com/wine-news/white-house-banquet-wines-revealed-32070/"],
    "ufficiale", "alta",
    "Menu ufficiale. Il Quilceda Creek 2005 fece scandalo per il prezzo (circa 115 dollari all'uscita, oltre 300 sul mercato): dopo questa cena la Casa Bianca smise di pubblicare i vini. "
    "La stampa del Nord-Ovest attribuisce il Riesling Botrytis a Long Shadows (Poet's Leap)."))

LIST.append(D(
    "2016-03-10", "Barack Obama", "Justin Trudeau (primo ministro, Canada)", "Visita ufficiale con cena di Stato",
    "Casa Bianca, East Room",
    ["Alaskan Halibut \"Casseroles\" with Cepes, Asparagus, Chanterelles, Baby Onions, Lardon and Herbed Butter",
     "Roasted Apricot Galette with Appalachian Cheese, Heirloom Lettuces, Pine Nut Crisps",
     "Baby Lamb Chops with Yukon Potato Dauphinoise and Fricassee of Spring Vegetables",
     "Maple Pecan Cake with Cocoa Nib Wafer, Butterscotch Swirl Ice Cream"],
    [W("Chardonnay \"Sebastiano\"", "Pence", 2013, "bianco", regione="California (Santa Barbara) (dedotta)"),
     W("\"High Fidelity\"", "Cliff Lede", 2012, "rosso", regione="California (Napa Valley) (dedotta)"),
     W("Ice Wine", "Chateau Chantal", 2013, "dolce", regione="Michigan (dedotta)")],
    [OBA + "sites/default/files/docs/canada_state_dinner_2016.pdf"], "ufficiale", "alta",
    "Menu ufficiale. Regioni dedotte dalle cantine; l'Ice Wine e' di Chateau Chantal (Michigan, Old Mission Peninsula)."))

# ---------------- Trump 1 ----------------
LIST.append(D(
    "2018-04-24", "Donald Trump", "Emmanuel Macron (presidente, Francia)", "Visita di Stato con cena di Stato (la prima di Trump)",
    "Casa Bianca, State Dining Room",
    ["Goat Cheese Gateau, Tomato Jam, Buttermilk Biscuit Crumbles, Young Variegated Lettuces",
     "Rack of Spring Lamb, Burnt Cipollini Soubise, Carolina Gold Rice Jambalaya",
     "Nectarine Tart, Creme Fraiche Ice Cream"],
    [W("Chardonnay \"Evenstad Reserve\"", "Domaine Serene", 2015, "bianco", regione="Oregon (Willamette Valley)"),
     W("Pinot Noir \"Laurene\"", "Domaine Drouhin", 2014, "rosso", regione="Oregon (Willamette Valley)"),
     W("Demi-Sec \"Cremant\"", "Schramsberg", 2014, "bollicine", regione="California (Napa Valley)")],
    [TWH + "first-lady-melania-trump-releases-details-trump-administrations-first-state-visit/",
     "https://www.drvino.com/?p=14940"],
    "ufficiale", "alta",
    "Comunicato ufficiale dell'Ufficio della First Lady; i due vini dell'Oregon hanno un legame francese (piante di Digione per Domaine Serene; Domaine Drouhin e' della casa borgognona Drouhin). Luogo: il comunicato descrive l'allestimento della State Dining Room."))

LIST.append(D(
    "2019-09-20", "Donald Trump", "Scott Morrison (primo ministro, Australia)", "Visita ufficiale con cena di Stato",
    "Casa Bianca, Rose Garden",
    ["Sunchoke Ravioli, Reggiano Cream, Shaved Summer Vegetables",
     "Dover Sole with Parsley Crisps, Zucchini Squash Blossoms, Fennel Mousseline, Baby Garlic Rouille",
     "Lady Apple Tart, Calvados Ice Cream"],
    [W("Sauvignon Blanc", "Spring Mountain Vineyard", 2017, "bianco", regione="California (Napa Valley)"),
     W("Pinot Noir \"Reserve\"", "Argyle", 2016, "rosso", regione="Oregon (Willamette Valley) (dedotta)"),
     W("Demi-Sec", "J Vineyards", None, "bollicine", regione="California (Sonoma) (dedotta)")],
    [TWH + "first-lady-melania-trump-releases-details-trump-administrations-official-visit-state-dinner-australia/"],
    "ufficiale", "alta",
    "Comunicato ufficiale. Il comunicato sottolinea che Argyle nasce dall'innovazione australiana (fondatore australiano) e che il J Demi-Sec e' senza annata (NV)."))

# ---------------- Biden ----------------
LIST.append(D(
    "2022-12-01", "Joe Biden", "Emmanuel Macron (presidente, Francia)", "Visita di Stato con cena di Stato (la prima di Biden)",
    "Casa Bianca, padiglione sul South Lawn",
    ["Butter Poached Maine Lobster, American Osetra Caviar, Delicata Squash Raviolo, Tarragon Sauce",
     "Calotte of Beef, Shallot Marmalade, Triple Cooked Butter Potatoes, Sunchoke and Creamed Watercress, Red Wine Reduction",
     "American Artisanal Cheeses: Rogue River Blue, Cypress Grove Humboldt Fog, Deer Creek Cheddar",
     "Orange Chiffon Cake, Roasted Pears with Citrus Sauce, Creme Fraiche Ice Cream"],
    [W("Chardonnay \"Unfiltered\" \"Napa Valley\"", "Newton", 2018, "bianco", regione="California (Napa Valley)"),
     W("Cabernet Sauvignon \"Knights Valley\"", "Anakota", 2019, "rosso", regione="California (Knights Valley, Sonoma)"),
     W("Brut Rose", "Roederer Estate", None, "bollicine", regione="California (Anderson Valley)")],
    [UCSB + "first-lady-pool-reports-november-30-2022",
     "https://www.thedrinksbusiness.com/2022/12/all-the-wines-served-at-president-bidens-state-dinner-with-emmanuel-macron/",
     "https://www.decanter.com/wine-news/biden-and-macron-state-dinner-menu-lists-california-wines-493367"],
    "ufficiale", "alta",
    "Menu dalla nota dell'Ufficio della First Lady (pool report). Tre vini californiani con legami francesi (Roederer, LVMH/Newton, Pierre Seillan/Anakota)."))

LIST.append(D(
    "2023-04-26", "Joe Biden", "Yoon Suk Yeol (presidente, Corea del Sud)", "Visita di Stato con cena di Stato",
    "Casa Bianca, East Room",
    ["Maryland Crab Cake, Cabbage, Kohlrabi, Fennel and Cucumber Slaw, Gochujang Vinaigrette; Yellow Squash Soup, Cured Strawberries, Perilla Leaf Oil",
     "Braised Beef Short Ribs, Butter Bean Grits, Sorghum-Glazed Carrots, Pine Nuts",
     "Banana Split: Lemon Bar Ice Cream, Fresh Berries, Mint, Ginger Snap Cookie Crumble, Doenjang Caramel"],
    [W("Albarino \"Vista Luna Vineyard\"", "Ferdinand", 2020, "bianco", regione="California (Lodi)"),
     W("Merlot \"Red Mountain\"", "Januik", 2020, "rosso", regione="Washington (Red Mountain)"),
     W("Blanc de Blancs", "Schramsberg", 2019, "bollicine", regione="California (North Coast)")],
    [UCSB + "first-lady-pool-reports-april-24-2023", "https://triciawinewanderings.substack.com/p/wine-and-the-presidents-history-and"],
    "ufficiale", "alta",
    "Menu dalla nota dell'Ufficio della First Lady. Chef ospite Edward Lee. Regioni dalla stampa (Substack 'Wine Wanderings') e dedotte."))

LIST.append(D(
    "2023-06-22", "Joe Biden", "Narendra Modi (primo ministro, India)", "Visita di Stato con cena di Stato",
    "Casa Bianca, padiglione sul South Lawn",
    ["Marinated Millet and Grilled Corn Kernel Salad, Compressed Watermelon, Tangy Avocado Sauce",
     "Stuffed Portobello Mushrooms, Creamy Saffron-infused Risotto (su richiesta: Sumac-roasted Sea Bass, Lemon-dill Yogurt Sauce, Crisped Millet Cakes, Summer Squashes)",
     "Rose and Cardamom-infused Strawberry Shortcake"],
    [W("Chardonnay \"Kristi\"", "Stone Tower", 2021, "bianco", regione="Virginia (dedotta)"),
     W("Red Blend", "Patel", 2019, "rosso", regione="California (Napa Valley)"),
     W("Brut Rose", "Domaine Carneros", None, "bollicine", regione="California (Carneros) (dedotta)")],
    ["https://www.cbsnews.com/news/biden-modi-state-dinner-white-house-menu-india",
     "https://www.businesstoday.in/latest/in-focus/story/pm-modi-in-us-know-more-about-patel-red-wine-that-will-be-served-at-white-house-state-dinner-386664-2023-06-22"],
    "stampa", "alta",
    "Menu pubblicato dalla Casa Bianca il 21/6/2023 e riportato da CBS News; cena quasi tutta vegetariana (anno internazionale del miglio). Il vino rosso e' di Raj Patel, nato in Gujarat, produttore a Napa."))

LIST.append(D(
    "2023-10-25", "Joe Biden", "Anthony Albanese (primo ministro, Australia)", "Visita ufficiale con cena di Stato",
    "Casa Bianca, padiglione sul South Lawn",
    ["Farro and Roasted Beet Salad, Popped Sorghum, Herb Vinaigrette; Butternut Squash Soup, Smoked Paprika, Candied Pumpkin Seeds",
     "Sarsaparilla-braised Short Ribs, Sorghum-glazed Young Carrots, Brussels Sprouts, Celery Root Puree, Carrot Jus",
     "Hazelnut and Chocolate Mousse Cake, Creme Fraiche Ice Cream"],
    [W("Chardonnay \"Alexander Mountain\"", "Windracer", 2019, "bianco", regione="California (Alexander Valley)"),
     W("Syrah \"Columbia Valley\"", "Sequel", 2019, "rosso", regione="Washington (Columbia Valley)"),
     W("Extended Tirage Brut", "Argyle", 2012, "bollicine", regione="Oregon (Willamette Valley) (dedotta)")],
    [UCSB + "first-lady-pool-reports-october-24-2023"], "ufficiale", "alta",
    "Menu dalla nota dell'Ufficio della First Lady. Chef ospite Katie Button. Nessun vino australiano."))

LIST.append(D(
    "2024-04-10", "Joe Biden", "Fumio Kishida (primo ministro, Giappone)", "Visita ufficiale con cena di Stato",
    "Casa Bianca",
    ["House-cured Salmon, Avocados, Red Grapefruit, Watermelon Radish, Cucumber, Shiso Leaf Fritters",
     "Dry-aged Rib Eye Steak, Blistered Shishito Pepper Butter, Fricassee of Fava Beans, Morels and Cipollini, Sesame Oil Sabayon",
     "Salted Caramel Pistachio Cake, Matcha Ganache, Cherry Ice Cream, Raspberry Drizzle"],
    [W("Chardonnay \"Bunker Hill\"", "Lingua Franca", 2021, "bianco", regione="Oregon (Willamette Valley)"),
     W("\"Pirouette\"", "Long Shadows", 2019, "rosso", regione="Washington (Columbia Valley)"),
     W("Vintage Brut Rose", "Argyle", 2020, "bollicine", regione="Oregon (Willamette Valley)")],
    [UCSB + "pool-reports-april-10-2024"], "ufficiale", "alta",
    "Menu dalla nota dell'Ufficio della First Lady; regioni scritte nella nota."))

LIST.append(D(
    "2024-05-23", "Joe Biden", "William Ruto (presidente, Kenya)", "Visita di Stato con cena di Stato (prima per un paese africano dal 2008)",
    "Casa Bianca, padiglione sul South Lawn",
    ["Chilled Heirloom Tomato Soup, Sourdough Crisps, Arbequina Olive Oil",
     "Fruitwood-smoked Beef Short Ribs, Butter-poached Lobster, Citrus Butter, Baby Kale, Sweet Corn Puree",
     "White Chocolate Basket, Banana Ganache, Raspberries, Peaches, Candied Lime Zest"],
    [W("Chardonnay \"Four Hearts Vineyard\"", "Hartford Court", 2021, "bianco", regione="California (Russian River Valley) (dedotta)"),
     W("Pinot Noir \"Shea Vineyard\"", "St. Innocent", 2019, "rosso", regione="Oregon (Willamette Valley) (dedotta)"),
     W("Classic Vintage Brut", "Iron Horse", 2020, "bollicine", regione="California (Sonoma) (dedotta)")],
    [UCSB + "pool-reports-may-23-2024", "https://nation.africa/kenya/news/presidential-menu-what-ruto-and-rachel-will-be-served-by-the-bidens-at-white-house-dinner-4632908"],
    "ufficiale", "alta",
    "Menu dalla nota dell'Ufficio della First Lady. Le annate vengono dal pool report; i giornali (Nation, Fox) riportano gli stessi tre vini senza annata."))

# ---------------- Trump 2 ----------------
LIST.append(D(
    "2026-04-28", "Donald Trump", "Carlo III e Regina Camilla (Regno Unito)", "Visita di Stato con cena di Stato (250 anni dell'indipendenza)",
    "Casa Bianca",
    ["Garden Vegetable Veloute, Hearts of Palm, Toasted Shallots, Micro Mint",
     "Spring Herbed Ravioli, Ricotta Cheese, Morels, Parmesan Emulsion",
     "Dover Sole Meuniere, Potato Pave, Spring Ramps, Snow Peas, Parsley Oil",
     "White House Honey and Vanilla Bean Cremeux, Flourless Chocolate Gateau, Almond Joconde, Creme Fraiche Ice Cream"],
    [W("Riesling \"Heritage\"", "Hopkins Vineyards", 2024, "bianco", regione="Connecticut"),
     W("Pinot Noir \"Willamette Valley\"", "Penner-Ash Wine Cellars", 2022, "rosso", regione="Oregon (Willamette Valley)"),
     W("Chardonnay \"Unfiltered\"", "Newton Vineyard", 2022, "bianco", regione="California (Napa Valley) (dedotta)")],
    ["https://www.whitehouse.gov/briefings-statements/2026/04/first-lady-melania-trump-releases-details-on-the-state-dinner-with-his-majesty-king-charles-the-iii-of-the-united-kingdom-of-great-britain-and-northern-ireland-and-her-majesty-queen-camilla/",
     "https://www.wfsb.com/2026/04/30/connecticut-winerys-wine-served-king-charles-white-house-state-dinner/?outputType=amp"],
    "ufficiale", "alta",
    "Comunicato ufficiale whitehouse.gov. Per la prima volta nel campione un vino del Connecticut."))

LIST.append(D(
    "2026-09-24", "Donald Trump", "Xi Jinping (presidente, Cina)", "Visita di Stato con cena di Stato",
    "Casa Bianca, East Room",
    ["Yellow Squash Veloute, Wild Mushroom Fricassee, Crispy Pancetta, Scallion Oil",
     "Sesame Crusted Sea Bass, Braised Baby Bok Choy, Roasted Garden Eggplant, Sauce Verte",
     "Vanilla Cremeux and White House Honey Ice Cream, Walnut Frangipane, Sour Cherry Confit"],
    [W("\"Blanc De Noir\" (brindisi)", "Schramsberg", None, "bollicine", regione="California (Napa Valley)")],
    ["https://www.whitehouse.gov/briefings-statements/2026/09/first-lady-melania-trump-releases-details-on-the-state-dinner-with-his-excellency-xi-jinping-president-of-the-peoples-republic-of-china-and-madame-peng-liyuan/",
     "https://scmp.com/news/china/diplomacy/article/3368762/wine-ping-pong-trump-and-xis-state-dinner-heavy-historic-symbolism"],
    "ufficiale", "media",
    "Il comunicato nomina solo lo spumante del brindisi (Schramsberg Blanc de Noir, senza annata), un omaggio al 'Toast to Peace' di Nixon-Zhou del 1972. Gli altri vini non sono stati resi noti."))
