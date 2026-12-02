"""Crea le tabelle dei vini dai menù raccolti.

Fonti (cartella dati/):
- menu_quirinale_2008_2014.json: menù allegati al Diario storico del Portale storico
  della Presidenza della Repubblica (CC BY-NC 2.5 IT), testo estratto dai PDF;
- menu_quirinale_immagini.json: stessi diari, menù letti dalle schermate dei PDF;
- menu_mattarella_stampa.json: cene di Mattarella ricostruite dalla stampa (link in ogni riga).
Metodo: un vino per riga (vini.csv), un piatto per riga (piatti.csv), conteggi a video.
Rilanciabile: riscrive solo i CSV. Uso: python strumenti/tabelle_vini.py
"""
import csv, json, collections, pathlib, sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = pathlib.Path(__file__).resolve().parent.parent
DATI = BASE / "dati"
FILE = [("menu_quirinale_2008_2014.json", "Napolitano", "diario (testo)"),
        ("menu_quirinale_immagini.json", "Napolitano", "diario (immagine)"),
        ("menu_mattarella_stampa.json", "Mattarella", "stampa")]

menu = []
for nome, pres, origine in FILE:
    d = json.loads((DATI / nome).read_text(encoding="utf-8"))
    for m in d["menu"]:
        m = dict(m, presidente=pres, origine=origine)
        m.setdefault("evento", "")
        m.setdefault("pdf", "")
        m["rif"] = m["pdf"] or " ".join(m.get("fonti", [])[:1])
        menu.append(m)
menu.sort(key=lambda m: m["data"])

with open(DATI / "vini.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["data", "presidente", "tipo", "luogo", "occasione", "vino", "cantina", "annata", "origine", "riferimento"])
    for m in menu:
        for v in m["vini"]:
            w.writerow([m["data"], m["presidente"], m["tipo"], m["luogo"], m["occasione"], v["vino"], v["cantina"] or "", v["annata"] or "", m["origine"], m["evento"] or m["rif"]])

with open(DATI / "piatti.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["data", "presidente", "tipo", "luogo", "occasione", "ordine", "piatto", "origine"])
    for m in menu:
        for i, p in enumerate(m["piatti"], 1):
            w.writerow([m["data"], m["presidente"], m["tipo"], m["luogo"], m["occasione"], i, p, m["origine"]])

vini = [v for m in menu for v in m["vini"]]
tipi = collections.Counter(m["tipo"] for m in menu)
print(f"menù: {len(menu)}  per presidente: {dict(collections.Counter(m['presidente'] for m in menu))}  per tipo: {dict(tipi)}")
print(f"vini: {len(vini)}, con cantina {sum(bool(v['cantina']) for v in vini)}, con annata {sum(bool(v['annata']) for v in vini)}")


def cantina(v):
    c = (v["cantina"] or "").replace(" (dedotta)", "")
    return {"Ferrari (Lunelli)": "Ferrari / Tenute Lunelli", "Ferrari (Tenute Lunelli)": "Ferrari / Tenute Lunelli",
            "Tenute Lunelli": "Ferrari / Tenute Lunelli", "Ferrari": "Ferrari / Tenute Lunelli"}.get(c, c)


for titolo, filtro in [("tutti i menù", lambda m: True), ("solo pasti al Quirinale", lambda m: m["tipo"] == "quirinale")]:
    c = collections.Counter(cantina(v) for m in menu if filtro(m) for v in m["vini"] if v["cantina"])
    print(f"cantine più servite ({titolo}):")
    for k, n in c.most_common(10):
        print(f"  {n}  {k}")
