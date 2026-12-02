# -*- coding: utf-8 -*-
"""Costruisce dati/esteri/usa.json (cene di Stato della Casa Bianca con menu e vini) unendo i moduli usa_p*.py,
e dati/esteri/usa_cene_elenco.json (elenco di tutte le cene di Stato dal 1874, dalla Wikipedia, con il segno di
quelle coperte). Uso: python -I -X utf8 dati/esteri/costruisci_usa.py"""
import os, sys, json, importlib, collections
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)

MODULI = ["usa_p1_obama", "usa_p2_ford", "usa_p3_carter", "usa_p4_clinton", "usa_p5_bush43", "usa_p6_recenti", "usa_p7_italia"]
CAMPI = ["paese", "data", "presidente_ospitante", "ospite", "occasione", "luogo", "piatti", "vini", "fonti", "tipo_fonte", "affidabilita", "note"]
CAMPI_VINO = ["vino", "cantina", "annata", "tipo", "paese_vino", "regione_vino"]
TIPI = {"bollicine", "bianco", "rosato", "rosso", "dolce", "fortificato", "non_noto"}

cene = []
for m in MODULI:
    cene += importlib.import_module(m).LIST
cene.sort(key=lambda d: (d["data"], d["ospite"]))

# controlli
err = []
visti = set()
for d in cene:
    for c in CAMPI:
        if c not in d:
            err.append((d["data"], "manca " + c))
    k = (d["data"], d["ospite"][:25])
    if k in visti:
        err.append((d["data"], "duplicato"))
    visti.add(k)
    if d["tipo_fonte"] not in ("ufficiale", "stampa", "archivio") or d["affidabilita"] not in ("alta", "media", "bassa"):
        err.append((d["data"], "tipo_fonte/affidabilita"))
    for w in d["vini"]:
        for c in CAMPI_VINO:
            if c not in w:
                err.append((d["data"], "vino senza " + c))
        if w["tipo"] not in TIPI:
            err.append((d["data"], "tipo " + str(w["tipo"])))
        if w["annata"] is not None and not isinstance(w["annata"], int):
            err.append((d["data"], "annata " + str(w["annata"])))
if err:
    print("ERRORI:", err[:20])

out = os.path.join(QUI, "usa.json")
json.dump(cene, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# elenco di tutte le cene (Wikipedia) con segno di copertura
sk = json.load(open(os.path.join(QUI, "grezzi", "usa", "scheletro_wikipedia.json"), encoding="utf-8"))
date_con = {d["data"]: d for d in cene}
elenco = []
for r in sk:
    d = date_con.get(r["data"])
    elenco.append({"data": r["data"], "presidente": r["presidente"], "paese": r["paese"], "ospite": r["ospite"],
                   "in_usa_json": d is not None, "con_vini": bool(d and d["vini"]),
                   "fonte_elenco": "https://en.wikipedia.org/wiki/List_of_U.S._State_Dinners"})
json.dump(elenco, open(os.path.join(QUI, "usa_cene_elenco.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# statistiche
tot = len(cene)
con_vini = [d for d in cene if d["vini"]]
nvini = sum(len(d["vini"]) for d in cene)
con_annata = [d for d in cene if any(w["annata"] for w in d["vini"])]
vini_annata = sum(1 for d in cene for w in d["vini"] if w["annata"])
usa = sum(1 for d in cene for w in d["vini"] if w["paese_vino"] == "Stati Uniti")
print("cene totali", tot, "| con vini", len(con_vini), "| con almeno un'annata", len(con_annata))
print("anni", min(d["data"] for d in cene), max(d["data"] for d in cene))
print("vini totali", nvini, "| con annata", vini_annata, "| americani", usa, "%.1f%%" % (100 * usa / nvini))
paesi = collections.Counter(w["paese_vino"] for d in cene for w in d["vini"])
print("paesi vino", dict(paesi))
print("per presidente:", dict(collections.Counter(d["presidente_ospitante"] for d in cene)))
print("tipo_fonte:", dict(collections.Counter(d["tipo_fonte"] for d in cene)))
print("tipi vino:", dict(collections.Counter(w["tipo"] for d in cene for w in d["vini"])))
cant = collections.Counter(w["cantina"] for d in cene for w in d["vini"] if w["cantina"])
print("cantine top:", cant.most_common(25))
reg = collections.Counter((w["regione_vino"] or "?").replace(" (dedotta)", "").split(" (")[0] for d in cene for w in d["vini"] if w["paese_vino"] == "Stati Uniti")
print("stati:", reg.most_common(12))
print("Italia:", [(d["data"], d["ospite"][:22], len(d["vini"])) for d in cene if ("Italia" in d["ospite"] or "Italy" in d["ospite"])])
anni = collections.Counter(d["data"][:4] for d in con_vini)
print("anni con vini:", sorted(anni.items()))
elen_tot = len(elenco)
print("elenco Wikipedia", elen_tot, "| coperte", sum(1 for e in elenco if e["in_usa_json"]), "| con vini", sum(1 for e in elenco if e["con_vini"]))
