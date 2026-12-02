#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
esteri_usa.py - scarica le pagine sui menu e i vini delle cene di Stato della Casa Bianca.

FONTE E METODO
- Fonti: comunicati whitehouse.gov e archivi (obama/trump/biden whitehouse.archives.gov),
  biblioteche presidenziali, stampa (Wikipedia per lo scheletro delle date, giornali, riviste del vino).
- Le pagine da scaricare stanno in dati/esteri/grezzi/usa/_coda.txt (un URL per riga, # = commento)
  oppure si passano sulla riga di comando. Il programma:
    * controlla robots.txt di ogni sito e salta cio' che e' vietato (nessun aggiramento);
    * fa una richiesta ogni 4 secondi (10 secondi per trumpwhitehouse.archives.gov, che dichiara
      Crawl-delay 10), User-Agent generico senza nomi ne' email;
    * salva l'HTML grezzo in dati/esteri/grezzi/usa/<nome>.html e il testo ripulito in <nome>.txt;
    * e' riprendibile: una pagina gia' salvata non viene riscaricata (usare --forza per rifarla);
    * non aggira blocchi: su 403/429 registra l'errore in _log.tsv e va avanti.
- Il file dati/esteri/usa.json (uscita) e' costruito da dati/esteri/costruisci_usa.py (moduli usa_p1..p7)
  partendo dalle trascrizioni verificate sulle pagine salvate. I menu scansionati (calligrafia, PDF senza testo)
  sono stati letti a mano sulle immagini; dati/esteri/ocr_usa.py (Tesseract) serve solo come aiuto.
- Non scaricabili per regola: catalog.archives.gov (robots.txt vieta tutto), dove stanno i cartoncini della
  Bush Library (1989-92).

Uso:  python strumenti/esteri_usa.py [URL ...] [--forza]
"""
import sys, os, re, time, hashlib, html, urllib.request, urllib.error, urllib.robotparser
from urllib.parse import urlparse

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARTELLA = os.path.join(BASE, "dati", "esteri", "grezzi", "usa")
CODA = os.path.join(CARTELLA, "_coda.txt")
LOG = os.path.join(CARTELLA, "_log.tsv")
UA = "Mozilla/5.0 (compatible; ricerca-menu-storici/1.0)"
RITARDO = 4.0
RITARDO_HOST = {"trumpwhitehouse.archives.gov": 10.0}

_robots = {}


def nome_file(url):
    p = urlparse(url)
    s = re.sub(r"[^A-Za-z0-9]+", "_", (p.netloc + p.path)).strip("_")[:90]
    h = hashlib.md5(url.encode()).hexdigest()[:6]
    return f"{s}_{h}"


def permesso(url):
    p = urlparse(url)
    host = p.scheme + "://" + p.netloc
    if host not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(host + "/robots.txt", headers={"User-Agent": UA})
            txt = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            if txt.lstrip().lower().startswith("<!doctype") or "<html" in txt[:300].lower():
                rp.parse([])  # nessun robots.txt vero: nessuna restrizione dichiarata
            else:
                rp.parse(txt.splitlines())
        except Exception:
            rp.parse([])
        _robots[host] = rp
    return _robots[host].can_fetch(UA, url)


def testo_pulito(h):
    h = re.sub(r"(?is)<(script|style|noscript|svg|nav|footer|header).*?</\1>", " ", h)
    h = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h\d|tr|td|section|article)>", "\n", h)
    h = re.sub(r"(?s)<[^>]+>", " ", h)
    h = html.unescape(h)
    h = re.sub(r"[ \t\r\f\v ]+", " ", h)
    h = re.sub(r"\n\s*\n+", "\n", h)
    return h.strip()


def scarica(url, forza=False):
    nf = nome_file(url)
    ph = os.path.join(CARTELLA, nf + ".html")
    if os.path.exists(ph) and not forza:
        return False
    if not permesso(url):
        log(url, "VIETATO da robots.txt", nf)
        return True
    host = urlparse(url).netloc
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/pdf"})
        r = urllib.request.urlopen(req, timeout=60)
        data = r.read()
        ct = r.headers.get("Content-Type", "")
        if "pdf" in ct or url.lower().endswith(".pdf"):
            with open(os.path.join(CARTELLA, nf + ".pdf"), "wb") as f:
                f.write(data)
            open(ph, "w").write("PDF salvato come " + nf + ".pdf")
            try:
                from pypdf import PdfReader
                rd = PdfReader(os.path.join(CARTELLA, nf + ".pdf"))
                tp = chr(10).join((pg.extract_text() or "") for pg in rd.pages)
                with open(os.path.join(CARTELLA, nf + ".txt"), "w", encoding="utf-8") as f:
                    f.write(url + chr(10) + chr(10) + tp)
            except Exception as e:
                log(url, "pdf senza testo: " + str(e)[:60], nf)
            log(url, "OK pdf", nf)
        else:
            t = data.decode("utf-8", "replace")
            with open(ph, "w", encoding="utf-8") as f:
                f.write(t)
            with open(os.path.join(CARTELLA, nf + ".txt"), "w", encoding="utf-8") as f:
                f.write(url + "\n\n" + testo_pulito(t))
            log(url, "OK %d" % len(t), nf)
    except urllib.error.HTTPError as e:
        log(url, "HTTP %d" % e.code, nf)
    except Exception as e:
        log(url, "ERRORE " + str(e)[:80], nf)
    time.sleep(RITARDO_HOST.get(host, RITARDO))
    return True


def log(url, esito, nf):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}\t{esito}\t{nf}\t{url}\n")
    print(esito, url)


def main():
    os.makedirs(CARTELLA, exist_ok=True)
    args = sys.argv[1:]
    forza = "--forza" in args
    urls = [a for a in args if a.startswith("http")]
    if not urls and os.path.exists(CODA):
        for riga in open(CODA, encoding="utf-8"):
            riga = riga.split("#")[0].strip()
            if riga.startswith("http"):
                urls.append(riga)
    for u in dict.fromkeys(urls):
        scarica(u, forza)


if __name__ == "__main__":
    main()
