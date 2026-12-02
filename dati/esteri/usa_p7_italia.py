# -*- coding: utf-8 -*-
"""Cene di Stato per ospiti italiani senza vini trovati. I piatti vengono dalla cronologia 'Italian State Dinners at the
White House' della White House Historical Association (riassunto dei menu, non il menu completo). I vini restano vuoti:
non sono stati trovati in fonti libere e leggibili da programma."""
from usa_lib import D

WHHA = "https://www.whitehousehistory.org/press-room/press-timelines/italian-state-dinners-at-the-white-house"
LIST = []
NV = ("CENA PER OSPITI ITALIANI. Vini non trovati nelle fonti libere consultate; record tenuto per completare l'elenco delle cene per l'Italia. "
      "I piatti sono quelli citati nel riassunto della White House Historical Association, non il menu intero.")


def add(data, pres, ospite, piatti, note="", fonti=None):
    LIST.append(D(data, pres, ospite, "Cena di Stato", "Casa Bianca", piatti, [], fonti or [WHHA], "stampa", "bassa", NV + (" " + note if note else "")))


add("1964-01-14", "Lyndon B. Johnson", "Antonio Segni (presidente della Repubblica, Italia)",
    ["Maryland crab meat", "filet of beef", "waffled potatoes", "string beans amandine", "endive and watercress salad", "brie cheese", "mocha mousse"],
    "Intrattenimento: Robert Merrill e i New Christy Minstrels.")
add("1965-04-20", "Lyndon B. Johnson", "Aldo Moro (presidente del Consiglio, Italia)",
    ["Florida pompano ('Pompano Moro')", "roast sirloin of beef", "braised celery", "asparagus", "Charlotte Russe"],
    "Intrattenimento: Leontyne Price. Questa cena non e' nell'elenco Wikipedia delle State Dinners ma e' definita 'State Dinner' dalla White House Historical Association.")
add("1967-09-19", "Lyndon B. Johnson", "Giuseppe Saragat (presidente della Repubblica, Italia)",
    ["torta di compleanno per i 69 anni di Saragat (menu non riportato)"],
    "Intrattenimento: Richard Kiley. Questa cena non e' nell'elenco Wikipedia ma e' definita 'State Dinner' dalla White House Historical Association.")
add("1971-02-18", "Richard Nixon", "Emilio Colombo (presidente del Consiglio, Italia)",
    ["salmon from the Columbia River", "filet mignon Potenza"],
    "Citazione dal brindisi di Colombo sul menu (salmone del Columbia, filetto 'Potenza', la sua citta' natale).")
add("1973-04-17", "Richard Nixon", "Giulio Andreotti (presidente del Consiglio, Italia)",
    [],
    "Dopo la cena, Frank Sinatra canto' nell'East Room. Data: 17/4/1973 secondo la White House Historical Association, 18/4/1973 secondo la Wikipedia.")
add("1982-03-25", "Ronald Reagan", "Sandro Pertini (presidente della Repubblica, Italia)",
    [],
    "Dopo la cena cantarono Frank Sinatra e Perry Como. I cartoncini dei menu di Reagan non sono digitalizzati in modo ricercabile.")
add("1989-10-11", "George H. W. Bush", "Francesco Cossiga (presidente della Repubblica, Italia)",
    ["herbed mozzarella cheese shipped from Italy", "medallion of veal Piemontese", "cepes au gratin", "jalapeno gnocchi"],
    "Il cartoncino del menu (con i vini) e' nella raccolta FOIA 2010-1703-F della Bush Library, online solo su catalog.archives.gov, il cui robots.txt vieta l'accesso automatico: non scaricato.",
    [WHHA, "https://www.bush41library.gov/digital-research-room/finding-aid/foia/records-white-house-menus"])
add("1990-03-06", "George H. W. Bush", "Giulio Andreotti (presidente del Consiglio, Italia)",
    ["mushroom terrine", "truffle mousseline", "crown roast of lamb", "chocolate truffles"],
    "Come sopra: cartoncino con i vini nella raccolta FOIA della Bush Library (solo su catalog.archives.gov, non scaricato).",
    [WHHA, "https://www.bush41library.gov/digital-research-room/finding-aid/foia/records-white-house-menus"])
add("1996-04-02", "Bill Clinton", "Oscar Luigi Scalfaro (presidente della Repubblica, Italia)",
    ["zucchini soup", "lamb with basil polenta", "portabello mushrooms and roasted peppers", "strawberry surprise with lemon burned cream", "almond pistachio nougat in a chestnut gondola"],
    "Le pagine web della Casa Bianca di Clinton con i vini partono dal 1997; per il 1996 non c'e' pagina archiviata. Questa cena non e' nell'elenco Wikipedia.")
