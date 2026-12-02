# Costruisce giro2_mediterraneo.json leggendo tutti i file giro2_med_dati_*.py (lista CENE)
import json, glob, os, importlib.util
base = os.path.dirname(os.path.abspath(__file__))
out = []
for f in sorted(glob.glob(os.path.join(base, "giro2_med_dati_*.py"))):
    spec = importlib.util.spec_from_file_location("m", f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out.extend(m.CENE)
with open(os.path.join(base, "giro2_mediterraneo.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
with open(os.path.join(base, "giro2_mediterraneo.json"), encoding="utf-8") as fh:
    d = json.load(fh)
print(len(d), "cene")
for c in d:
    print(c["paese"], c["data"], "piatti", len(c["piatti"]), "vini", len(c["vini"]))
