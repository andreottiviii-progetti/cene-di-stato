# Elabora in locale il dataset NYPL "What's on the menu?" e cerca menu della Casa Bianca / cene di Stato / ospiti stranieri.
import csv, re, sys, os
csv.field_size_limit(10**9)
base = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro4_usa_giappone\nypl"
pat = re.compile(r"white house|state dinner|presidente?|president |prime minister|emperor|king |queen |embassy|ambassad|legation|japanese|state banquet|palace|governor general|premier|visit of|reception.*honor|in honor of|honor of", re.I)
rows = []
with open(os.path.join(base, "Menu.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        txt = " | ".join([r.get(k, "") for k in ("name","sponsor","event","venue","place","occasion","notes","location")])
        yr = (r.get("date") or "")[:4]
        if re.search(r"white house|state dinner|state banquet|emperor|prime minister|president of|ambassad|legation|embassy|honor of|honour of|king of|queen of", txt, re.I):
            rows.append((r["id"], r.get("date",""), txt.replace("\n"," ")[:260], r.get("physical_description",""), r.get("page_count","")))
print(len(rows), "menu candidati")
rows.sort(key=lambda x: x[1])
with open(os.path.join(base, "candidati.tsv"), "w", encoding="utf-8") as o:
    for x in rows:
        o.write("\t".join(x)+"\n")
for x in rows:
    y = x[1][:4]
    if y.isdigit() and 1945 <= int(y) <= 2000:
        print(x[0], x[1], x[2][:200])
