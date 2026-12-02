# Sonda (HEAD, con pause) i PDF digitalizzati della Reagan Library, collezione First Lady Press Office (40-739-7821343)
import urllib.request, sys, time
base = "https://www.reaganlibrary.gov/public/digitallibrary/smof/firstladypressoffice/oa{oa}/40-739-7821343-oa{oa}-{n:03d}-2017.pdf"
def head(u):
    r = urllib.request.Request(u, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (ricerca cene-di-stato)"})
    try:
        x = urllib.request.urlopen(r, timeout=20)
        return x.status, x.headers.get("Content-Length")
    except Exception as e:
        return str(e)[:25], None
a, b = int(sys.argv[1]), int(sys.argv[2])
for oa in range(a, b + 1):
    for n in (1, 2):
        s, l = head(base.format(oa=oa, n=n))
        if s == 200:
            print(oa, n, l, flush=True)
        time.sleep(0.4)
