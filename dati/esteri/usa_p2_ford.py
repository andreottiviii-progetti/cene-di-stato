# -*- coding: utf-8 -*-
"""Cene di Stato dell'amministrazione Ford (1974-1976): cartoncini dei menu digitalizzati dalla
Gerald R. Ford Library (Russell H. Armentrout Files), letti a mano sulle immagini. Le etichette sono
trascritte come scritte sul cartoncino (con annata). La regione e' dedotta dalla cantina."""
from usa_lib import D, W
from usa_vini import Wl

PRES = "Gerald Ford"
B = "https://www.fordlibrarymuseum.gov/sites/default/files/pdf_documents/library/exhibits/dinners/%sme.pdf"
PAG = ["https://www.fordlibrarymuseum.gov/visit/library/white-house-state-dinners-1974-76/%s-state-dinners"]
LIST = []

FR = "Francia"
DE = "Germania"


def eu(label, cantina, annata, tipo, paese, regione):
    return W(label, cantina, annata, tipo, paese, regione)


def add(data, ospite, piatti, vini, note=""):
    anno = data[:4]
    fonti = [B % data.replace("-", ""), PAG[0] % anno]
    n = "Cartoncino del menu (Ford Library), letto a mano sull'immagine. Regione dedotta dalla cantina." + (" " + note if note else "")
    if "Italia" in ospite:
        n = "CENA PER OSPITI ITALIANI. " + n
    LIST.append(D(data, PRES, ospite, "Cena di Stato", "Casa Bianca", piatti, vini, fonti, "archivio", "alta", n))


add("1974-08-16", "Re Hussein (Giordania)",
    ["Cold Columbia River Salmon en Bellevue, Sauce Verte, Paillettes Dorees",
     "Roast Sirloin of Beef Bordelaise, Mushrooms Provencale, Artichokes St. Germain",
     "Bibb Lettuce Salad", "Brie Cheese", "Mousse au Chocolat"],
    [eu("Schloss Johannisberg", "Schloss Johannisberg", 1969, "bianco", DE, "Rheingau (dedotta)"),
     Wl("Louis Martini Cabernet Sauvignon 1968"),
     eu("Cristal", "Louis Roederer", 1967, "bollicine", FR, "Champagne (dedotta)")],
    "Vini europei: il cartoncino li riporta come 'Schloss Johannisberg 1969' e 'Louis Roederer Cristal 1967'.")

add("1974-09-12", "Yitzhak Rabin (primo ministro, Israele)",
    ["Supreme of Halibut Duglere, Fleurons Dorees",
     "Roast Duckling Bigarade, Wild Rice Amandine, Broccoli au Beurre",
     "Tossed Green Salad", "Bel Paese Cheese", "Peaches Melba", "Macaroons"],
    [eu("Berncasteler Doctor", None, 1971, "bianco", DE, "Mosel (dedotta)"),
     Wl("Louis Martini Cabernet Sauvignon 1968"),
     eu("Dom Perignon", "Moet & Chandon", 1964, "bollicine", FR, "Champagne (dedotta)")])

add("1974-09-25", "Giovanni Leone (presidente della Repubblica, Italia)",
    ["Supreme of Shrimp Nicoise, Paillettes Dorees",
     "Chateaubriand Bearnaise, Pommes Mascotte, Zucchini Saute Fermiere",
     "Mixed Garden Salad", "Brie Cheese", "Souffle au Grand Marnier, Sauce Sabayon"],
    [Wl("Inglenook Pinot Chardonnay 1972"), Wl("Louis Martini Cabernet Sauvignon 1962"),
     Wl("Almaden Blanc de Blancs 1971")])

add("1974-10-08", "Edward Gierek (primo segretario, Polonia)",
    ["Coquilles Saint Jacques", "Supreme of Pheasant Smitane, Wild Rice, Broccoli au Beurre",
     "Garden Salad", "Muenster Cheese", "Glace Pralinee, Petits Fours"],
    [Wl("Louis Martini Johannisberger Riesling"), Wl("Charles Krug Cabernet Sauvignon"), Wl("Korbel Natural")])

