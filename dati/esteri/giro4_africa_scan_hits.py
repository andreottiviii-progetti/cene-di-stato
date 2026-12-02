# -*- coding: utf-8 -*-
# Giro 4 Africa: scansiona il testo OCR (Delpher) degli articoli gia' elencati in grezzi/giro4_africa/delpher_hits*.json
# e segnala quelli con menu/vini. Uso: python -I giro4_africa_scan_hits.py anno_da anno_a [parola_nel_titolo_o_query]
import sys, re, os, json, glob, html, time, urllib.request
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
QUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(QUI, 'grezzi', 'giro4_africa')
a, b = sys.argv[1], sys.argv[2]; filt = sys.argv[3].lower() if len(sys.argv) > 3 else ''
hits = {}
for f in glob.glob(os.path.join(OUT, 'delpher_hits*.json')): hits.update(json.load(open(f, encoding='utf-8')))
for urn, (d, ti, q) in sorted(hits.items(), key=lambda x: x[1][0]):
    if not (a <= d[:4] <= b): continue
    if filt and filt not in (ti + ' ' + q).lower(): continue
    fn = os.path.join(OUT, 'delpher_' + re.sub(r'[^A-Za-z0-9]+', '_', urn) + '.txt')
    if os.path.exists(fn): x = open(fn, encoding='utf-8').read()
    else:
        try: x = urllib.request.urlopen(urllib.request.Request('http://resolver.kb.nl/resolve?urn=%s:ocr' % urn, headers={'User-Agent': 'research-script'}), timeout=30).read().decode('utf-8', 'replace')
        except Exception as e: print('ERR', urn, e); time.sleep(3); continue
        x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))); time.sleep(2)
        open(fn, 'w', encoding='utf-8').write(x)
    men = bool(re.search(r'(?i)\bmenu\b', x)); win = bool(re.search(r'(?i)wijn|champagne|chambertin|bordeaux|riesling|chateau|château', x))
    print(d, ti[:60].encode('ascii','replace').decode(), urn, len(x), 'MENU' if men else '', 'WIJN' if win else '')
