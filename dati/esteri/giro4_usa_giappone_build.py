# Costruisce giro4_usa_giappone.json unendo tutti i file giro4_usa_giappone_dati*.py (si rilancia dopo ogni aggiunta)
import importlib.util, glob, json, os
qui = os.path.dirname(os.path.abspath(__file__))
voci = []
for f in sorted(glob.glob(os.path.join(qui, "giro4_usa_giappone_dati*.py"))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    voci.extend(m.VOCI)
chiavi = ["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note"]
for v in voci:
    for k in chiavi:
        assert k in v, (v.get("data"), k)
    assert v["note"].rstrip().endswith(("[aperta]", "[sintesi]")), v["data"]
voci.sort(key=lambda v: (v["paese"], v["data"]))
with open(os.path.join(qui, "giro4_usa_giappone.json"), "w", encoding="utf-8") as o:
    json.dump(voci, o, ensure_ascii=False, indent=1)
d = json.load(open(os.path.join(qui, "giro4_usa_giappone.json"), encoding="utf-8"))
print(len(d), "voci")
from collections import Counter
dec = Counter((v["paese"], v["data"][:3] + "0") for v in d)
for k, n in sorted(dec.items()):
    sub = [v for v in d if (v["paese"], v["data"][:3] + "0") == k]
    print(k, n, "piatti:", sum(1 for v in sub if v["piatti"]), "vini:", sum(1 for v in sub if v["vini"]), "annate:", sum(1 for v in sub if any(w["annata"] for w in v["vini"])))
