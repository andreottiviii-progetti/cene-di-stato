# Delpher SRU: serie di query in sequenza (una sola richiesta alla volta, 4 s di pausa, si ferma dopo 3 errori 429 di fila).
# Uso: python -I giro4_europa_storica_delpher_serie.py out.json   (finestre di 3 anni, 1953-1995)
import sys,re,urllib.request,urllib.parse,html,time,json,os
out=sys.argv[1]
QS=['galadiner and menu and wijnen','staatsbanket and menu and champagne','diner and menu and Chateau and koningin','staatsbezoek and diner and champagne and menu','galadiner and Buckingham','galadiner and Bonn and menu','galadiner and Madrid and menu']
seen=json.load(open(out,encoding='utf-8')) if os.path.exists(out) else {}
err=0
for q in QS:
    for y in range(1953,1996,3):
        u="https://jsru.kb.nl/sru/sru?version=1.2&operation=searchRetrieve&x-collection=DDD_artikel&recordSchema=dc&maximumRecords=50&startRecord=1&query=%s"%urllib.parse.quote('%s and date >= "%d-01-01" and date <= "%d-12-31"'%(q,y,y+2))
        try:
            t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script'}),timeout=40).read().decode('utf-8','replace'); err=0
        except Exception as e:
            print(q,y,'ERR',e,flush=True); err+=1
            if err>=3: print('stop'); json.dump(seen,open(out,'w',encoding='utf-8')); sys.exit()
            time.sleep(30); continue
        for r in re.findall(r'<srw:record>(.*?)</srw:record>',t,re.S):
            ti=(re.findall(r'<dc:title[^>]*>(.*?)</dc:title>',r,re.S) or [''])[0]; d=(re.findall(r'<dc:date[^>]*>(.*?)</dc:date>',r) or [''])[0][:10]; i=(re.findall(r'<dc:identifier[^>]*>(.*?)</dc:identifier>',r) or [''])[0]
            m=re.search(r'urn=(.*):ocr',i)
            if m and m.group(1) not in seen: seen[m.group(1)]=[d,html.unescape(ti),q]
        print(q,y,len(seen),flush=True)
        json.dump(seen,open(out,'w',encoding='utf-8'))
        time.sleep(4)
