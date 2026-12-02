"""Copia la pagina scelta (bozze/v3/k2_schedario_mondo.html, costruita da pagina/v3_costruisci.py)
in docs/index.html, la pagina pubblicata su GitHub Pages.
Cambia solo il titolo (toglie "bozza") e aggiunge descrizione e colore del tema.
I numeri della descrizione sono contati sulle schede davvero mostrate (l'elenco MENU dentro la pagina),
così coincidono con l'intestazione: menù italiani, menù degli altri paesi, paesi e vertici.
Uso: python pagina/pubblica.py   (dopo python pagina/v3_costruisci.py)"""
import os, re, json
QUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(QUI)
SRC = os.path.join(BASE, 'bozze', 'v3', 'k2_schedario_mondo.html')
OUT = os.path.join(BASE, 'docs', 'index.html')

html = open(SRC, encoding='utf-8').read()
riga = next(r for r in html.splitlines() if r.startswith('const MENU='))
menu = json.loads(riga[len('const MENU='):].rstrip().rstrip(';'))
it = [m for m in menu if m['paese'] == 'Italia']
est = [m for m in menu if m['paese'] != 'Italia']
paesi = {m['paese'] for m in est if not m.get('org')}
vertici = {m['paese'] for m in est if m.get('org')}
descr = ("Lo schedario delle cene di Stato: %d menù del Quirinale e %d di altri %d paesi e %d vertici internazionali, "
         "con piatti, vini, cantine e annate." % (len(it), len(est), len(paesi), len(vertici)))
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
