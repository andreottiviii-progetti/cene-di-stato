# -*- coding: utf-8 -*-
# Giro 4 Africa. Cerca su Delpher (SRU KB, pubblico) e scansiona il testo OCR dei risultati (1945-1995) cercando menu/vini.
# Uso: python -I giro4_africa_delpher_scan.py "query1" "query2" ...   Salva i testi con menu in grezzi/giro4_africa/
import sys, re, urllib.request, urllib.parse, html, time, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
QUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(QUI, 'grezzi', 'giro4_africa'); os.makedirs(OUT, exist_ok=True)
KW = re.compile(r'(?i)\bmenu\b|wijnen|champagne|chambertin|bordeaux|meursault|riesling|chateau|château')
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script'}), timeout=40).read().decode('utf-8', 'replace')
done = set(f for f in os.listdir(OUT))
for q in sys.argv[1:]:
    u = "https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=15&startRecord=1&query=" + urllib.parse.quote(q)
    try: t = get(u)
    except Exception as e: print('ERR', q, e); continue
    print('##', q, re.findall(r'<srw:numberOfRecords>(\d+)', t)); time.sleep(3)
    for r in re.findall(r'<srw:record>(.*?)</srw:record>', t, re.S):
        ti = html.unescape((re.findall(r'<dc:title[^>]*>(.*?)</dc:title>', r, re.S) or [''])[0])
        d = (re.findall(r'<dc:date[^>]*>(.*?)</dc:date>', r) or [''])[0][:10]
        i = (re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>', r) or [''])[0]
        m = re.search(r'urn=(.*):ocr', i)
        if not m or not ('1945' <= d[:4] <= '1995'): continue
        urn = m.group(1); fn = 'delpher_' + re.sub(r'[^A-Za-z0-9]+', '_', urn) + '.txt'
        try: x = get('http://resolver.kb.nl/resolve?urn=%s:ocr' % urn)
        except Exception as e: print('  ERR', urn); continue
        x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))); time.sleep(2)
        hits = [mm.start() for mm in KW.finditer(x)]
        flag = 'MENU' if re.search(r'(?i)\bmenu\b', x) and re.search(r'(?i)wijn|champagne', x) else ''
        print('  ', d, ti[:70], urn, len(x), flag)
        if flag:
            open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(x)
