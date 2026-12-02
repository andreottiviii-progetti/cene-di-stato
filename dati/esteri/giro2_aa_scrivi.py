# -*- coding: utf-8 -*-
import json, glob, os, importlib.util
base = os.path.dirname(os.path.abspath(__file__))
tutto = []
for f in sorted(glob.glob(os.path.join(base, "giro2_aa_dati*.py"))):
    spec = importlib.util.spec_from_file_location("m", f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for k in dir(m):
        if k.startswith("D") and isinstance(getattr(m, k), list):
            tutto += getattr(m, k)
out = os.path.join(base, "giro2_asia_america.json")
with open(out, "w", encoding="utf-8") as fh:
    json.dump(tutto, fh, ensure_ascii=False, indent=1)
with open(out, encoding="utf-8") as fh:
    d = json.load(fh)
print(len(d), "cene")
from collections import Counter
print(Counter(x["paese"] for x in d))
