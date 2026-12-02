# Giro 5 Europa: scarica da ANNO la zona di pagina attorno a un frammento trovato, per leggerla a occhio.
# Uso: python -I giro5_europa_anno_img.py DOCID "query" pagina cartella_uscita [parola_del_frammento]
# Il frammento (con indirizzo IIIF firmato) viene dalla ricerca pubblica; si ritaglia una fascia piu' alta.
import sys, re, json, urllib.request, urllib.parse, time, os
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import giro5_europa_anno as a
sys.stdout.reconfigure(encoding="utf-8")
doc, q, pag, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
key = sys.argv[5] if len(sys.argv) > 5 else None
UP = int(sys.argv[6]) if len(sys.argv) > 6 else 700
DOWN = int(sys.argv[7]) if len(sys.argv) > 7 else 2200
os.makedirs(out, exist_ok=True)
s = a.snippet(doc, q)
cand = [sn for pg in s["snippetPages"] if pg["page"] == pag for sn in pg["snippets"]]
if key:
    cand = [c for c in cand if key.lower() in c["text"].lower()] or cand
for i, c in enumerate(cand[:2]):
    u = c["imageURL"]
    m = re.search(r"iiif=(/[^/]+/[^/]+)/(\d+),(\d+),(\d+),(\d+)/", u)
    base, x, y, w, h = m.group(1), *map(int, m.groups()[1:])
    W, H = c["imageWidth"], c["imageHeight"]
    # fascia larga: tutta la larghezza, 1400 px sopra e 2200 sotto
    y0 = max(0, y - UP); y1 = min(H, y + h + DOWN)
    new = u.replace("%d,%d,%d,%d/" % (x, y, w, h), "0,%d,%d,%d/" % (y0, W, y1 - y0)).replace("/334,/", "/%d,/" % 1600)
    new = re.sub(r"/\d+,/0/default", "/1600,/0/default", new)
    print(new[:200])
    req = urllib.request.Request(new, headers={"User-Agent": a.UA["User-Agent"], "Accept": "image/jpeg,image/*"})
    data = urllib.request.urlopen(req, timeout=60).read()
    fn = os.path.join(out, "%s_p%d_%d.jpg" % (doc, pag, i))
    open(fn, "wb").write(data)
    print("salvato", fn, len(data))
    time.sleep(3)
