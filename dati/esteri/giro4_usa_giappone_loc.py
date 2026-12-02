# Interroga l'interfaccia JSON pubblica di loc.gov (Chronicling America, Evening Star) per menu di cene di Stato 1953-1963.
import urllib.request, urllib.parse, json, sys, os, re, time
base = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro4_usa_giappone"
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (ricerca cene-di-stato; lettura)"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
def cerca(q, d1, d2, n=10):
    p = {"q": q, "dates": f"{d1}/{d2}", "fo": "json", "c": n, "fa": "partof:chronicling america"}
    url = "https://www.loc.gov/collections/chronicling-america/?" + urllib.parse.urlencode(p)
    j = json.loads(get(url))
    return j
if __name__ == "__main__":
    q, d1, d2 = sys.argv[1], sys.argv[2], sys.argv[3]
    j = cerca(q, d1, d2)
    print(j.get("pagination", {}).get("total"), "risultati")
    for r in j.get("results", []):
        print(r.get("date"), r.get("title"), r.get("id"))
        print("   ", (r.get("description") or [""])[0][:200] if isinstance(r.get("description"), list) else str(r.get("description"))[:200])
        print("   keys:", list(r.keys())[:25])
        break
