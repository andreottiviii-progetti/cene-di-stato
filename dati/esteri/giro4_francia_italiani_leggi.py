# Stampa il testo OCR completo di articoli Delpher (resolver.kb.nl). Uso: python -I -X utf8 giro4_francia_italiani_leggi.py urn...
import sys,re,urllib.request,html,time
for urn in sys.argv[1:]:
    u='http://resolver.kb.nl/resolve?urn=%s:ocr'%urn
    try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=30).read().decode('utf-8','replace')
    except Exception as e: print(urn,'ERR',e); continue
    t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
    print('=====',urn,len(t)); print(t[:6000]); time.sleep(1.5)
