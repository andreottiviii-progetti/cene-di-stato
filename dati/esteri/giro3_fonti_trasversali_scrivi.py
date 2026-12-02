# -*- coding: utf-8 -*-
"""Costruisce giro3_fonti_trasversali.json unendo tutti i giro3_fonti_trasversali_dati*.py.
Rilanciabile: ricostruisce da zero. Scarta i doppioni (paese+data) rispetto agli altri file in dati/.
Uso: python -I giro3_fonti_trasversali_scrivi.py
"""
import glob
import importlib.util
import json
import os

QUI = os.path.dirname(os.path.abspath(__file__))
DATI = os.path.dirname(QUI)
USCITA = os.path.join(QUI, "giro3_fonti_trasversali.json")


def carica_modulo(percorso):
    spec = importlib.util.spec_from_file_location(os.path.basename(percorso)[:-3], percorso)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def esistenti():
    visti = set()
    files = [os.path.join(DATI, "esteri_tutti.json")]
    files += glob.glob(os.path.join(QUI, "*.json"))
    for f in files:
        if os.path.abspath(f) == os.path.abspath(USCITA):
            continue
        try:
            with open(f, encoding="utf-8") as fh:
                d = json.load(fh)
        except Exception:
            continue
        if isinstance(d, list):
            for m in d:
                if isinstance(m, dict):
                    visti.add((m.get("paese"), m.get("data")))
    return visti


def main():
    gia = esistenti()
    out, scartati, chiavi = [], [], set()
    for p in sorted(glob.glob(os.path.join(QUI, "giro3_fonti_trasversali_dati*.py"))):
        for m in carica_modulo(p).MENU:
            k = (m["paese"], m["data"])
            k2 = (m["paese"], m["data"], m["luogo"])
            if k in gia or k2 in chiavi:
                scartati.append(k)
                continue
            chiavi.add(k2)
            out.append(m)
    with open(USCITA, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    with open(USCITA, encoding="utf-8") as fh:
        json.load(fh)
    print("scritti", len(out), "scartati come doppioni", scartati)
    cont = {}
    for m in out:
        c = cont.setdefault(m["paese"], [0, 0, 0])
        c[0] += 1
        c[1] += 1 if m["vini"] else 0
        c[2] += 1 if any(x.get("annata") for x in m["vini"]) else 0
    for k, c in sorted(cont.items()):
        print(k, "menu", c[0], "con vini", c[1], "con annate", c[2])


main()
