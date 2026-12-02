"""Unisce i menù degli altri paesi in un file solo: dati/esteri_tutti.json.

Fonte: i sei file di dati/esteri/ (danimarca.json, usa.json, area_sud_uk.json, area_nord.json,
area_francese.json, area_mondo.json), raccolti il 2/12/2026 da siti ufficiali (casa reale danese,
Casa Bianca e biblioteche presidenziali), archivi e stampa. Le note di ogni raccolta sono nei .md accanto.

Metodo: ogni voce viene portata allo stesso schema, senza cambiare i testi:
  id            paese + data + numero d'ordine (stabile se i file non cambiano ordine)
  paese         paese che ospita
  data          "AAAA-MM-GG", oppure "AAAA-MM", "AAAA" o null se la fonte non la dice
  ospitante     da "ospitante" o "presidente_ospitante" (null se manca, es. Danimarca)
  ospite, occasione, luogo, categoria (solo Danimarca), piatti, fonti, tipo_fonte, affidabilita, note
  vini          [{vino, cantina, annata (numero o null), tipo, paese_vino, regione_vino, nota}]
  sigle         le sigle trovate nelle note: "aperta" (pagina letta), "sintesi" (solo riassunto del motore)
  ospite_italiano   true se la cena è per un ospite italiano (nota "CENA PER OSPITI ITALIANI" o ospite italiano)
  vino_italiano     true se almeno un vino ha paese_vino = Italia
  vuota             true se non ci sono né piatti né vini (la voce resta, segnata: spesso è una cena
                    per un ospite italiano di cui non si è trovato il menù)
  da_confermare     true se affidabilita è "bassa" o le note hanno la sigla [sintesi]
  file          file di provenienza
Non scarta nulla. Si può rilanciare quante volte si vuole: riscrive il file da capo.
Uso: python strumenti/unisci_esteri.py
"""
import json, pathlib, re, sys, collections, unicodedata

BASE = pathlib.Path(__file__).resolve().parent.parent
ESTERI = BASE / 'dati' / 'esteri'
OUT = BASE / 'dati' / 'esteri_tutti.json'
FILE = ['danimarca', 'usa', 'area_sud_uk', 'area_nord', 'area_francese', 'area_mondo']
sys.stdout.reconfigure(encoding='utf-8')


def slug(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9]+', '-', ''.join(c for c in s if unicodedata.category(c) != 'Mn')).strip('-')


def pulisci(x):
    """Stringa vuota -> None; il resto resta com'è."""
    if isinstance(x, str):
        x = x.strip()
        return x or None
    return x


def annata(a):
    if isinstance(a, int):
        return a, None
    if isinstance(a, str) and a.strip().isdigit():
        return int(a.strip()), None
    if a in (None, ''):
        return None, None
    return None, 'annata scritta nella fonte: %s' % a   # non numerica: resta nella nota


def vino(v):
    an, extra = annata(v.get('annata'))
    nota = pulisci(v.get('nota'))
    if extra:
        nota = (nota + '; ' if nota else '') + extra
    return {'vino': pulisci(v.get('vino')), 'cantina': pulisci(v.get('cantina')), 'annata': an,
            'tipo': pulisci(v.get('tipo')) or 'non_noto', 'paese_vino': pulisci(v.get('paese_vino')),
            'regione_vino': pulisci(v.get('regione_vino')), 'nota': nota}


def main():
    tutte, conta_id = [], collections.Counter()
    for nome in FILE:
        for m in json.load(open(ESTERI / (nome + '.json'), encoding='utf-8')):
            note = m.get('note') or ''
            ospite = pulisci(m.get('ospite'))
            data = pulisci(m.get('data'))
            if data and not re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?', data):
                sys.exit('ERRORE: data in formato non previsto: %r (%s)' % (data, nome))
            vini = [vino(v) for v in m.get('vini') or []]
            piatti = [p.strip() for p in m.get('piatti') or [] if p and p.strip()]
            sigle = sorted(set(re.findall(r'\[(aperta|sintesi)\]', note)))
            base = slug(m['paese']) + '-' + (data or 'senza-data')
            conta_id[base] += 1
            tutte.append({
                'id': base + ('-%d' % conta_id[base] if conta_id[base] > 1 else ''),
                'paese': m['paese'], 'data': data,
                'ospitante': pulisci(m.get('ospitante') or m.get('presidente_ospitante')),
                'ospite': ospite, 'occasione': pulisci(m.get('occasione')), 'luogo': pulisci(m.get('luogo')),
                'categoria': pulisci(m.get('categoria')),
                'piatti': piatti, 'vini': vini, 'fonti': m.get('fonti') or [],
                'tipo_fonte': pulisci(m.get('tipo_fonte')), 'affidabilita': pulisci(m.get('affidabilita')),
                'note': note.strip() or None, 'sigle': sigle,
                'ospite_italiano': 'CENA PER OSPITI ITALIANI' in note or bool(ospite and re.search(r'Ital|Mattarella', ospite)),
                'vino_italiano': any(v['paese_vino'] == 'Italia' for v in vini),
                'vuota': not piatti and not vini,
                'da_confermare': m.get('affidabilita') == 'bassa' or 'sintesi' in sigle,
                'file': nome + '.json',
            })
    # ordine: paese, poi dalla più recente (le voci senza data in fondo)
    tutte.sort(key=lambda m: (m['paese'], m['data'] is None, [-int(x) for x in (m['data'] or '0').split('-')]))
    OUT.write_text(json.dumps(tutte, ensure_ascii=False, indent=1), encoding='utf-8', newline='\n')
    print('scritto', OUT, '-', len(tutte), 'voci,', round(OUT.stat().st_size / 1024), 'KB')
    per = collections.Counter(m['paese'] for m in tutte)
    print('per paese:', ', '.join('%s %d' % x for x in per.most_common()))
    for k in ('vuota', 'da_confermare', 'ospite_italiano', 'vino_italiano'):
        print(k + ':', sum(1 for m in tutte if m[k]))
    print('senza data o con data incompleta:', sum(1 for m in tutte if not m['data'] or len(m['data']) < 10))
    print('ospiti italiani:', '; '.join('%s %s %s' % (m['paese'], m['data'], (m['ospite'] or '')[:28]) for m in tutte if m['ospite_italiano']))


if __name__ == '__main__':
    main()
