# -*- coding: utf-8 -*-
# Giro 4 Africa. Cerca su Wikimedia Commons (API pubblica) file di cartoncini di menù di cene di Stato con Africa.
import sys, json, urllib.request, urllib.parse, time
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
QS = ['menu state banquet Ethiopia', 'menu dîner officiel Maroc roi', 'menu state dinner Nigeria OR Ghana OR Kenya OR Egypt', 'menu diner d\'état Sénégal OR Tunisie OR Algérie OR Egypte', 'menu banquet Hassan II', 'menu state banquet South Africa Mandela', 'menu galadiner Afrika staatsbezoek', 'menu gala dinner Emperor Haile Selassie']
for q in QS:
    u = 'https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srlimit=12&format=json&srsearch=' + urllib.parse.quote(q)
    try: r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script (cene-di-stato)'}), timeout=30).read().decode('utf-8'))
    except Exception as e: print('ERR', q, e); continue
    print('##', q)
    for x in r['query']['search']: print('  ', x['title'])
    time.sleep(2)
