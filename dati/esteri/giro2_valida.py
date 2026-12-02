# Controlla i file giro2_*.json (formato comune) e conta per paese menu con piatti e con vini.
# Fonte: file scritti dagli agenti del secondo giro (2/12/2026). Metodo: json.load + controllo campi.
import json, collections, sys
sys.stdout.reconfigure(encoding='utf-8')
CAMPI = ["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note"]
CV = ["vino","cantina","annata","tipo","paese_vino","regione_vino"]
FILE = ["giro2_est.json","giro2_mediterraneo.json","giro2_asia_america.json","giro2_storici.json"]
tot = collections.defaultdict(lambda: [0,0,0,0])  # menu, con piatti, con vini, n vini
problemi = []
for f in FILE:
    d = json.load(open(f, encoding='utf-8'))
    for i, x in enumerate(d):
        manca = [c for c in CAMPI if c not in x]
        if manca: problemi.append(f"{f}[{i}] manca {manca}")
        for v in x.get("vini") or []:
            m = [c for c in CV if c not in v]
            if m: problemi.append(f"{f}[{i}] vino senza {m}")
        t = tot[x["paese"]]
        t[0] += 1; t[1] += bool(x.get("piatti")); t[2] += bool(x.get("vini")); t[3] += len(x.get("vini") or [])
    print(f, len(d), "voci")
c = json.load(open("giro2_conferme.json", encoding='utf-8'))
print("giro2_conferme.json", len(c), "voci", collections.Counter(x["esito"] for x in c))
print("\npaese | menu | con piatti | con vini | vini")
for p, t in sorted(tot.items(), key=lambda kv: -kv[1][0]):
    print(f"{p} | {t[0]} | {t[1]} | {t[2]} | {t[3]}")
s = [sum(t[k] for t in tot.values()) for k in range(4)]
print("TOTALE |", " | ".join(map(str, s)))
print("\nproblemi:", len(problemi)); print("\n".join(problemi[:30]))
