# Scarica pagine pubbliche (una per una) in grezzi/giro4_usa_giappone/ e ne estrae il testo.
import urllib.request, re, sys, os, html
base = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri\grezzi\giro4_usa_giappone"
def scarica(url, nome):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (ricerca cene-di-stato; lettura)"})
    try:
        t = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
    except Exception as e:
        print(nome, "ERRORE", e); return None
    open(os.path.join(base, nome + ".html"), "w", encoding="utf-8").write(t)
    x = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    m = re.search(r"<article.*?</article>", x, flags=re.S)
    x = m.group(0) if m else x
    x = re.sub(r"<[^>]+>", "\n", x)
    x = html.unescape(re.sub(r"\n\s*\n+", "\n", x))
    open(os.path.join(base, nome + ".txt"), "w", encoding="utf-8").write(x)
    print(nome, len(x))
    return x
if __name__ == "__main__":
    for a in sys.argv[1:]:
        nome, url = a.split("=", 1)
        scarica(url, nome)
