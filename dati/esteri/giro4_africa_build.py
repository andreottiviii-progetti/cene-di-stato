# -*- coding: utf-8 -*-
# Giro 4 Africa: unisce giro4_africa_dati*.py (ognuno definisce la lista MENU) e scrive giro4_africa.json.
# Rilanciabile: python -I giro4_africa_build.py
import json, os, glob, runpy, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
QUI = os.path.dirname(os.path.abspath(__file__))
CAMPI = ['paese','data','ospitante','ospite','occasione','luogo','piatti','vini','fonti','tipo_fonte','affidabilita','note']
tutti = []
for f in sorted(glob.glob(os.path.join(QUI, 'giro4_africa_dati*.py'))):
    tutti += runpy.run_path(f)['MENU']
for m in tutti:
    for c in CAMPI: assert c in m, (m.get('data'), c)
    assert m['note'].rstrip().endswith(('[aperta]','[sintesi]')), (m['data'], m['paese'])
    for v in m['vini']:
        for c in ('vino','cantina','annata','tipo','paese_vino','regione_vino'): assert c in v, (m['data'], v)
json.dump(tutti, open(os.path.join(QUI, 'giro4_africa.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.load(open(os.path.join(QUI, 'giro4_africa.json'), encoding='utf-8'))
from collections import Counter
c = Counter(m['paese'] for m in tutti)
print(len(tutti), 'menu'); 
for p, n in c.items():
    mm = [m for m in tutti if m['paese']==p]
    print(' ', p, n, 'con piatti', sum(1 for m in mm if m['piatti']), 'con vini', sum(1 for m in mm if m['vini']), 'con annate', sum(1 for m in mm if any(v['annata'] for v in m['vini'])))
