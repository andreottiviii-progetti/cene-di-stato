# -*- coding: utf-8 -*-
"""Giro 5 Africa: cerca su Wikimedia Commons cartoncini di menu di cene di Stato africane.
Fonte: API pubblica di Commons (commons.wikimedia.org/w/api.php), sola lettura.
Metodo: poche ricerche testuali nello spazio File (namespace 6), una richiesta al secondo.
Uso: python -I giro5_africa_commons.py   (stampa l'elenco a video)
"""
import json, time, urllib.parse, urllib.request, os

QUERY = [
    "state banquet menu Africa", "state dinner menu Nigeria", "state banquet menu Ghana",
    "menu banquet Senegal", "menu diner d'Etat Africa", "state banquet menu Tanzania",
    "state banquet menu South Africa", "menu dinner President Zambia", "menu banquet Rwanda",
    "Staatsbankett Menü Namibia", "menu jantar de Estado Angola", "menu Gabon diner officiel",
]
UA = "cene-di-stato-ricerca/1.0 (ricerca storica sui menu; lettura sola)"
out = []
for q in QUERY:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "list": "search", "srsearch": q, "srnamespace": 6,
        "srlimit": 8, "format": "json"})
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.load(r)
        out.append("## " + q)
        for h in d.get("query", {}).get("search", []):
            out.append("  " + h["title"])
    except Exception as e:
        out.append("## %s ERRORE %s" % (q, e))
    time.sleep(1.2)
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "giro5_africa_commons_out.txt")
open(p, "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
