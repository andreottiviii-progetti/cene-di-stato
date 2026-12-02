# Scarica dalle pagine pubbliche dell'archivio della Casa Bianca di Clinton (robots: crawl-delay 10 s)
# le pagine con "dinner" nel nome per i mesi delle cene di Stato 1993-96. Testo salvato nella cartella data come argomento.
import re, sys, time, urllib.request, html, os
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
mesi = ['1993/11','1994/06','1994/09','1994/10','1995/03','1995/04','1995/07','1995/10','1996/02','1996/06','1993/12','1994/11']
def get(u):
    r = urllib.request.Request(u, headers={'User-Agent': 'research-script'})
    return urllib.request.urlopen(r, timeout=30).read().decode('utf-8', 'replace')
for m in mesi:
    base = 'https://clintonwhitehouse6.archives.gov/%s/' % m
    try:
        idx = get(base)
    except Exception as e:
        print(m, 'ERR', e); time.sleep(10); continue
    time.sleep(10)
    links = sorted(set(l for l in re.findall(r'href=["\']?([^\s"\'>]+\.html)', idx, re.I) if re.search(r'dinner|clintons-host|state-visit|official-visit', l, re.I) and not re.search(r'democrat|governors|prayer|toasts|dnc|fundrais|gala-for|campaign', l, re.I)))
    print(m, links, flush=True)
    for l in links:
        fn = os.path.join(out, l.replace('/', '_'))
        if os.path.exists(fn): continue
        try:
            t = get(l if l.startswith('http') else base + l.split('/')[-1])
        except Exception as e:
            print('ERR', l, e); time.sleep(10); continue
        t = re.sub(r'<style.*?</style>|<script.*?</script>', '', t, flags=re.S)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
        t = re.sub(r'[ \t]+', ' ', t)
        t = re.sub(r'\n\s*\n+', '\n', t)
        open(fn, 'w', encoding='utf-8').write(t)
        time.sleep(10)
print('FINE')
