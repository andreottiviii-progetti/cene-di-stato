# Giro 5 Asia/Pacifico - cerca su Wikimedia Commons (API pubblica) file con "menu" per i paesi del perimetro.
# Fonte: commons.wikimedia.org/w/api.php (ricerca file, namespace 6). Metodo: una richiesta per termine, pausa tra le richieste.
import json, time, urllib.request, urllib.parse, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "dati/esteri/grezzi/giro5_asia/commons.json"
TERMI = ["Fiji", "Tonga", "Samoa", "Papua New Guinea", "Nepal", "Bhutan", "Ceylon", "Sri Lanka", "Pakistan", "Bangladesh",
         "Mongolia", "Cambodia", "Laos", "Burma", "Myanmar", "Timor", "Solomon Islands", "Vanuatu", "Maldives", "Kiribati", "Palau", "North Korea"]
res = {}
for t in TERMI:
    for q in (f'menu banquet {t}', f'menu dinner {t} state'):
        url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "query", "list": "search", "srsearch": q, "srnamespace": 6, "srlimit": 8, "format": "json"})
        req = urllib.request.Request(url, headers={"User-Agent": "ricerca-menu-storici/1.0 (studio privato)"})
        try:
            d = json.load(urllib.request.urlopen(req, timeout=30))
            res[q] = [x["title"] for x in d["query"]["search"]]
        except Exception as e:
            res[q] = f"ERRORE {e}"
        time.sleep(2)
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in res.items():
    print(k, "->", v)
