"""Controlla e conta i menu in dati/esteri/area_mondo.json.

Fonte: raccolta a mano da ricerche web (2/12/2026), vedi dati/esteri/area_mondo.md.
Uso:  python -I strumenti/esteri_mondo_valida.py
Non scarica nulla: legge solo il file JSON.
"""
import json
import sys
from collections import Counter
from pathlib import Path

CAMPI = ["paese", "data", "ospitante", "ospite", "occasione", "luogo",
         "piatti", "vini", "fonti", "tipo_fonte", "affidabilita", "note"]
CAMPI_VINO = ["vino", "cantina", "annata", "tipo", "paese_vino", "regione_vino"]
TIPI = {"bollicine", "bianco", "rosato", "rosso", "dolce", "fortificato", "non_noto"}
AFF = {"alta", "media", "bassa"}


def main():
    base = Path(__file__).resolve().parent.parent
    percorso = base / "dati" / "esteri" / "area_mondo.json"
    dati = json.loads(percorso.read_text(encoding="utf-8"))
    errori = []
    per_paese = Counter()
    con_annate = Counter()
    con_vini = Counter()
    for i, m in enumerate(dati):
        for c in CAMPI:
            if c not in m:
                errori.append(f"voce {i}: manca {c}")
        if m.get("affidabilita") not in AFF:
            errori.append(f"voce {i}: affidabilita non valida")
        for v in m.get("vini", []):
            for c in CAMPI_VINO:
                if c not in v:
                    errori.append(f"voce {i}: vino senza {c}")
            if v.get("tipo") not in TIPI:
                errori.append(f"voce {i}: tipo vino non valido {v.get('tipo')}")
        p = m["paese"]
        per_paese[p] += 1
        if m.get("vini"):
            con_vini[p] += 1
        if any(v.get("annata") for v in m.get("vini", [])):
            con_annate[p] += 1
    print("Menu totali:", len(dati))
    print(f"{'paese':16} {'menu':>5} {'con vini':>9} {'con annate':>11}")
    for p, n in sorted(per_paese.items(), key=lambda x: -x[1]):
        print(f"{p:16} {n:5d} {con_vini[p]:9d} {con_annate[p]:11d}")
    print("Totale con vini:", sum(con_vini.values()),
          "| con almeno un'annata:", sum(con_annate.values()))
    n_vini = sum(len(m.get("vini", [])) for m in dati)
    n_ann = sum(1 for m in dati for v in m.get("vini", []) if v.get("annata"))
    print("Vini elencati:", n_vini, "| con annata:", n_ann)
    if errori:
        print("ERRORI:")
        for e in errori:
            print(" ", e)
        sys.exit(1)
    print("JSON valido.")


if __name__ == "__main__":
    main()
