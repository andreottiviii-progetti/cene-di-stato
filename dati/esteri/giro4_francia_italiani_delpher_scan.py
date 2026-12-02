# Cerca su Delpher e scarica il testo OCR dei risultati che contengono parole da menu/vini.
# Uso: python -I -X utf8 giro4_francia_italiani_delpher_scan.py out.json "query1" "query2" ...
import sys,re,urllib.request,urllib.parse,html,time,json
out={}
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=40).read().decode('utf-8','replace')
for q in sys.argv[2:]:
    u="https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=30&startRecord=1&query=%s"%urllib.parse.quote(q)
    try: t=get(u)
    except Exception as e: print('ERR',q,e); continue
    print(q,'->',re.findall(r'numberOfRecords>(\d+)<',t))
    for r in re.findall(r'<srw:record>(.*?)</srw:record>',t,re.S):
        ti=(re.findall(r'<dc:title[^>]*>(.*?)</dc:title>',r,re.S) or [''])[0]; d=(re.findall(r'<dc:date[^>]*>(.*?)</dc:date>',r) or [''])[0][:10]; i=(re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>',r) or [''])[0]
        m=re.search(r'urn=(.*):ocr',i)
        if not m or m.group(1) in out or d<'1946': continue
        time.sleep(3)
        try: o=get('http://resolver.kb.nl/resolve?urn=%s:ocr'%m.group(1))
        except Exception: continue
        o=html.unescape(re.sub(r'<[^>]+>',' ',o)); o=re.sub(r'\s+',' ',o)
        wine=len(re.findall(r'(?i)wijn|champagne|bordeaux|chateau|château|menu|Chianti|Frascati|spumante|Barolo|Orvieto',o))
        out[m.group(1)]={'d':d,'ti':html.unescape(ti),'wine':wine,'t':o,'q':q}
    time.sleep(10)
json.dump(out,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False)
for k,v in sorted(out.items(),key=lambda x:x[1]['d']): print(v['d'],v['wine'],v['ti'][:70],k)