add("1974-11-12", "Bruno Kreisky (cancelliere, Austria)",
    ["Turtle Soup", "Cold Smoked Rainbow Trout", "Breast of Pheasant, Wild Rice, Chestnut Puree",
     "Bibb Lettuce Salad", "Brie Cheese", "Chocolate Delight"],
    [Wl("Tabor Hill Trebbiano 1971"), Wl("Freemark Abbey Cabernet Sauvignon 1969"),
     Wl("Schramsberg Blanc de Blancs Reserve 1970")])

add("1974-12-04", "Pierre Trudeau (primo ministro, Canada)",
    ["Romaine Soup, Cheese Straws", "Roast Prime Ribs of Beef, Onion and Celery Amandine, Broccoli Timbale",
     "Endive and Watercress Salad", "Brie Cheese", "Hazelnut Mousse"],
    [Wl("Robert Mondavi Pinot Noir 1971"), Wl("Mirassou au Naturel 1970")])

add("1974-12-05", "Helmut Schmidt (cancelliere, Germania Ovest)",
    ["Cold Smoked Salmon", "Supreme of Duckling with Glazed Apples, Wild Rice, Broccoli Timbale",
     "Watercress and Endive Salad", "Bel Paese Cheese", "Vanilla Ice Cream with Strawberries Flambe"],
    [Wl("Robert Mondavi Fume Blanc 1972"), Wl("Robert Mondavi Pinot Noir 1970"), Wl("Mirassou au Naturel 1970")])

add("1975-01-30", "Harold Wilson (primo ministro, Regno Unito)",
    ["Turtle Soup with Sherry", "Supreme of Royal Squab, Wild Rice, Sauteed Zucchini",
     "Hearts of Palm Salad", "Brie Cheese", "Praline Mousse"],
    [Wl("Robert Mondavi Pinot Noir 1970"), Wl("Schramsberg Blanc de Blancs 1972")])

add("1975-02-05", "Zulfikar Ali Bhutto (primo ministro, Pakistan)",
    ["Consomme with Brandy", "Supreme of Pheasant Veronique, Wild Rice, Brussels Sprouts Amandine",
     "Endive and Watercress Salad", "Port-Salut Cheese", "Grand Marnier Souffle"],
    [Wl("Freemark Abbey Cabernet Sauvignon 1969"), Wl("Schramsberg Blanc de Blancs 1972")])

add("1975-04-19", "Kenneth Kaunda (presidente, Zambia)",
    ["Filet of Sole Veronique", "Supreme of Capon, Rice Pilaff, Asparagus Polonaise",
     "Bibb Lettuce Salad", "Brie Cheese", "Raspberry Sherbet Ring with Strawberries, Petits Fours"],
    [Wl("Freemark Abbey Johannisberg Riesling 1970"), Wl("Freemark Abbey Pinot Chardonnay 1972"),
     Wl("Schramsberg Blanc de Blancs 1972")])

add("1975-04-29", "Re Hussein (Giordania)",
    ["Gazpacho", "Tenderloin of Beef, Bouquet of Spring Vegetables", "Endive and Watercress Salad",
     "Brie Cheese", "Macadamia Nut Souffle"],
    [Wl("Sterling Cabernet Sauvignon 1969"), Wl("Schramsberg Blanc de Blancs 1972")])

add("1975-05-01", "Hedi Nouira (primo ministro, Tunisia)",
    ["Jellied Madrilene", "Saddle of Veal, Asparagus Polonaise, Glazed Carrots",
     "Endive and Watercress Salad", "Brie Cheese", "Chocolate Profiteroles"],
    [Wl("Sterling Merlot 1969"), Wl("Schramsberg Blanc de Blancs 1972")])

add("1975-05-08", "Lee Kuan Yew (primo ministro, Singapore)",
    ["Gazpacho", "Filet of Beef, Bouquet of Vegetables", "Bibb Lettuce Salad with Watercress",
     "Bel Paese Cheese", "Vanilla Ice Cream with Strawberries Flambe"],
    [Wl("Robert Mondavi Cabernet Sauvignon 1971"), Wl("Mirassou Brut 1970")])

add("1975-05-14", "Johannes den Uyl (primo ministro, Paesi Bassi)",
    ["Cold Cucumber Soup", "Tenderloin of Beef, Bouquet of Vegetables", "Hearts of Lettuce Salad",
     "Brie Cheese", "Hazelnut Ice Cream Ring with Chocolate Sauce, Petits Fours"],
    [Wl("Freemark Abbey Cabernet Sauvignon 1969"), Wl("Schramsberg Blanc de Blancs 1972")])

