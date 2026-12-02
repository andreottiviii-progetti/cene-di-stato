# -*- coding: utf-8 -*-
# Giro 4 Africa: legge il testo OCR di articoli Delpher (KB, API pubblica) e lo salva in grezzi/giro4_africa/.
# Uso: python -I giro4_africa_leggi.py urn1 urn2 ...   (stampa il testo intero, max 3500 caratteri)
import sys, re, urllib.request, html, time, os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, 'grezzi', 'giro4_africa'); os.makedirs(OUT, exist_ok=True)
for urn in sys.argv[1:]:
    u = 'http://resolver.kb.nl/resolve?urn=%s:ocr' % urn
    try:
        t = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script'}), timeout=30).read().decode('utf-8', 'replace')
    except Exception as e:
        print(urn, 'ERR', e); continue
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'\s+', ' ', t)
    open(os.path.join(OUT, 'delpher_' + re.sub(r'[^A-Za-z0-9]+', '_', urn) + '.txt'), 'w', encoding='utf-8').write(t)
    print('=====', urn, len(t)); print(t[:3500]); time.sleep(2)
