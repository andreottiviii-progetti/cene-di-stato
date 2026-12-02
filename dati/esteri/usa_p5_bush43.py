# -*- coding: utf-8 -*-
"""Cene di Stato dell'amministrazione George W. Bush (2002-2008): menu pubblicati dall'Ufficio della First Lady
sul sito archiviato georgewbush-whitehouse.archives.gov. La regione e' dedotta dalla cantina."""
from usa_lib import D
from usa_vini import Wl

PRES = "George W. Bush"
A = "https://georgewbush-whitehouse.archives.gov/"
NOTA = "Menu ufficiale dell'Ufficio della First Lady (archivio web della Casa Bianca di Bush). Regione dedotta dalla cantina."
LIST = []


def add(data, ospite, occ, piatti, vini, url, nota="", luogo="Casa Bianca"):
    n = NOTA + (" " + nota if nota else "")
    if "Italia" in ospite:
        n = "CENA PER OSPITI ITALIANI. " + n
    LIST.append(D(data, PRES, ospite, occ, luogo, piatti, vini, [A + url], "ufficiale", "alta", n))


add("2002-07-17", "Aleksander Kwasniewski (presidente, Polonia)", "Cena di Stato",
    ["Lemon-Basil Seared Striped Bass, Artichokes and Young Squash, Roasted Golden Tomato Sauce",
     "Pepper Smoked Beef Filet, Fresh Corn Polenta, Grilled Portobella Mushroom and Summer Vegetables, BBQ Shallot Sauce",
     "Orange and Avocado Salad, Crispy Potato Tartine, Cilantro Dressing",
     "Peaches and Cherries, Ginger Almond Ice Cream, Assorted Cookies"],
    [Wl('Robert Pecota Sauvignon Blanc 2000'), Wl('Stags Leap Wine Cellars "Fay Vineyard" Cabernet 1998'),
     Wl('Bonny Doon Muscat "Vin Glaciere" 2000')],
    "statevisit/menu.html")

add("2003-10-06", "Mwai Kibaki (presidente, Kenya)", "Cena di Stato",
    ["Grilled Halibut, Bay Scallop Risotto, Lobster Sauce",
     "Roasted Rack of Lamb, Wild Mushrooms and Armagnac Sauce, Sweet Potato Flan, Autumn Vegetables",
     "Avocado and Heirloom Tomato Salad, Toasted Cumin Dressing",
     "\"Best of Kenya\": Arabica Ice Cream and Coffee Liquor Parfait, Caramelized Banana and Pineapple"],
    [Wl('Shafer Chardonnay "Red Shoulder" 2001'), Wl('Soter Pinot Noir "Beacon Hill" 1999'),
     Wl('Honig Sauvignon Blanc "Late Harvest" 2002')],
    "news/releases/2003/10/20031006-6.html")

add("2005-07-18", "Manmohan Singh (primo ministro, India)", "Visita ufficiale con cena",
    ["Chilled Asparagus Soup, Lemon Creme",
     "Pan-roasted Halibut, Ginger-Carrot Butter, Basmati Rice with Pistachios and Currants, Herbed Summer Vegetables, Trio of Celery Hearts, Leaves and Roots",
     "Salad of Bibb Lettuces, Citrus Vinaigrette",
     "Lotus Blossom: Mango, Chocolate-Cardamom and Cashew Ice Creams"],
    [Wl('Chappellet Chardonnay "Napa Valley" 2003'), Wl('Hartford Court Pinot Noir "Arrendell" 2002'),
     Wl('Mer Soleil "Late" 2001', tipo="dolce")],
    "news/releases/2005/07/text/20050718-13.html")

add("2005-11-02", "Carlo, Principe di Galles, e Camilla, Duchessa di Cornovaglia (Regno Unito)", "Cena in onore degli ospiti reali (State Dining Room)",
    ["Celery Broth with Crispy Rock Shrimp",
     "Medallions of Buffalo Tenderloin, Roasted Corn, Wild Rice Pancakes, Glazed Parsnips and Young Carrots",
     "Mint Romaine Lettuce with Blood Orange Vinaigrette",
     "Vermont Camembert Cheese and Spiced Walnuts",
     "Petits Fours Cake, Chartreuse Ice Cream, Red and Green Grape Sauce"],
    [Wl('Newton Chardonnay "Unfiltered" 2002'), Wl('Peter Michael Pinot Noir "Le Moulin Rouge" 2002'),
     Wl('Iron Horse "Wedding Cuvee" 2002')],
    "news/releases/2005/11/text/20051102-12.html")

