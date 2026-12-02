# -*- coding: utf-8 -*-
import json, glob, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
tutti = []
for f in sorted(glob.glob(os.path.join(here, "giro3_medioriente_asiacentrale_dati*.py"))):
    spec = importlib.util.spec_from_file_location("m", f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    tutti.extend(m.DATI)
# controllo doppioni interni
visti = set()
out = []
for x in tutti:
    k = (x["paese"], x["data"], x["ospite"][:30])
    if k in visti: continue
    visti.add(k); out.append(x)
with open(os.path.join(here, "giro3_medioriente_asiacentrale.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
json.load(open(os.path.join(here, "giro3_medioriente_asiacentrale.json"), encoding="utf-8"))
print(len(out), "voci")
