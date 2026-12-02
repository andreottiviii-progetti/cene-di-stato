"""Conta i menù di dati/esteri/area_nord.json per paese, con vini e con annate.
Fonte: file scritto a mano dalla ricerca del 2/12/2026 (vedi area_nord.md). Solo lettura."""
import json
import sys
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent.parent / "dati" / "esteri" / "area_nord.json"
dati = json.loads(base.read_text(encoding="utf-8"))
tot, con_vini, con_annate = Counter(), Counter(), Counter()
for m in dati:
    p = m["paese"]
    tot[p] += 1
    if m["vini"]:
        con_vini[p] += 1
    if any(v.get("annata") for v in m["vini"]):
        con_annate[p] += 1
    for v in m["vini"]:
        assert set(v) == {"vino", "cantina", "annata", "tipo", "paese_vino", "regione_vino"}, v
for p in tot:
    print(p, "menù", tot[p], "con vini", con_vini[p], "con annate", con_annate[p])
print("TOTALE", sum(tot.values()), sum(con_vini.values()), sum(con_annate.values()))
sys.exit(0)
