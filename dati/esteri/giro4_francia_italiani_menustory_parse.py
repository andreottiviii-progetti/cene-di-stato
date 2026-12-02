# Legge i blocchi di menustory (grezzi/giro4_francia_italiani/blocchi.json) e produce i candidati strutturati
# (giro4_francia_italiani_menustory_cand.json) per le date NON ancora in copertura. Uso: python -I -X utf8 ...parse.py
import json,re,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import giro4_francia_italiani_vini_lib as V
base=os.path.dirname(os.path.abspath(__file__))
D=os.path.join(base,'grezzi','giro4_francia_italiani')
cov=set(re.findall(r'^\s+(\d{4}-\d\d-\d\d)',open(os.path.join(base,'giro4_copertura.txt'),encoding='utf-8').read().split('## Stati Uniti')[0],re.M))
B=json.load(open(os.path.join(D,'blocchi.json'),encoding='utf-8'))
DIM=re.compile(r'^\s*\d+([,.]\d+)?\s*(cm)?\s*(x|X)\s*\d+([,.]\d+)?\s*(cm)?|^\s*\d+([,.]\d+)?\s*cm\b')
PRES={'general-de-gaulle':'Charles de Gaulle','president-georges-pompidou':'Georges Pompidou','president-valery-giscard-destaing':"Valéry Giscard d'Estaing",'president-francois-mitterrand':'François Mitterrand','president-jacques-chirac':'Jacques Chirac','president-nicolas-sarkozy':'Nicolas Sarkozy','president-francois-hollande':'François Hollande','president-emmanuel_macron':'Emmanuel Macron','president-rene-coty':'René Coty','president-vincent-auriol':'Vincent Auriol'}
EXCL=re.compile(r"(?i)Chasse|Gouvernement Château|S[ée]minaire|Assembl[ée]e|Pr[ée]fecture|H[ôo]tel de Ville|Lassay|Matignon|S[ée]nat|Luxembourg Palais|restaurant|Consulat|Country Club|Lorient|Tarbes|Mulhouse|Colmar|Municipalit|Mutualit|Plaza|Rouen|Coll[èe]ge|intime|Acad[ée]mie culinaire|Intérieur|Défense|Bercy|Bourvallais|Rothelin|Brienne|Garde des Sceaux|Syndicat|Zone Franc|Journées Parlementaires|Union Interalli|Dunkerque|Antibes|Cannes|Réunion du Gouvernement|collaborateurs|Canada.*Ottawa|groupe d.amiti|Comité Républicain")
INCL=re.compile(r"(?i)[EÉ]lys|Versailles|Fontainebleau|Chambord|Rambouillet|Affaires [EÉ]trang|Quai d.Orsay|Relations Ext|Trianon|Orangerie|Opéra|Louvre|Invalides|Panthéon|Grand Palais|Ministère des Affaires|Domaine")
WINE=re.compile(r"(?i)(?:19|20)\d\d\s*$|champagne|château|chateau|dom p[ée]rignon|cuv[ée]e|^\s*\(|\bvin\b")
def parse(b):
    L=[x for x in b['testo'].split('\n') if x.strip()]
    di=None
    for i,x in enumerate(L[:14]):
        if DIM.match(x): di=i;break
    if di is None:
        HX=re.compile(r"(?i)offert|honneur|Pr[ée]sident|Premier|Ministre|Excellence|^Son |Monsieur|Madame|Palais|H[ôo]tel|Ch[aâ]teau|Minist[èe]re|[EÉ]lys|^D[îi]ner|^D[ée]jeuner|Marly|Cercle|invitation|^par$|^à$|^et$|^de$|^en l|Roi|Altesse|collaborateurs|Journ[ée]e|Pavillon|^menu|Sa Majest|Chef|Ambassadeur|^Mme|^M\.|^Madrilène$|Fabius|Kouchner|Védrine|Fillon|Raffarin|Sarkosy|Sarkozy|^[A-Z][A-Za-z\.]+ [A-Z][A-Za-z]+$")
        k=0
        while k<len(L) and k<9 and HX.search(L[k]) and not re.search(r"(?i)sauce|rôti|glac|farci|salade|fromage",L[k]): k+=1
        if k==0: return None
        di=k-1
        L.insert(k,'0 cm x 0 cm')
        di=k
    head=' '.join(L[:di])
    body=[]
    for x in L[di+1:]:
        x=x.strip()
        if len(x)>95 or (x.endswith('.') and len(x.split())>7) or x.endswith(':') and len(x.split())>1 and len(body)>=3 and False: break
        if len(body)==0 and re.match(r"(?i)^(menu offert|par la pr[ée]sidence|\(service|par m\.|illustr|photo|livret|menu|ouvrant|ferm[ée]|\d+[,.]?\d* ?(x|cm))",x): continue
        if re.match(r"(?i)^(le \d|en ont|ils en ont|dans l|demain|sur l|menu offert|illustr|photo|http|www|source|le monde|\(?source)",x): break
        body.append(x)
    DISH=re.compile(r"(?i)^(au |aux |à la |a la |sauce |et |de |d'|en |avec |façon |facon )|sauce|braisé|brais[ée]|rôti|poché|farci|flamb|(?<![a-z])au champagne|glac[ée]e? |gratin|mousse|coulis|bouquet|salade|fromage")
    BRAND=re.compile(r"(?i)champagne|dom p[ée]rignon|krug|bollinger|mumm|taittinger|mo[ëe]t|roederer|pol roger|veuve|laurent[- ]perrier|heidsieck|pommery|lanson|ruinart|perrier[- ]jou[ëe]t|gosset|philipponnat|drappier|billecart|deutz|duval-leroy|salon")
    def lw(x):
        if re.search(r"(?i)r[ée]alis[ée] par|tient [àa] remercier|partenaires|programme officiel|^(chef|cheffe)(?<![a-z])|^avec ",x): return None
        if x.startswith('('): return 'par'
        if re.search(r"(19|20)\d\d",x) and not DISH.search(x): return 'w'
        if re.match(r"(?i)(château|chateau|clos |domaine |vin |champagne|jus de|eau )",x) and not DISH.search(x): return 'w'
        if BRAND.search(x) and not DISH.search(x) and len(x)<60: return 'w'
        return None
    dishes=[];wines=[];mode='d'
    for x in body:
        if re.search(r"(?i)r[ée]alis[ée] par|tient [àa] remercier|partenaires|programme officiel",x) and mode=='d' : continue
        k=lw(x)
        if mode=='d':
            if k=='w': mode='w'; wines.append([x,''])
            elif k is None: dishes.append(x)
        else:
            if k=='w': wines.append([x,''])
            elif k=='par' and wines: wines[-1][1]=x.strip('()')
            else: break
    return head,dishes,wines
out=[]
for i,b in enumerate(B):
    if b['data'] in cov: continue
    p=parse(b)
    if not p: continue
    head,dishes,wines=p
    if EXCL.search(head) and i not in (348,193): continue
    if False and not INCL.search(head) and not re.search(r"(?i)offert par (Monsieur|M\.) (le Pr[ée]sident|[A-Z\w]+ [A-Z]\w+) .*Pr[ée]sident de la R[ée]publique|Pr[ée]sident de la R[ée]publique",head): continue
    if not dishes and not wines: continue
    out.append({'i':i,'pres':PRES.get(re.sub(r'^.*?_(?=general|president)','',b['pres']),b['pres']),'pres_k':b['pres'],'data':b['data'],'head':head,'dishes':dishes,'wines':wines})
json.dump(out,open(os.path.join(D,'menustory_cand.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out))
for c in out: print(c['i'],c['data'],c['pres'][:9],'|',re.sub(r'\s+',' ',c['head'])[:110],'| P',len(c['dishes']),'V',len(c['wines']))