add("2006-05-16", "John Howard (primo ministro, Australia)", "Cena ufficiale",
    ["Early Summer Squash Soup, House-cured Duck Prosciutto",
     "Pan-roasted Barramundi, Charentais Melon Relish, Lemon Carnaroli Risotto with Asparagus Tips",
     "Summer Field Greens with Mangoes and Jicamas, Toasted Coconut-Lime Vinaigrette",
     "\"The Australian Black Pearl\": Nougat Glace, Fresh Oranges"],
    [Wl('Greg Norman Chardonnay "Santa Barbara" 2004'), Wl('Argyle Pinot Noir "Reserve" 2004'),
     Wl('Beringer "Nightingale" 2002', tipo="dolce")],
    "news/releases/2006/05/text/20060516-12.html")

add("2006-06-29", "Junichiro Koizumi (primo ministro, Giappone)", "Cena ufficiale",
    ["Maryland She Crab Soup, Crackling Fishers Island Oysters",
     "Texas Kobe Beef with Cracked Black Pepper, Shitake Mushroom Jus, Silver Corn Pilaf, Sesame-coated Wild Asparagus",
     "Jicama-Cucumber Chiffonade, Lemon Vinaigrette",
     "\"Sweet Serenity\": A Bonsai Garden, Almond Parfait, Kumquat-stuffed Cherries"],
    [Wl('Clos Pegase Chardonnay "Mitsuko Vineyard" 2004'), Wl('Ridge Zinfandel "Lytton Springs" 2004'),
     Wl('Iron Horse Classic Vintage Brut 2000')],
    "news/releases/2006/06/text/20060629-10.html")

add("2007-05-07", "Elisabetta II e Principe Filippo, Duca di Edimburgo (Regno Unito)", "Cena di Stato in onore della Regina",
    ["Spring Pea Soup with Fernleaf Lavender, Chive Pizzelle with American Caviar",
     "Dover Sole Almondine, Roasted Artichokes, Pequillo Peppers and Olives",
     "Saddle of Spring Lamb, Chanterelle Sauce, Fricassee of Baby Vegetables",
     "Arugula, Savannah Mustard and Mint Romaine, Champagne Dressing and Trio of Farmhouse Cheeses",
     "\"Rose Blossoms\""],
    [Wl('Newton Chardonnay "Unfiltered" 2004'), Wl('Peter Michael "Les Pavots" 2003'),
     Wl('Schramsberg Brut Rose 2004')],
    "news/releases/2007/05/text/20070507-9.html")

add("2007-11-06", "Nicolas Sarkozy (presidente, Francia)", "Cena sociale (Social Dinner) in onore del presidente",
    ["Maine Lobster Bisque, Vermouth Cream",
     "Elysian Farm Lamb with Heirloom Tomato Fondue, Ragout of Green Beans, Chanterelles and Caramelized Shallots, Sweet Potato Casserole",
     "Salad of White and Green Asparagus, Peppercress and Mache, White Balsamic Vinaigrette",
     "\"La Fayette's Legacy\""],
    [Wl('HDV Chardonnay "Carneros" 2004'), Wl('Dominus "Napa Valley" 2004'), Wl('Chandon "Rose" n/v')],
    "news/releases/2007/11/text/20071106-12.html",
    "La Casa Bianca lo chiama 'Social Dinner'; la Wikipedia lo conta tra le cene di Stato. Annata assente per lo spumante (n/v).")

add("2008-09-15", "John Kufuor (presidente, Ghana)", "Cena di Stato",
    ["Gratin of Maine Lobster, Late Summer Corn Pudding",
     "Ginger-scented Farm Lamb, Whipped Sweet Potato, Creamed Spinach",
     "Roasted Red, Gold and White Baby Beets, Chicory and Blue-veined Cheese, Apple Cider Vinaigrette",
     "Banana Coconut Pudding, Graham Cracker Crumble and Cocoa Pod Shell"],
    [Wl('Shafer Chardonnay "Red Shoulder" 2006'), Wl('Pride Mountain Merlot "Vintner Select" 2005'),
     Wl('Schramsberg "Cremant" 2004')],
    "news/releases/2008/09/20080915-9.html")

add("2008-10-13", "Silvio Berlusconi (presidente del Consiglio, Italia)", "Cena ufficiale (Official Dinner)",
    ["Delicata Squash Soup with Citron, Maine Lobster Fondue, Artichoke and Reggiano Cheese Ravioli",
     "Rosemary-crusted Elysian Farm Lamb, Crispy Eggplant and Swiss Chard",
     "\"Santa Maria\": Chocolate Napoleon"],
    [Wl('Ponzi Chardonnay "Reserve" 2005'), Wl('Robert Mondavi Cabernet "Reserve" 2005'),
     Wl('Iron Horse "Russian River Cuvee" 2003')],
    "news/releases/2008/10/20081013-9.html",
    "Menu per la cena nella sala da pranzo di Stato. La riga '\"Santa Maria\"' e' il nome del dolce (Chocolate Napoleon) secondo l'impaginazione del comunicato.")
