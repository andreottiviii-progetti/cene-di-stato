# Ricerca in ANNO (Biblioteca nazionale austriaca) tramite l'interfaccia di ricerca pubblica usata dal sito stesso.
# Uso: python -I giro3_europa_organismi_anno.py "query1" "query2" ...  (stampa documenti e brani trovati)
import sys, json, re, html, urllib.request, urllib.parse
BASE = 'https://anno.onb.ac.at/anno-suche/rest/search/'
UA = {'User-Agent': 'research-script'}
def get(u):
    return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read().decode('utf-8'))
def clean(t):
    t = re.sub(r'<[^>]+>', ' ', t); t = html.unescape(t); return re.sub(r'\s+', ' ', t)
for q in sys.argv[1:]:
    print('#### QUERY:', q)
    try:
        r = get(BASE + 'simple?' + urllib.parse.urlencode({'query': q, 'from': 0, 'facets': 'true'}))
    except Exception as e:
        print('ERR', e); continue
    print('totale', r.get('totalHits'))
    for d in r.get('documents', [])[:6]:
        print('--', d['displayTitle'], d['docId'], 'hit', d.get('totalHitsInDoc'))
        try:
            s = get(BASE + 'snippet?' + urllib.parse.urlencode({'documentId': d['docId'], 'query': q}))
            for p in s.get('snippetPages', [])[:2]:
                for sn in p['snippets'][:3]:
                    print('   p%s: %s' % (p['page'], clean(sn['text'])[:300]))
        except Exception as e:
            print('   ERR snippet', e)
