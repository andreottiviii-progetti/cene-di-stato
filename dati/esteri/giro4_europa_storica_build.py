# Costruisce giro4_europa_storica.json leggendo tutti i file giro4_europa_storica_dati*.py (ognuno definisce LISTA). Rilanciabile.
import json, glob, os
DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DIR, 'giro4_europa_storica.json')

def V(vino, cantina=None, annata=None, tipo='altro', paese='Francia', regione=None):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo, "paese_vino": paese, "regione_vino": regione}

def E(paese, data, ospitante, ospite, occasione, luogo, piatti, vini, fonti, tipo_fonte, aff, note):
    return {"paese": paese, "data": data, "ospitante": ospitante, "ospite": ospite, "occasione": occasione,
            "luogo": luogo, "piatti": piatti, "vini": vini, "fonti": fonti, "tipo_fonte": tipo_fonte,
            "affidabilita": aff, "note": note}

def build():
    out = []
    for f in sorted(glob.glob(os.path.join(DIR, 'giro4_europa_storica_dati*.py'))):
        ns = {'V': V, 'E': E}
        exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), ns)
        out.extend(ns.get('LISTA', []))
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    chk = json.load(open(OUT, encoding='utf-8'))
    print('voci', len(chk), 'con piatti', sum(1 for e in chk if e['piatti']), 'con vini', sum(1 for e in chk if e['vini']),
          'con annate', sum(1 for e in chk if any(v.get('annata') for v in e['vini'])))
    from collections import Counter
    print(Counter(e['paese'] for e in chk))

if __name__ == '__main__':
    build()
