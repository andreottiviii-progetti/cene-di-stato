# -*- coding: utf-8 -*-
"""Estrae lo scheletro (data, paese, ospite, presidente) dalla pagina Wikipedia salvata
List_of_U.S._State_Dinners -> dati/esteri/grezzi/usa/scheletro_wikipedia.json
Solo date/paesi/ospiti (fatti), nessun menu: Wikipedia non ha i vini."""
import os, re, json, glob
from datetime import datetime
from bs4 import BeautifulSoup

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grezzi", "usa")
f = glob.glob(os.path.join(D, "en_wikipedia_org_wiki_List_of_U_S_State_Dinners_*.html"))[0]
soup = BeautifulSoup(open(f, encoding="utf-8").read(), "lxml")
out = []
for h in soup.find_all(["h2", "h3"]):
    pass
# scorre tutti gli elementi in ordine documentale, ricordando l'ultimo titolo presidente
pres = None
for el in soup.select("div.mw-heading, h2, h3, table.wikitable"):
    if el.name == "table":
        for tr in el.find_all("tr")[1:]:
            tds = [re.sub(r"\[.*?\]|\s+", " ", td.get_text(" ", strip=True)).strip() for td in tr.find_all(["td", "th"])]
            if len(tds) < 3:
                continue
            m = re.search(r"([A-Z][a-z]+ \d{1,2}, \d{4})", tds[0])
            if not m:
                continue
            try:
                d = datetime.strptime(m.group(1), "%B %d, %Y").strftime("%Y-%m-%d")
            except ValueError:
                continue
            out.append({"data": d, "presidente": pres, "paese": tds[1], "ospite": tds[2]})
    else:
        t = el.get_text(" ", strip=True)
        t = re.sub(r"\[.*?\]|edit", "", t).strip()
        if t and len(t) < 60 and not t.lower().startswith(("contents", "see also", "notes", "references")):
            pres = t
json.dump(out, open(os.path.join(D, "scheletro_wikipedia.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out))
for r in out:
    if r["data"] >= "2009":
        print(r["data"], r["presidente"], "|", r["paese"], "|", r["ospite"])
