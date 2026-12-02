# -*- coding: utf-8 -*-
"""Elenca le coppie distinte (vino, cantina) dei menu delle cene di Stato.
Fonte: dati/menu_tutti.json (campo "vini" di ogni menu).
Metodo: scorre tutti i menu, raccoglie le coppie (vino, cantina) senza annata,
conta in quanti menu compaiono e scrive dati/vini_distinti.csv. Rilanciabile.
"""
import json, csv, os, collections
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dati")
menu = json.load(open(os.path.join(base, "menu_tutti.json"), encoding="utf-8"))
c = collections.Counter()
for m in menu:
    for v in m.get("vini", []):
        c[(v.get("vino") or "", v.get("cantina") or "")] += 1
with open(os.path.join(base, "vini_distinti.csv"), "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f); w.writerow(["vino", "cantina", "n_menu"])
    for (a, b), n in sorted(c.items()):
        w.writerow([a, b, n])
print(len(c), "coppie distinte")
