# Scarica con calma (1 richiesta ogni 2 s) alcune pagine di menustory.com in grezzi/giro4_francia_italiani/.
import urllib.request,time,os,sys
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'grezzi','giro4_francia_italiani')
for p in sys.argv[1:]:
    f=os.path.join(d,p)
    if os.path.exists(f): continue
    try: b=urllib.request.urlopen(urllib.request.Request('https://www.menustory.com/'+p,headers={'User-Agent':'research-script'}),timeout=40).read()
    except Exception as e: print(p,'ERR',e); continue
    open(f,'wb').write(b); print(p,len(b)); time.sleep(2)
