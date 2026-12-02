# Norvegia: ricerca nei giornali digitalizzati della Biblioteca nazionale (api.nb.no, API pubblica; solo accessAllowedFrom=EVERYWHERE).
# Uso: python -I giro4_europa_storica_nb.py "query" anno_da anno_a out.json [max_pagine_testo]
# Per ogni numero trovato legge i frammenti, scarica l'ALTO delle sole pagine con il frammento e salva il testo. 1 richiesta ogni ~1 s.
import sys,json,re,time,urllib.request,urllib.parse
H={'User-Agent':'research-script'}
def get(u):
    time.sleep(1)
    return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=40).read()
q,a,b,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
maxp=int(sys.argv[5]) if len(sys.argv)>5 else 40
res=json.load(open(out,encoding='utf-8')) if __import__('os').path.exists(out) else {}
for year in range(a,b+1):
    u="https://api.nb.no/catalog/v1/items?q=%s&searchType=FULL_TEXT_SEARCH&size=50&filter=mediatype:aviser&filter=year:%d"%(urllib.parse.quote(q),year)
    try: d=json.loads(get(u))
    except Exception as e: print(year,'ERR',e); continue
    print(year,'totale',d['page']['totalElements'],flush=True)
    n=0
    for it in d.get('_embedded',{}).get('items',[]):
        iid=it['id']; m=it['metadata']; dt=(m.get('originInfo') or {}).get('issued'); ti=m.get('title')
        if it['accessInfo'].get('accessAllowedFrom')!='EVERYWHERE': continue
        if iid in res: continue
        try:
            cf=json.loads(get("https://api.nb.no/catalog/v1/items/%s/contentfragments?q=%s&searchType=FULL_TEXT_SEARCH"%(iid,urllib.parse.quote(q))))
        except Exception as e: continue
        pages=[]
        for f in cf.get('contentFragments',[]):
            if f['pageid'] not in pages: pages.append(f['pageid'])
        txt={}
        for p in pages[:3]:
            try: x=get("https://api.nb.no/catalog/v1/metadata/%s/altos/%s"%(iid,p)).decode('utf-8','replace')
            except Exception as e: continue
            txt[p]=' '.join(re.findall(r'CONTENT="([^"]*)"',x))
        res[iid]={'d':dt,'ti':ti,'pages':txt}
        json.dump(res,open(out,'w',encoding='utf-8'),ensure_ascii=False)
        n+=1
        if n>=maxp: break
print('fatto',len(res))
