# Cerca su Delpher (SRU pubblica della Koninklijke Bibliotheek, collezione DDD_artikel) articoli con menu di banchetti.
# Uso: python -I giro4_europa_storica_delpher_cerca.py "query CQL" anno_da anno_a out.json   (2 s tra richieste)
import sys,re,urllib.request,urllib.parse,html,time,json
q=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); out=sys.argv[4]
seen=json.load(open(out,encoding='utf-8')) if __import__('os').path.exists(out) else {}
for y in range(a,b+1):
    u="https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=50&startRecord=1&query=%s"%urllib.parse.quote('%s and date >= "%d-01-01" and date <= "%d-12-31"'%(q,y,y))
    try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=40).read().decode('utf-8','replace')
    except Exception as e: print(y,'ERR',e); continue
    n=re.findall(r'<srw:numberOfRecords>(\d+)',t)
    cnt=0
    for r in re.findall(r'<srw:record>(.*?)</srw:record>',t,re.S):
        ti=(re.findall(r'<dc:title[^>]*>(.*?)</dc:title>',r,re.S) or [''])[0]; d=(re.findall(r'<dc:date[^>]*>(.*?)</dc:date>',r) or [''])[0][:10]; i=(re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>',r) or [''])[0]
        m=re.search(r'urn=(.*):ocr',i)
        if m: seen[m.group(1)]=(d,html.unescape(ti)); cnt+=1
    print(y,n,cnt)
    time.sleep(2)
json.dump(seen,open(out,'w',encoding='utf-8'))
print(len(seen))
