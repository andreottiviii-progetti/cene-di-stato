# -*- coding: utf-8 -*-
"""Giro 5 Nord Africa / Medio Oriente - elenco dei candidati nei testi di menustory GIA' SCARICATI (giro 4).
Fonte: dati/esteri/grezzi/giro4_francia_italiani/*.txt (menustory.com, robots.txt lo permette).
Metodo: cerca le intestazioni di data e segna quelle con parole del perimetro (luoghi o ospiti) nelle righe vicine.
Solo lettura. Stampa a video."""
import re, glob, os, sys, json
sys.stdout.reconfigure(encoding='utf-8')
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dati', 'esteri')
G = os.path.join(BASE, 'grezzi', 'giro4_francia_italiani')
KW = re.compile(r"tunis|alg[ée]ri|alger\b|oran\b|constantine|bône|beyrouth|liban|syri|irak|iraq|damas|bagdad|jordan|hachémite|koweit|koweït|qatar|bahre|oman|libye|libyen|tripoli|mauritan|arm[ée]ni|g[ée]orgi|afghan|ouzb|turkm|tadj|kirg|palest|y[ée]men|bey de|emir", re.I)
DATE = re.compile(r"^\s*(\d{1,2}|1er)\s+(janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|septembre|octobre|novembre|d[ée]cembre)\s+(\d{4})\s*$", re.I)
# date gia' presenti nei dati (paese Francia)
gia = set()
for f in glob.glob(os.path.join(BASE, '*.json')):
    try: d = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    if isinstance(d, list):
        for m in d:
            if isinstance(m, dict): gia.add(str(m.get('data')))
for fn in sorted(glob.glob(os.path.join(G, '*.txt'))):
    L = open(fn, encoding='utf-8', errors='replace').read().split('\n')
    for i, l in enumerate(L):
        m = DATE.match(l)
        if not m: continue
        blk = ' / '.join(x.strip() for x in L[i+1:i+14])
        hd = ' / '.join(x.strip() for x in L[i+1:i+9])
        if KW.search(hd):
            mesi = ['janvier','fevrier','mars','avril','mai','juin','juillet','aout','septembre','octobre','novembre','decembre']
            mm = m.group(2).lower().replace('é','e').replace('û','u')
            try: mn = mesi.index(mm)+1
            except ValueError: mn = 0
            iso = '%s-%02d-%02d' % (m.group(3), mn, 1 if m.group(1)=='1er' else int(m.group(1)))
            print(os.path.basename(fn)[:34], i+1, iso, 'GIA' if iso in gia else 'NUOVO', '|', hd[:170])
