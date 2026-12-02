# Legge il testo OCR di articoli di Delpher (Koninklijke Bibliotheek, API pubblica SRU) e stampa i brani con menu/vini.
# Uso: python -I giro2_sto_delpher.py urn1 urn2 ...   (urn come nei record SRU, es. MMRHCE02:163627072:mpeg21:a00049)
import sys, re, urllib.request, html, time
for urn in sys.argv[1:]:
    u = 'http://resolver.kb.nl/resolve?urn=%s:ocr' % urn
    try:
        t = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-script'}), timeout=30).read().decode('utf-8', 'replace')
    except Exception as e:
        print(urn, 'ERR', e); continue
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'\s+', ' ', t)
    print('=====', urn, len(t))
    print(t[:200])
    for m in re.finditer(r'menu|wijn|champagne|Bordeaux|Rijnwijn|Sherry|Port', t):
        pass
    idx = [m.start() for m in re.finditer(r'(?i)menu|wijn|champagne', t)]
    shown = -9999
    for i in idx:
        if i - shown < 700: continue
        shown = i
        print('...', t[max(0, i - 300): i + 600])
    time.sleep(2)
