"""Giro 4: elenca cosa e' gia' coperto (paese x decennio) in tutti i file esteri
dei giri 1-3, per non rifare voci. Scrive dati/esteri/giro4_copertura.txt.
Fonte: dati/esteri_tutti.json + dati/esteri/giro2_*.json + giro3_*.json (escluso conferme)."""
import json, glob, collections, os
base = os.path.dirname(os.path.abspath(__file__))
files = [os.path.join(base, '..', 'esteri_tutti.json')]
files += sorted(glob.glob(os.path.join(base, 'giro2_*.json'))) + sorted(glob.glob(os.path.join(base, 'giro3_*.json')))
files = [f for f in files if 'conferme' not in f]
voci = []
for f in files:
    d = json.load(open(f, encoding='utf-8'))
    if isinstance(d, dict):
        d = d.get('menu') or d.get('voci') or []
    for v in d:
        if isinstance(v, dict):
            v['_file'] = os.path.basename(f); voci.append(v)
per = collections.defaultdict(list)
for v in voci:
    per[v.get('paese', '?')].append(v)
out = [f'Voci totali: {len(voci)}']
for p in sorted(per, key=lambda k: -len(per[k])):
    dec = collections.Counter((str(v.get('data') or '????')[:3] + '0') for v in per[p])
    out.append(f"\n## {p} ({len(per[p])}) decenni: " + ', '.join(f'{k}:{n}' for k, n in sorted(dec.items())))
    for v in sorted(per[p], key=lambda v: str(v.get('data'))):
        out.append(f"  {v.get('data')} | {str(v.get('ospite'))[:70]} | vini {len(v.get('vini') or [])}")
open(os.path.join(base, 'giro4_copertura.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print(out[0]); print('\n'.join(l for l in out if l.startswith('\n##')))
