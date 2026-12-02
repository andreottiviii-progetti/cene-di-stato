"""Copia la pagina scelta (bozze/v3/k2_schedario_mondo.html, costruita da pagina/v3_costruisci.py)
in docs/index.html, la pagina pubblicata su GitHub Pages.
Cambia solo il titolo (toglie "bozza") e aggiunge descrizione e colore del tema.
Uso: python pagina/pubblica.py   (dopo python pagina/v3_costruisci.py)"""
import os, re, json
QUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(QUI)
SRC = os.path.join(BASE, 'bozze', 'v3', 'k2_schedario_mondo.html')
OUT = os.path.join(BASE, 'docs', 'index.html')

html = open(SRC, encoding='utf-8').read()
it = json.load(open(os.path.join(BASE, 'dati', 'menu_tutti.json'), encoding='utf-8'))
est = json.load(open(os.path.join(BASE, 'dati', 'esteri_tutti.json'), encoding='utf-8'))
paesi = {m.get('paese') for m in est if m.get('paese')}
descr = ("Lo schedario delle cene di Stato: %d menù del Quirinale e %d di altri %d paesi, "
         "con piatti, vini, cantine e annate." % (len(it), len(est), len(paesi)))
nuovo, n = re.subn(r'<title>.*?</title>',
                   '<title>Le cene di Stato · lo schedario</title>\n'
                   '<meta name="description" content="%s">\n'
                   '<meta property="og:title" content="Le cene di Stato">\n'
                   '<meta property="og:description" content="%s">\n'
                   '<meta name="theme-color" content="#1f3cff">' % (descr, descr), html, count=1)
assert n == 1, 'titolo non trovato'
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8', newline='\n').write(nuovo)
print('docs/index.html KB', round(len(nuovo.encode('utf-8')) / 1024, 1))
print(descr)
