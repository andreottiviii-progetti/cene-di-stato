"""Unisce i tre file di menù in dati/menu_tutti.json, il file che usano le bozze della pagina.

Fonti: gli stessi tre JSON letti da tabelle_vini.py (diario del Portale storico della
Presidenza della Repubblica, CC BY-NC 2.5 IT, e stampa per Mattarella).
Metodo: un oggetto per menù, ordinati per data (dal più recente), campi uniformi.
Rilanciabile: riscrive solo dati/menu_tutti.json. Uso: python strumenti/unisci_menu.py
"""
import json, pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
DATI = BASE / "dati"
FILE = [("menu_quirinale_2008_2014.json", "Napolitano", "diario"),
        ("menu_quirinale_immagini.json", "Napolitano", "diario"),
        ("menu_mattarella_stampa.json", "Mattarella", "stampa")]
DIARIO = "https://archivio.quirinale.it/aspr/diari/{}"

out = []
for nome, pres, origine in FILE:
    for m in json.loads((DATI / nome).read_text(encoding="utf-8"))["menu"]:
        ev = m.get("evento") or ""
        out.append({
            "data": m["data"], "presidente": pres, "tipo": m["tipo"],
            "luogo": m["luogo"], "occasione": m["occasione"],
            "piatti": m["piatti"],
            "vini": [{"vino": v["vino"], "cantina": v["cantina"], "annata": v["annata"]} for v in m["vini"]],
            "origine": origine,
            "fonti": [DIARIO.format(ev)] if ev else m.get("fonti", []),
            "affidabilita": m.get("affidabilita"),
            "note": m.get("note"),
        })
out.sort(key=lambda m: m["data"], reverse=True)
(DATI / "menu_tutti.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(out), "menù scritti in dati/menu_tutti.json")
