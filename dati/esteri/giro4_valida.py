# Controlla i file giro4_*.json (formato comune, come area_mondo.json), conta per paese
# menu con piatti, con vini, con annate, e segnala possibili doppioni con le voci dei giri 1-3
# (stesso paese e stessa data). Fonte: file scritti dagli agenti del quarto giro (2/12/2026).
import json, collections, sys, glob, os
sys.stdout.reconfigure(encoding='utf-8')
base = os.path.dirname(os.path.abspath(__file__))
CAMPI = ["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note"]
CV = ["vino","cantina","annata","tipo","paese_vino","regione_vino"]
vecchi = [os.path.join(base,'..','esteri_tutti.json')] + glob.glob(os.path.join(base,'giro2_*.json')) + glob.glob(os.path.join(base,'giro3_*.json'))
chiavi = set()
for f in vecchi:
    if 'conferme' in f: continue
    for x in json.load(open(f, encoding='utf-8')):
        if isinstance(x, dict): chiavi.add((x.get('paese'), str(x.get('data'))))
tot = collections.defaultdict(lambda: [0,0,0,0,0])  # menu, piatti, vini, annate, n vini
problemi, doppi, n = [], [], 0
for f in sorted(glob.glob(os.path.join(base,'giro4_*.json'))):
    nome = os.path.basename(f)
    d = json.load(open(f, encoding='utf-8'))
    print(nome, len(d), "voci")
    for i, x in enumerate(d):
        n += 1
        manca = [c for c in CAMPI if c not in x]
        if manca: problemi.append(f"{nome}[{i}] manca {manca}")
        for v in x.get("vini") or []:
            m = [c for c in CV if c not in v]
            if m: problemi.append(f"{nome}[{i}] vino senza {m}")
        if (x.get('paese'), str(x.get('data'))) in chiavi: doppi.append(f"{nome}[{i}] {x.get('paese')} {x.get('data')} {str(x.get('ospite'))[:50]}")
        t = tot[x.get("paese")]
        vini = x.get("vini") or []
        t[0]+=1; t[1]+=bool(x.get("piatti")); t[2]+=bool(vini); t[3]+=any(v.get('annata') for v in vini); t[4]+=len(vini)
print("\npaese | menu | con piatti | con vini | con annate | vini")
for p, t in sorted(tot.items(), key=lambda kv: -kv[1][0]):
    print(f"{p} | " + " | ".join(map(str,t)))
s = [sum(t[k] for t in tot.values()) for k in range(5)]
print("TOTALE | " + " | ".join(map(str,s)))
print("\nproblemi:", len(problemi)); print("\n".join(problemi[:40]))
print("\npossibili doppioni (stesso paese e data dei giri 1-3):", len(doppi)); print("\n".join(doppi))

# doppioni interni al quarto giro (stesso paese e data in due voci)
viste = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(base,'giro4_*.json'))):
    for i, x in enumerate(json.load(open(f, encoding='utf-8'))):
        viste[(x.get('paese'), str(x.get('data')))].append(f"{os.path.basename(f)}[{i}] {str(x.get('ospite'))[:40]}")
dd = {k: v for k, v in viste.items() if len(v) > 1}
print("\ndoppioni interni al giro 4:", len(dd))
for k, v in dd.items(): print(k, v)
