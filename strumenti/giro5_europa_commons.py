# Giro 5 Europa: cerca su Wikimedia Commons (API aperta) file di menù di banchetti di Stato.
# Uso: python -I giro5_europa_commons.py file_query.txt  (una query per riga, UTF-8)
import sys, json, urllib.request, urllib.parse, time
UA = {"User-Agent": "cene-di-stato-ricerca/1.0 (ricerca storica sui menu; lettura soltanto)"}
def cerca(q, ns=6, lim=15):
    p = {"action": "query", "list": "search", "srsearch": q, "srnamespace": ns, "srlimit": lim, "format": "json"}
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30) as r:
        return json.load(r)["query"]["search"]
sys.stdout.reconfigure(encoding='utf-8')
for q in [l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip()]:
    print("==", q)
    try:
        for x in cerca(q):
            print("  ", x["title"])
    except Exception as e:
        print("  ERR", e)
    time.sleep(2)
