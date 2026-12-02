# Costruisce giro4_francia_italiani.json da dati1 (a mano), dati2 (menustory) e dati3.. se esistono. Uso: python -I -X utf8 giro4_francia_italiani_build.py
import json,os,sys,importlib
base=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,base)
voci=[]
for nome,attr in [('giro4_francia_italiani_dati1','MANUALI'),('giro4_francia_italiani_dati3','MANUALI3'),('giro4_francia_italiani_dati2','MENUSTORY')]:
    try: m=importlib.import_module(nome)
    except ImportError: continue
    voci+=getattr(m,attr,[])
CAMPI=["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note"]
CV=["vino","cantina","annata","tipo","paese_vino","regione_vino"]
prob=[]
for i,x in enumerate(voci):
    for c in CAMPI:
        if c not in x: prob.append((i,'manca',c))
    for v in x.get('vini',[]):
        for c in CV:
            if c not in v: prob.append((i,'vino senza',c))
    if not x.get('note','').rstrip().endswith(('[aperta]','[sintesi]')): prob.append((i,'nota senza [aperta]/[sintesi]',x['data']))
voci.sort(key=lambda x:(x['paese'],x['data']))
json.dump(voci,open(os.path.join(base,'giro4_francia_italiani.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(voci),'voci; problemi:',prob[:10])
