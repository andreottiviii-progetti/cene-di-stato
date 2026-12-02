# -*- coding: utf-8 -*-
"""Cene di Stato e cene ufficiali dell'amministrazione Clinton (1997-2000): dalle pagine archiviate
'State and Official Dinners' dell'Ufficio della First Lady (clintonwhitehouse5.archives.gov).
Le pagine esistono solo dal 1997; le cene 1993-1996 non hanno pagina nell'archivio web."""
import os, re, glob
from usa_lib import D
from usa_vini import Wl

QUI = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(QUI, "grezzi", "usa")
PRES = "Bill Clinton"


def _wines(s):
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("�", "'")
    parts = re.split(r"(?<=\b(?:19|20)\d\d)(?:\s*\([A-Za-z ]+\))?\s+(?=[A-Z])", s)
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        out.append(p)
    return out


def _clean(t):
    t = t.replace("�", "'")
    return re.sub(r"\s+", " ", t)


def costruisci():
    out = []
    visti = set()
    for f in sorted(glob.glob(os.path.join(G, "clintonwhitehouse5_*First_Lady_html_*.txt"))):
        t = open(f, encoding="utf-8").read()
        url = t.split("\n")[0].strip()
        if url in visti:
            continue
        visti.add(url)
        m = re.search(r"html/(\d\d)(\d\d)(\d\d)\.html", url)
        if not m:
            continue
        mm, dd, yy = m.groups()
        data = ("19" if int(yy) > 50 else "20") + yy + "-" + mm + "-" + dd
        T = _clean(t)
        title = re.search(r"The Clintons?'? Honors? (.*?) \(\d+/\d+/\d+\)", T)
        ospite = title.group(1) if title else ""
        ospite = re.split(r", and (?:Mrs|Madame|Her|Nana)\b| and (?:Mrs|Madame)\b", ospite)[0]
        ospite = re.sub(r"^(His|Her|Their) (Excellency|Majesty|Majesties|Royal Highness)\s*", "", ospite)
        occ = "Cena ufficiale (Official Dinner)" if re.search(r"OFFICIAL DINNER MENU", T) else "Cena di Stato"
        mw = re.search(r"\bMENU (.*?) WINES:? (.*?) (?:STATE |OFFICIAL )?(?:DINNER )?ENTERTAINMENT", T, re.I)
        if not mw:
            mw = re.search(r"\bMENU (.*?) WINES:? (.*?) ENTERTAINMENT", T, re.I)
        if not mw:
            continue
        menu, wines = mw.group(1), mw.group(2)
        menu = re.sub(r"^[A-Za-z]+ \d{1,2}, \d{4}\s*", "", menu)
        menu = re.sub(r"^MENU\s+", "", menu)
        if " MENU " in menu:
            menu = menu.split(" MENU ", 1)[1]
        ospite = re.sub(r"^The (Right )?Honorable (Professor )?", "", ospite)
        if "President of the Republic of Hungary" in ospite:
            ospite = "Arpad Goncz, President of the Republic of Hungary"
        piatti = []
        if " DESSERT " in menu:
            a, b = menu.split(" DESSERT ", 1)
            piatti = [a.strip(), "DESSERT: " + b.strip()]
        else:
            piatti = [menu.strip()]
        vini = [Wl(w) for w in _wines(wines)]
        nota = ("Pagina ufficiale archiviata dell'Ufficio della First Lady. Il menu e' trascritto in blocco (la pagina web "
                "mescola le colonne: antipasto/zuppa/carne/insalata, poi dolce). Regione dedotta dalla cantina, tranne dove scritta.")
        if "Italy" in ospite or "Italia" in ospite:
            nota = "CENA PER OSPITI ITALIANI. " + nota
        out.append(D(data, PRES, ospite, occ, "Casa Bianca", piatti, vini, [url], "ufficiale", "alta", nota))
    return sorted(out, key=lambda d: d["data"])


LIST = costruisci()
