# Controlla giro4_europa_storica.json: campi, tipi, tabella paese x decennio. Uso: python -I -X utf8 giro4_europa_storica_valida.py
import json, collections
CAMPI=["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note"]
CV=["vino","cantina","annata","tipo","paese_vino","regione_vino"]
TIPI={"rosso","bianco","rosato","spumante","dolce","fortificato","altro","analcolico"}
d=json.load(open('giro4_europa_storica.json',encoding='utf-8'))
pr=[]
tab=collections.defaultdict(lambda:[0,0,0,0])
for i,x in enumerate(d):
    for c in CAMPI:
        if c not in x: pr.append((i,'manca',c))
    for v in x['vini']:
        for c in CV:
            if c not in v: pr.append((i,'vino senza',c))
        if v['tipo'] not in TIPI: pr.append((i,'tipo',v['tipo']))
    if not x['piatti'] and not x['vini']: pr.append((i,'vuota',x['data']))
    if not x['note'].rstrip().endswith(('[aperta]','[sintesi]')): pr.append((i,'note senza marcatore',x['data']))
    dec=x['data'][:3]+'0'
    t=tab[(x['paese'],dec)]; t[0]+=1; t[1]+=bool(x['piatti']); t[2]+=bool(x['vini']); t[3]+=any(v.get('annata') for v in x['vini'])
print(len(d),'voci; problemi:',pr)
print('paese | decennio | menu | piatti | vini | annate')
for k in sorted(tab): print(k[0],'|',k[1],'|',*tab[k],sep=' ' if False else ' | ')
