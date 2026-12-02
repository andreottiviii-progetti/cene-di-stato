# Divide le pagine di menustory (testo) in blocchi per data e li confronta con le date già in copertura (Francia).
# Uso: python -I -X utf8 giro4_francia_italiani_menustory_blocchi.py  -> stampa elenco e salva grezzi/giro4_francia_italiani/blocchi.json
import re,json,glob,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'grezzi','giro4_francia_italiani')
mesi={'janvier':1,'fevrier':2,'février':2,'mars':3,'avril':4,'mai':5,'juin':6,'juillet':7,'aout':8,'août':8,'septembre':9,'octobre':10,'novembre':11,'decembre':12,'décembre':12}
rx=re.compile(r'^\s*(\d{1,2})\s*(?:er)?\s+('+'|'.join(mesi)+r')\s+(\d{4})\s*$',re.I)
cov=set()
for l in open(os.path.join(os.path.dirname(D),'..','giro4_copertura.txt'.replace('..',''))) if False else []: pass
cov=set(re.findall(r'^\s+(\d{4}-\d\d-\d\d)',open(os.path.join(os.path.dirname(os.path.dirname(D)),'giro4_copertura.txt'),encoding='utf-8').read().split('## Stati Uniti')[0],re.M))
out=[]
for f in sorted(glob.glob(os.path.join(D,'a_la_table_du_*.txt'))):
    L=open(f,encoding='utf-8').read().split('\n')
    cur=None
    for ln in L:
        m=rx.match(ln)
        if m:
            cur={'pres':os.path.basename(f)[12:-4],'data':'%04d-%02d-%02d'%(int(m.group(3)),mesi[m.group(2).lower()],int(m.group(1))),'testo':[]}; out.append(cur)
        elif cur is not None: cur['testo'].append(ln.strip())
for b in out: b['testo']='\n'.join(b['testo'])[:3500]
json.dump(out,open(os.path.join(D,'blocchi.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(out),'blocchi; date già in copertura:',sum(1 for b in out if b['data'] in cov))
