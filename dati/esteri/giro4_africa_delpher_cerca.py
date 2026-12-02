# -*- coding: utf-8 -*-
# Giro 4 Africa. Cerca su Delpher (API SRU pubblica della Koninklijke Bibliotheek) articoli su pranzi/cene di Stato
# con capi africani. Uso: python -I giro4_africa_delpher_cerca.py out.json
# Fonte: https://jsru.kb.nl/sru/sru  (collezione DDD_artikel). Pausa di 2 secondi tra richieste.
import sys, re, urllib.request, urllib.parse, html, time, json
QS = [
 'staatsbezoek and Marokko and galadiner',
 'Hassan and Marokko and galadiner and menu',
 'Senghor and galadiner',
 'Houphouet and galadiner',
 'Kenyatta and galadiner',
 'Mobutu and galadiner',
 'Bourguiba and galadiner',
 'Kaunda and galadiner and menu',
 'Mubarak and galadiner and menu',
 'Sadat and galadiner and menu',
 'Mandela and galadiner and menu',
 'Mbeki and staatsbanket',
 'Zuid-Afrika and staatsbanket and menu',
 'Nigeria and staatsbezoek and galadiner',
 'Ghana and staatsbezoek and galadiner',
 'Kenia and staatsbezoek and galadiner',
 'Egypte and staatsbezoek and galadiner',
 'Tunesie and staatsbezoek and galadiner',
]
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
