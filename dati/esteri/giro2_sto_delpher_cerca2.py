# Cerca su Delpher (API SRU pubblica della Koninklijke Bibliotheek) articoli di giornale su menu di banchetti/galadiner. Uso: python -I giro2_sto_delpher_cerca.py out.json
import sys,re,urllib.request,urllib.parse,html,time,json
qs=['staatsbezoek and galadiner and champagne and menu','diner and Elysee and menu and Chateau','diner and Buckingham and menu and Chateau','galadiner and Bonn and menu and wijnen','galadiner and Madrid and menu and wijnen','diner and Quirinaal and menu and wijnen','staatsbanket and Parijs and menu and wijnen','galadiner and Rome and menu and champagne']
seen={}
for q in qs:
    for start in (1,41):
        u="https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=40&startRecord=%d&query=%s"%(start,urllib.parse.quote(q))
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=40).read().decode('utf-8','replace')
        except Exception as e: print('ERR',e); continue
        for r in re.findall(r'<srw:record>(.*?)</srw:record>',t,re.S):
            ti=(re.findall(r'<dc:title[^>]*>(.*?)</dc:title>',r,re.S) or [''])[0]; d=(re.findall(r'<dc:date[^>]*>(.*?)</dc:date>',r) or [''])[0][:10]; i=(re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>',r) or [''])[0]
            m=re.search(r'urn=(.*):ocr',i)
            if m and re.search(r'(?i)menu|diner|banket',ti) and d<'1990': seen[m.group(1)]=(d,html.unescape(ti))
        time.sleep(2)
json.dump(seen,open(sys.argv[1],'w',encoding='utf-8'))
print(len(seen))
