# Scarica le 29 pagine dell'indice dei finding aids della Reagan Library e tiene i link di Social Affairs / First Lady / Staff Secretary.
import urllib.request, re, os, time
base = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro4_usa_giappone"
out = os.path.join(base, "reagan_finding_aids.txt")
seen = set()
for p in range(0, 29):
    url = "https://www.reaganlibrary.gov/archives/white-house-inventories" + (f"?page={p}" if p else "")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (ricerca cene-di-stato)"})
    try:
        t = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    except Exception as e:
        print(p, "ERR", e); continue
    for m in re.finditer(r'href="(/research/finding-aids/[^"]+)"', t):
        seen.add(m.group(1))
    time.sleep(1.5)
with open(out, "w", encoding="utf-8") as o:
    for s in sorted(seen): o.write(s + "\n")
print(len(seen))
for s in sorted(seen):
    if re.search(r"social|first-lady|staff-secretary|protocol|gergen|nofziger", s): print(s)
