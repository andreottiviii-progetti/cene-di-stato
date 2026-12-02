# -*- coding: utf-8 -*-
# Giro 4 Africa. Cerca su Delpher (API SRU pubblica della Koninklijke Bibliotheek) articoli su pranzi/cene di Stato
# con capi africani. Uso: python -I giro4_africa_delpher_cerca.py out.json
# Fonte: https://jsru.kb.nl/sru/sru  (collezione DDD_artikel). Pausa di 2 secondi tra richieste.
import sys, re, urllib.request, urllib.parse, html, time, json
QS = [
 'Tubman and menu and wijnen',
 'Nasser and menu and diner',
 'Nyerere and menu and wijnen',
 'Bourguiba and menu and wijnen',
 'Senghor and menu and wijnen',
 'Houphouet and menu and wijnen',
 'Hassan and Marokko and menu and wijnen',
 'Nkrumah and menu and diner',
 'Kenyatta and menu and diner',
 'Kaunda and menu and diner',
 'Mobutu and menu and diner',
 'Sadat and menu and diner',
 'Mubarak and menu and diner',
 'Obote and menu and diner',
 'Tsiranana and menu and diner',
 'Ahidjo and menu and diner',
 'Boumediene and menu and diner',
 'Mengistu and menu',
 'Selassie and menu and champagne and Addis',
 'Juliana and Addis and diner and menu',
]
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
seen = {}
for q in QS:
    u = "https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=30&startRecord=1&query=" + urllib.parse.quote(q)
    try:
        t = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script'}), timeout=40).read().decode('utf-8', 'replace')
    except Exception as e:
        print('ERR', q, e); continue
    n = re.findall(r'<srw:numberOfRecords>(\d+)', t)
    print('##', q, n)
    for r in re.findall(r'<srw:record>(.*?)</srw:record>', t, re.S):
        ti = (re.findall(r'<dc:title[^>]*>(.*?)</dc:title>', r, re.S) or [''])[0]
        d = (re.findall(r'<dc:date[^>]*>(.*?)</dc:date>', r) or [''])[0][:10]
        i = (re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>', r) or [''])[0]
        m = re.search(r'urn=(.*):ocr', i)
        if m:
            seen[m.group(1)] = (d, html.unescape(ti), q)
            print('  ', d, html.unescape(ti)[:100], m.group(1))
    time.sleep(2)
json.dump(seen, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False)