add("1975-05-15", "Mohammad Reza Pahlavi, Shah (Iran)",
    ["Salmon en Gelee, Sauce Verte", "Saddle of Veal, Tomatoes Saint Germain, Spinach en Branche",
     "Hearts of Lettuce Salad", "Bel Paese Cheese", "Praline Mousse"],
    [Wl("Freemark Abbey Johannisberg Riesling 1970"), Wl("Robert Mondavi Cabernet Sauvignon 1971"),
     Wl("Schramsberg Blanc de Blancs 1972")])

add("1975-06-11", "Yitzhak Rabin (primo ministro, Israele)",
    ["Salmon en Gelee, Sauce Verte", "Filet of Beef, Timbale of Spinach, Buttered Carrots",
     "Romaine Lettuce Salad", "Brie Cheese", "Lemon Ice Ring with Blueberries, Melba Sauce, Petits Fours"],
    [Wl("Robert Mondavi Fume Blanc 1973"), Wl("Charles Krug Cabernet Sauvignon Vintage Selection 1969"),
     Wl("Schramsberg Blanc de Noir 1970")])

add("1975-09-25", "Alfonso Lopez Michelsen (presidente, Colombia)",
    ["Melon and Prosciutto", "Filet Mignon Bordelaise, Mushrooms Provencale, Artichokes Saint Germain",
     "Hearts of Lettuce Salad", "Bel Paese Cheese", "Bombe Nougatine, Petits Fours"],
    [Wl("Dry Creek Chenin Blanc 1973"), Wl("Louis Martini Cabernet Sauvignon 1970"),
     Wl("Schramsberg Blanc de Blancs 1973")])

add("1975-10-27", "Anwar al-Sadat (presidente, Egitto)",
    ["Filet of Sole Veronique", "Supreme of Pheasant Smitane, Wild Rice, Eggplant Fermiere",
     "Bibb Lettuce Salad", "Bel Paese Cheese", "Peach Melba, Petits Fours"],
    [Wl("Dry Creek Dry Chenin Blanc 1973"),
     W("Burgundy", "Buena Vista", 1969, "rosso", "Stati Uniti", "California (Sonoma) (dedotta)"),
     Wl("Schramsberg Blanc de Noir 1971")],
    "Il cartoncino scrive 'Buena Vista Burgundy 1969' (vino rosso californiano, non un Borgogna francese).")

add("1975-11-12", "Gaston Thorn (primo ministro, Lussemburgo)",
    ["Smoked Columbia River Salmon, Melba Toast", "Stuffed Breast of Capon Tamara, Saffron Rice, Cauliflower with Parsley",
     "Watercress and Endive Salad", "Brie Cheese", "Mocha Parfait with Fine Champagne, Petits Fours"],
    [Wl("Dry Creek Dry Chenin Blanc 1973"), Wl("Wente Brothers Pinot Chardonnay 1973"), Wl("Mirassou au Naturel 1970")])

add("1976-01-27", "Yitzhak Rabin (primo ministro, Israele)",
    ["Red Snapper Bisque, Melba Toast", "Supreme of Striped Bass, Saffron Rice, Green Beans with Water Chestnuts, Tomatoes Provencale",
     "Hearts of Palm and Watercress Vinaigrette Salad", "Orange Sherbet with Fresh Fruit"],
    [Wl("Paul Masson Dry Sherry"), Wl("Louis Martini Pinot Chardonnay 1972"), Wl("Schramsberg Blanc de Blancs 1973")])

add("1976-03-17", "Liam Cosgrave (primo ministro, Irlanda)",
    ["Poached Columbia River Salmon, Fleurons", "Supreme of Royal Squab Veronique, Wild Rice, Broiled Tomatoes with Artichoke Hearts",
     "Bibb Lettuce Salad", "Brie Cheese", "Baked Alaska Flambe, Black Cherries with Irish Mist", "Irish Coffee"],
    [Wl("Chappellet Johannisberg Riesling 1973"), Wl("Saint Michelle Cabernet Sauvignon 1968"),
     Wl("Schramsberg Blanc de Blancs 1973")])

