# -*- coding: utf-8 -*-
# Giro 4 Africa. Lavoro in background: aspetta che Delpher (SRU della Koninklijke Bibliotheek) tolga il blocco 429
# (aspetta il tempo indicato dal server, perche' ogni richiesta durante il blocco lo allunga), poi fa poche ricerche mirate con pause lunghe, legge l'OCR dei risultati
# 1945-1995 e salva in grezzi/giro4_africa/ i testi che contengono "menu" e vini. Scrive il log in grezzi/giro4_africa/dopo_log.txt.
import sys, re, os, time, html, urllib.request, urllib.parse, urllib.error
QUI = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(QUI, 'grezzi', 'giro4_africa'); os.makedirs(OUT, exist_ok=True)
LOG = open(os.path.join(OUT, 'dopo_log.txt'), 'a', encoding='utf-8')
def log(*a):
    s = ' '.join(str(x) for x in a); LOG.write(s + '\n'); LOG.flush()
BASE = "https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=%d&startRecord=1&query="
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script'}), timeout=40).read().decode('utf-8', 'replace')
t0 = time.time()
while True:
    try: get(BASE % 1 + 'Senghor'); break
    except urllib.error.HTTPError as e:
        if e.code != 429: log('errore', e); sys.exit()
        att = int(e.headers.get('Retry-After', '3000')) + 120   # ogni richiesta durante il blocco lo allunga: si aspetta quanto dice il server
    if time.time() - t0 > 9000: log('ancora bloccato, rinuncio'); sys.exit()
    time.sleep(att)
log('sbloccato dopo', int(time.time() - t0), 's')
QS = ['Houphouet and Krijgsraadzaal', 'Senghor and menu and diner', 'Senghor and Krijgsraadzaal', 'Bourguiba and menu and diner and Huis',
      'Ethiopie and Juliana and gala-diner and menu', 'Ivoorkust and Abidjan and gala-diner and menu', 'Egypte and Juliana and diner and menu',
      'Mandela and Paleis and staatsbanket and menu', 'Tunesie and Juliana and diner and menu', 'tegendiner and menu and wijnen',
      'Mubarak and Paleis and diner and menu', 'Kaunda and Paleis and diner', 'Mobutu and Paleis and diner', 'Hassan and Paleis and galadiner and Marokko']
KW1 = re.compile(r'(?i)\bmenu\b'); KW2 = re.compile(r'(?i)wijn|champagne|chambertin|bordeaux|riesling|chateau|château')
seen = set()
for q in QS:
    try: t = get(BASE % 10 + urllib.parse.quote(q))
    except Exception as e: log('ERR', q, e); time.sleep(30); continue
    log('##', q, re.findall(r'<srw:numberOfRecords>(\d+)', t)); time.sleep(6)
    for r in re.findall(r'<srw:record>(.*?)</srw:record>', t, re.S):
        ti = html.unescape((re.findall(r'<dc:title[^>]*>(.*?)</dc:title>', r, re.S) or [''])[0])
        d = (re.findall(r'<dc:date[^>]*>(.*?)</dc:date>', r) or [''])[0][:10]
        m = re.search(r'urn=(.*):ocr', (re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>', r) or [''])[0])
        if not m or not ('1945' <= d[:4] <= '1995') or m.group(1) in seen: continue
        urn = m.group(1); seen.add(urn)
        try: x = get('http://resolver.kb.nl/resolve?urn=%s:ocr' % urn)
        except Exception as e: log('  ERR ocr', urn); time.sleep(10); continue
        x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))); time.sleep(4)
        ok = bool(KW1.search(x) and KW2.search(x))
        log('  ', d, ti[:60], urn, len(x), 'MENU' if ok else '')
        if ok: open(os.path.join(OUT, 'delpher_' + re.sub(r'[^A-Za-z0-9]+', '_', urn) + '.txt'), 'w', encoding='utf-8').write(d + ' | ' + ti + ' | ' + q + '\n' + x)
log('finito')
