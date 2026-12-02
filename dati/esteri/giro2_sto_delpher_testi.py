# Scarica il testo OCR (resolver.kb.nl, pubblico) degli articoli trovati da giro2_sto_delpher_cerca.py.
# Uso: python -I giro2_sto_delpher_testi.py cands.json out.json   (1 richiesta al secondo)
import json, re, sys, urllib.request, html, time
c = json.load(open(sys.argv[1], encoding='utf-8'))
out = {}
for urn, (d, ti) in sorted(c.items(), key=lambda x: x[1][0]):
    try:
        t = urllib.request.urlopen(urllib.request.Request('http://resolver.kb.nl/resolve?urn=%s:ocr' % urn, headers={'User-Agent': 'research-script'}), timeout=30).read().decode('utf-8', 'replace')
    except Exception:
        continue
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'\s+', ' ', t)
    out[urn] = {'d': d, 'ti': ti, 't': t}
    json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
    time.sleep(1)
print(len(out))
