# Cerca su Delpher (SRU pubblica della Koninklijke Bibliotheek) articoli con ospite italiano e menu/diner.
# Uso: python -I -X utf8 giro4_francia_italiani_delpher_cerca.py out.json  (1 richiesta ogni 2 secondi)
import sys,re,urllib.request,urllib.parse,html,time,json
nomi=['Gronchi','Einaudi','Segni','Saragat','Leone','Pertini','Cossiga','Scalfaro','Ciampi','Napolitano','Mattarella','Italiaanse president']
seen={}
for n in nomi:
    for extra in ('galadiner','menu and wijnen'):
        q='%s and %s'%(n.lower(),extra) if ' ' not in n else '"%s" and %s'%(n,extra)
        u="https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=30&startRecord=1&query=%s"%urllib.parse.quote(q)
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=40).read().decode('utf-8','replace')
        except Exception as e: print('ERR',q,e); continue
        tot=re.findall(r'numberOfRecords>(\d+)<',t)
        print(q,'->',tot)
        for r in re.findall(r'<srw:record>(.*?)</srw:record>',t,re.S):
            ti=(re.findall(r'<dc:title[^>]*>(.*?)</dc:title>',r,re.S) or [''])[0]; d=(re.findall(r'<dc:date[^>]*>(.*?)</dc:date>',r) or [''])[0][:10]; i=(re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>',r) or [''])[0]
            m=re.search(r'urn=(.*):ocr',i)
            if m: seen[m.group(1)]=(d,html.unescape(ti),n)
        time.sleep(2)
json.dump(seen,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False)
print(len(seen))
for k,v in sorted(seen.items(),key=lambda x:x[1][0]): print(v[0],v[2],v[1][:80],k)
