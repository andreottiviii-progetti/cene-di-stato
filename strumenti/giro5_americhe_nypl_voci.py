# -*- coding: utf-8 -*-
"""Estrae dal dataset NYPL locale le voci (piatti) dei menu indicati. Uso: python -I giro5_americhe_nypl_voci.py ID ID ..."""
import csv, sys, os
csv.field_size_limit(10**9)
base = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro4_usa_giappone\nypl"
ids = set(sys.argv[1:])
menu = {}
with open(os.path.join(base, "Menu.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        if r["id"] in ids: menu[r["id"]] = r
pages = {}
with open(os.path.join(base, "MenuPage.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        if r["menu_id"] in ids: pages[r["id"]] = r
dish = {}
with open(os.path.join(base, "Dish.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f): dish[r["id"]] = r["name"]
items = {}
with open(os.path.join(base, "MenuItem.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        if r["menu_page_id"] in pages:
            items.setdefault(pages[r["menu_page_id"]]["menu_id"], []).append((int(pages[r["menu_page_id"]]["page_number"] or 0), float(r["ypos"] or 0), float(r["xpos"] or 0), dish.get(r["dish_id"], "?")))
for i in ids:
    m = menu.get(i)
    if not m: continue
    print("=== ", i, m["date"], "|", m["sponsor"], "|", m["event"], "|", m["place"], "|", m["occasion"], "|", m["notes"])
    for it in sorted(items.get(i, [])): print("  ", it[0], round(it[1],2), round(it[2],2), it[3])
