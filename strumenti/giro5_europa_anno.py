# Giro 5 Europa: interroga la ricerca testuale pubblica di ANNO (Biblioteca nazionale austriaca).
# Endpoint usato dalla stessa pagina web: /anno-suche/rest/search/simple (non vietato da robots.txt).
# Uso: python -I giro5_europa_anno.py file_query.txt  (una query per riga, UTF-8). Pausa di 4 s tra richieste.
import sys, json, urllib.request, urllib.parse, time
sys.stdout.reconfigure(encoding="utf-8")
UA = {"User-Agent": "cene-di-stato-ricerca/1.0 (ricerca storica sui menu; lettura soltanto)", "Accept": "application/json"}
def cerca(q, da=1):
    p = {"query": q, "from": da, "facets": "false"}
    u = "https://anno.onb.ac.at/anno-suche/rest/search/simple?" + urllib.parse.urlencode(p)
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
        return json.load(r)
if __name__ == "__main__":
    for q in [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]:
        print("==", q)
        try:
            d = cerca(q)
            print(json.dumps(d, ensure_ascii=False)[:3000])
        except Exception as e:
            print("  ERR", e)
        time.sleep(4)

def snippet(doc_id, q):
    p = {"documentId": doc_id, "query": q}
    u = "https://anno.onb.ac.at/anno-suche/rest/search/snippet?" + urllib.parse.urlencode(p)
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
        return json.load(r)
