# Giro 5 Europa: ANNO, cerca e stampa titoli + frammenti di testo (primi N documenti per query).
# Uso: python -I giro5_europa_anno_snip.py file_query.txt [n_documenti]  - pausa 4 s tra richieste.
import sys, re, html, time, json
sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import giro5_europa_anno as a
sys.stdout.reconfigure(encoding="utf-8")
N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
def pulisci(t):
    t = re.sub(r"<[^>]+>", "", t.replace("<br/>", " "))
    return html.unescape(t).replace("\u00ad", "")
for q in [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]:
    print("==", q)
    try:
        d = a.cerca(q)
    except Exception as e:
        print("  ERR", e); time.sleep(4); continue
    print("  totale", d.get("totalHits"))
    for doc in d.get("documents", [])[:N]:
        print(" -", doc["displayTitle"], "|", doc["docId"], "| hit", doc.get("totalHitsInDoc"))
        time.sleep(3)
        try:
            s = a.snippet(doc["docId"], q)
        except Exception as e:
            print("    ERR snippet", e); continue
        k = 0
        for pg in s.get("snippetPages", []):
            for sn in pg.get("snippets", []):
                print("    p%s: %s" % (pg["page"], pulisci(sn["text"])[:260]))
                k += 1
                if k >= 3: break
            if k >= 3: break
    time.sleep(4)
