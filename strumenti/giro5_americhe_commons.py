# -*- coding: utf-8 -*-
"""Giro 5 americhe: interroga l'API pubblica di Wikimedia Commons (poche richieste, con pausa) cercando
file/categorie di menu di cene di Stato e banchetti per i paesi del perimetro. Scrive grezzo in
dati/esteri/grezzi/giro5_americhe/commons.txt"""
import json, time, urllib.parse, urllib.request, os
OUT = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro5_americhe"
os.makedirs(OUT, exist_ok=True)
UA = "ricerca-menu-cene-di-stato/1.0 (progetto di ricerca storica, lettura sola)"
QUERY = ["menú banquete oficial presidente Colombia", "menu banquet state dinner Jamaica", "menú cena de gala Venezuela presidente",
         "menu dinner Haiti president banquet", "menú banquete Uruguay presidente", "menu dinner Panama president banquet",
         "menú banquete Ecuador presidente", "menu diner Guatemala presidente", "menu banquet Trinidad Government House", "menú banquete Bolivia presidente",
         "menu banquet Barbados Government House", "menú banquete oficial Costa Rica", "menú banquete Nicaragua OR Honduras OR \"El Salvador\" presidente"]
res = []
for q in QUERY:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action":"query","list":"search","srsearch":q,"srnamespace":"6|14","srlimit":"15","format":"json"})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=30))
        for h in d["query"]["search"]:
            res.append(q + " => " + h["title"])
    except Exception as e:
        res.append(q + " ERR " + str(e))
    time.sleep(2)
open(os.path.join(OUT, "commons.txt"), "w", encoding="utf-8").write("\n".join(res))
print("\n".join(res))
