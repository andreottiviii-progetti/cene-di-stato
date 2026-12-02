# -*- coding: utf-8 -*-
# Giro 4 Africa: scarica una pagina pubblica, la salva in grezzi/giro4_africa/ e ne stampa il testo (senza tag).
# Uso: python -I giro4_africa_pagina.py URL [max_caratteri]
import sys, re, os, html, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
QUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(QUI, 'grezzi', 'giro4_africa'); os.makedirs(OUT, exist_ok=True)
url = sys.argv[1]; mx = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (research script; read only)'})
try: b = urllib.request.urlopen(req, timeout=40).read()
except Exception as e: print('ERR', url, e); sys.exit()
t = b.decode('utf-8', 'replace')
open(os.path.join(OUT, 'pagina_' + re.sub(r'[^A-Za-z0-9]+', '_', url)[-80:] + '.html'), 'w', encoding='utf-8').write(t)
t = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', t); t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'\s+', ' ', t)
print(len(t)); print(t[:mx])
