# -*- coding: utf-8 -*-
"""Giro 5 americhe: cerca nel dataset NYPL (gia' scaricato in locale, pubblico dominio)
i menu legati ai paesi del perimetro. Scrive l'elenco in dati/esteri/grezzi/giro5_americhe/nypl_candidati.tsv"""
import csv, re, os, sys
csv.field_size_limit(10**9)
base = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro4_usa_giappone\nypl"
out = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro5_americhe"
os.makedirs(out, exist_ok=True)
pat = re.compile(r"uruguay|montevideo|bolivia|la paz|ecuador|quito|guayaquil|colombia|bogot|caracas|venezuela|guyana|georgetown|panam|costa rica|san jos|nicaragua|managua|honduras|tegucigalpa|salvador|guatemala|dominican|santo domingo|haiti|port-au-prince|jamaica|kingston|nassau|bahamas|barbad|bridgetown|trinidad|port of spain|grenada|st\.? lucia|saint lucia|antigua|dominica|st\.? kitts|martinique|curacao|bermuda", re.I)
rows = []
with open(os.path.join(base, "Menu.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        txt = " | ".join(r.get(k, "") or "" for k in ("name","sponsor","event","venue","place","occasion","notes","location"))
        if pat.search(txt):
            rows.append((r["id"], r.get("date",""), txt.replace("\n"," ")[:300], r.get("page_count","")))
rows.sort(key=lambda x: x[1])
with open(os.path.join(out, "nypl_candidati.tsv"), "w", encoding="utf-8") as o:
    for x in rows: o.write("\t".join(x)+"\n")
print(len(rows))
for x in rows: print(x[0], x[1], x[2][:200])
