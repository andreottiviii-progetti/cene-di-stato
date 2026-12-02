# Sonda con richieste HEAD i PDF digitalizzati della Reagan Library (Social Affairs, collezione 40-528-7890430)
import urllib.request, sys, time
base = "https://www.reaganlibrary.gov/public/digitallibrary/smof/socialaffairs/socialaffairsrecords/oa{oa}/40-528-7890430-OA{oa}-{n:03d}-{y}.pdf"
def head(u):
    r = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (ricerca cene-di-stato)"})
    try:
        x = urllib.request.urlopen(r, timeout=20)
        return x.status, x.headers.get("Content-Length")
    except Exception as e:
        return str(e)[:30], None
oas = [int(a) for a in sys.argv[1].split(",")]
for oa in oas:
    for n in range(1, 4):
        for y in (2018, 2017, 2019):
            s, l = head(base.format(oa=oa, n=n, y=y))
            if s == 200:
                print(oa, n, y, l); break
