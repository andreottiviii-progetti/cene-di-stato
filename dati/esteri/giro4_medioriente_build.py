# -*- coding: utf-8 -*-
# Giro 4 medioriente: unisce giro4_medioriente_dati*.py e scrive giro4_medioriente.json (riprendibile)
import json, glob, os, importlib.util
here = os.path.dirname(os.path.abspath(__file__))
tutti = []
for f in sorted(glob.glob(os.path.join(here, "giro4_medioriente_dati*.py"))):
    spec = importlib.util.spec_from_file_location("m", f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    tutti.extend(m.DATI)
visti = set(); out = []
for x in tutti:
    k = (x["paese"], x["data"], x["ospite"][:30])
    if k in visti: continue
    visti.add(k); out.append(x)
campi = ["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note"]
for x in out:
    mancano = [c for c in campi if c not in x]
    assert not mancano, (x.get("data"), mancano)
    assert x["note"].rstrip().endswith(("[aperta]", "[sintesi]")), (x["data"], "note senza marca")
with open(os.path.join(here, "giro4_medioriente.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)
json.load(open(os.path.join(here, "giro4_medioriente.json"), encoding="utf-8"))
print(len(out), "voci")
from collections import Counter
print(Counter(x["paese"] for x in out))
