"""Costruisce bozze/v2/g_racconto.html (pagina scelta il 2/12/2026): incorpora menu_tutti.json nel modello g_modello.html.
Ai vini aggiunge tipo, regione e certezza presi da dati/vini_classificazione.json (coppia esatta vino + cantina).
Se un vino non trova la sua voce il programma si ferma con un errore che lo nomina.
Scrive anche docs/index.html, la pagina completa pubblicata su GitHub Pages.
Crea anche la copia di anteprima (con doctype) e le pagine d'appoggio per gli screenshot."""
import json, os, sys
QUI=os.path.dirname(os.path.abspath(__file__))
BASE=os.path.dirname(QUI)
DATI=os.path.join(BASE,'dati','menu_tutti.json')
CLASSI=os.path.join(BASE,'dati','vini_classificazione.json')
OUT_DIR=os.path.join(BASE,'bozze','v2')  # la pagina pubblicata è questa
os.makedirs(OUT_DIR,exist_ok=True)
d=json.load(open(DATI,encoding='utf-8'))

# classificazione: chiave = (vino, cantina), cantina assente = stringa vuota
classi={}
for x in json.load(open(CLASSI,encoding='utf-8'))['vini']:
    k=(x['vino'],x.get('cantina') or '')
    if k in classi: sys.exit('ERRORE: voce doppia nella classificazione: %r'%(k,))
    classi[k]=x
mancano=[];usate=set()
for m in d:
    for v in m.get('vini') or []:
        k=(v['vino'],v.get('cantina') or '')
        x=classi.get(k)
        if x is None:
            mancano.append('%s | %s (menù del %s)'%(k[0],k[1] or 'senza cantina',m['data']));continue
        usate.add(k)
        v['tipo']=x['tipo'];v['regione']=x['regione'];v['certezza']=x['certezza']
if mancano:
    sys.exit('ERRORE: vini senza voce in vini_classificazione.json:\n  '+'\n  '.join(mancano))
inutili=[k for k in classi if k not in usate]
if inutili: print('Attenzione: voci della classificazione mai usate:',inutili)

js=json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('</', '<' + chr(92) + '/')
mod=open(os.path.join(QUI,'g_modello.html'),encoding='utf-8').read()
assert '/*DATI*/' in mod
html=mod.replace('/*DATI*/',js)
open(os.path.join(OUT_DIR,'g_racconto.html'),'w',encoding='utf-8',newline='\n').write(html)
pre='<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
VAI = ('<script>(function(){var m=location.hash.match(/vai=(\\w+)/);if(m)setTimeout(function(){'
       'var e=m[1]==="fondo"?null:document.getElementById(m[1]);document.documentElement.style.scrollBehavior="auto";if(e)e.scrollIntoView();else window.scrollTo(0,1e7);},300);})()</script>')
PROVA = ('<script>(function(){var h=decodeURIComponent(location.hash);function g(k){var m=h.match(new RegExp("[#&]"+k+"=([^&]*)"));return m?m[1]:null;}'
  'var q=g("q"),p=g("pres"),c=g("cant");if(q!==null){document.getElementById("q").value=q;}if(p)document.getElementById("fPres").value=p;if(c)document.getElementById("fCant").value=c;'
  'if(q!==null||p||c)document.getElementById("q").dispatchEvent(new Event("input"));})()</script>')
spia = ('<script>window.onerror=function(m,s,l,c){var f=function(){document.body.insertAdjacentHTML("afterbegin",'
        '"<pre style=\'background:yellow;white-space:pre-wrap;font-size:14px\'>"+m+" riga "+l+":"+c+"</pre>")};'
        'if(document.body)f();else document.addEventListener("DOMContentLoaded",f);};</script>')
open(os.path.join(QUI,'g_anteprima.html'),'w',encoding='utf-8',newline='\n').write(pre+spia+html+PROVA+VAI)
for nome,w,h,hash_ in [('g_appoggio375.html',375,int(sys.argv[1]) if len(sys.argv)>1 else 1800,'#statico'),('g_appoggio375top.html',375,812,'')]:
    open(os.path.join(QUI,nome),'w',encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:#888}}iframe{{border:0;display:block}}</style><iframe src="g_anteprima.html{hash_}" width="{w}" height="{h}"></iframe>')
print('vini abbinati:',len(usate),'peso KB', round(len(html.encode('utf-8'))/1024,1))

# pagina per il web (GitHub Pages): documento HTML completo, testa e corpo separati
DOCS=os.path.join(BASE,'docs'); os.makedirs(DOCS,exist_ok=True)
testa,corpo=html.split('</style>',1)
testa=testa.replace('<title>Racconto delle cene di Stato</title>','<title>Le cene di Stato · i vini del Quirinale</title>').replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
anni=sorted(m['data'][:4] for m in d)
DESCR="I menù di %d pranzi e cene ufficiali del Quirinale, %s-%s: piatti, vini, annate e cantine, dal Diario storico e dalla stampa."%(len(d),anni[0],anni[-1])
righe=['<!DOCTYPE html>','<html lang="it">','<head>','<meta charset="utf-8">',
  '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
  '<meta name="description" content="'+DESCR+'">',
  '<meta property="og:title" content="Le cene di Stato">',
  '<meta property="og:description" content="'+DESCR+'">',
  '<meta name="theme-color" content="#8C1032">',
  testa.strip()+'</style>','</head>','<body>',corpo.strip(),'</body>','</html>','']
web='\n'.join(righe)
open(os.path.join(DOCS,'index.html'),'w',encoding='utf-8',newline='\n').write(web)
print('docs/index.html KB', round(len(web.encode('utf-8'))/1024,1))