add("1976-03-30", "Re Hussein (Giordania)",
    ["Filet of Pompano Meuniere, Fleurons", "Roast Rack of Lamb, New Potatoes with Parsley, Spinach with Tangerines",
     "Watercress and Endive Salad", "Tilsit Cheese", "Bombe Nougatine, Petits Fours"],
    [Wl("Saint Michelle Chenin Blanc 1974"), Wl("Louis Martini Cabernet Sauvignon 1970"), Wl("Almaden Blanc de Blancs 1973")])

add("1976-06-02", "Re Juan Carlos e Regina Sofia (Spagna)",
    ["Mousseline of Red Snapper, Fleurons", "Supreme of Duckling, Grilled Orange Slices, Wild Rice Amandine, Zucchini with Mushrooms",
     "Hearts of Lettuce Salad", "Bel Paese Cheese", "Macadamia Nut Souffle, Sauce Sabayon"],
    [Wl("Saint Michelle Chenin Blanc 1974"), Wl("Charles Krug Gamay 1972"), Wl("Schramsberg Blanc de Blancs 1973")])

add("1976-07-07", "Regina Elisabetta II e Duca di Edimburgo (Regno Unito)",
    ["New England Lobster en Bellevue, Sauce Remoulade", "Saddle of Veal, Rice Croquettes, Broccoli Mornay",
     "Garden Salad", "Trappist Cheese", "Peach Ice Cream Bombe with Fresh Raspberries, Petits Fours"],
    [Wl("Sterling Chenin Blanc 1972"), Wl("Beaulieu Vineyard Cabernet Sauvignon 1968"), Wl("Schramsberg Blanc de Blancs 1973")],
    "Cena del Bicentenario.")

add("1976-07-15", "Helmut Schmidt (cancelliere, Germania Ovest)",
    ["Supreme of Sole Veronique", "Filet of Beef with Bearnaise Sauce, Dauphine Potatoes, Cauliflower Polonaise",
     "Garden Salad", "Tilsit Cheese", "Strawberry Vacherin, Raspberry Sauce"],
    [Wl("BV Beaufort Pinot Chardonnay 1973"), Wl("Louis Martini Cabernet Sauvignon 1970"),
     Wl("Beaulieu Champagne de Chardonnay 1971")])

add("1976-07-27", "Malcolm Fraser (primo ministro, Australia)",
    ["Melon and Prosciutto", "Supreme of Duckling, Saffron Rice, Asparagus Tips in Butter",
     "Bibb Lettuce Salad", "Port Salut Cheese", "Chocolate Mousse Chantilly, Petits Fours"],
    [Wl("Wente Brothers Sauvignon Blanc 1974"), Wl("Mirassou Premier Gamay Beaujolais 1975"), Wl("Beaulieu Extra Dry 1970")])

add("1976-08-03", "Urho Kekkonen (presidente, Finlandia)",
    ["Supreme of Red Snapper", "Tournedos with Mushroom Sauce, Carrots and Grapes, Broccoli Timbale",
     "Watercress and Hearts of Palm Vinaigrette Salad", "Brie Cheese", "Fresh Peach Mousse, Macaroons"],
    [Wl("BV Beaufort Pinot Chardonnay 1973"), Wl("Louis Martini Cabernet Sauvignon 1971"),
     Wl("Schramsberg Blanc de Blancs 1973")])

add("1976-09-21", "William Tolbert (presidente, Liberia)",
    ["Timbale of Sea Scallops", "Roast Rack of Lamb, Baked Celery with Almonds, Green Peas with Fresh Mint",
     "Asparagus and Lettuce Vinaigrette Salad", "Port Salut Cheese", "Charlotte Monticello"],
    [Wl("Saint Michelle Semillon Blanc 1975"), Wl("Almaden Cabernet Sauvignon 1971"), Wl("Beaulieu Extra Dry 1970")])

add("1976-12-06", "Giulio Andreotti (presidente del Consiglio, Italia)",
    ["Filet of Red Snapper Meuniere", "Supreme of Rock Cornish Hen, Wild Rice Croquettes, Zucchini with Mushrooms",
     "Watercress and Hearts of Palm Salad", "Trappist Cheese", "Chocolate Souffle, Vanilla Sauce"],
    [Wl("Saint Michelle Chenin Blanc 1975"), Wl("Louis Martini Cabernet Sauvignon 1970"), Wl("Beaulieu Extra Dry 1970")])
