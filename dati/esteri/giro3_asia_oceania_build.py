# Costruisce giro3_asia_oceania.json unendo tutti i giro3_asia_oceania_dati_*.py (ognuno definisce LISTA).
# Rilanciabile: python giro3_asia_oceania_build.py
import glob, importlib.util, json, os
aqui = os.path.dirname(os.path.abspath(__file__))
tutti = []
for f in sorted(glob.glob(os.path.join(aqui, "giro3_asia_oceania_dati_*.py"))):
    spec = importlib.util.spec_from_file_location("m", f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    tutti.extend(m.LISTA)
visti = set(); out = []
for v in tutti:
    k = (v["paese"], v["data"], v["ospite"])
    if k in visti: continue
    visti.add(k); out.append(v)
with open(os.path.join(aqui, "giro3_asia_oceania.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
print(len(out), "menù scritti")
