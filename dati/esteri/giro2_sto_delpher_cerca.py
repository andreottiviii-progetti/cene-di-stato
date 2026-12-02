# Cerca su Delpher (API SRU pubblica della Koninklijke Bibliotheek) articoli di giornale su menu di banchetti/galadiner. Uso: python -I giro2_sto_delpher_cerca.py out.json
import sys,re,urllib.request,urllib.parse,html,time,json
qs=['galadiner and menu and Chateau','galadiner and menu and Meursault','galadiner and menu and Montrachet','galadiner and menu and champagne','staatsbanket and menu and champagne','staatsdiner and menu and champagne','galadiner and wijnen and menu and champagne and Bordeaux']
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
