# Scarica il testo OCR (resolver.kb.nl) di articoli Delpher scelti. Uso: python -I giro4_europa_storica_delpher_testi.py out.json urn1 urn2 ...  (1 richiesta/s)
import sys,json,re,html,time,urllib.request,os
out=sys.argv[1]; res=json.load(open(out,encoding='utf-8')) if os.path.exists(out) else {}
for urn in sys.argv[2:]:
    if urn in res: continue
    try: t=urllib.request.urlopen(urllib.request.Request('http://resolver.kb.nl/resolve?urn=%s:ocr'%urn,headers={'User-Agent':'research-script'}),timeout=30).read().decode('utf-8','replace')
    except Exception as e: print(urn,'ERR',e); continue
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    res[urn]=t; json.dump(res,open(out,'w',encoding='utf-8'),ensure_ascii=False); time.sleep(1)
print(len(res))
