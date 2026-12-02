"""Unisce i menù degli altri paesi in un file solo: dati/esteri_tutti.json.

Fonte: i file di dati/esteri/, raccolti il 2/12/2026 da siti ufficiali (casa reale danese, Casa Bianca
e biblioteche presidenziali), archivi e stampa. Primo giro: danimarca.json, usa.json, area_sud_uk.json,
area_nord.json, area_francese.json, area_mondo.json (note nei .md accanto). Secondo giro: giro2_asia_america.json,
giro2_est.json, giro2_mediterraneo.json, giro2_storici.json (note in giro2_rapporto.md). Terzo giro: i sei
file giro3_*.json (note in giro3_rapporto.md; "paese" può essere anche un organismo: G7, G20, NATO...).
Quarto giro: i sei file giro4_*.json (note in giro4_rapporto.md). Quinto giro: i cinque file giro5_*.json
(note nei .md accanto; hanno in più il campo "appunti", note di lavoro che restano nel file unito e non vanno
mai in pagina).

Completamenti: dati/esteri/completamenti.json contiene i dati in più per voci già presenti, quando un rapporto
li scrive in modo esplicito (vini della cena per Hariri del 1993, piatti e vini della cena per Pertini del 1982,
piatti del banchetto per Santos del 2016). La voce si trova per paese, data e nome dell'ospite; se non si trova
o ce n'è più d'una il programma si ferma. Gli altri completamenti dei rapporti, scritti solo a parole
(Croazia 2013, Svezia 2018, Napolitano all'Eliseo...), NON sono applicati.
Quando la fonte non dice chi era l'ospite ("non indicato dalla fonte": 75 menù dell'archivio dell'Eliseo)
l'ospite diventa null e la voce è segnata con "ospite_non_indicato"; lo stesso testo nel luogo diventa null.

Doppioni: due voci sono la stessa cena se hanno stesso paese, stesso giorno e ospite simile (almeno una
parola lunga in comune) e stanno in file diversi. Vale la voce del file che viene dopo nell'elenco FILE,
tranne dove PREFERITI dice altro (G20 di Rio: valgono le voci di giro3_americhe.json). La voce che non vale
resta nel file unito, segnata con "doppia" = id di quella che vale. Stesso giorno ma ospiti diversi: il
programma lo stampa e le tiene tutte e due. Una voce estera con la stessa data e lo stesso luogo di un menù
italiano (dati/menu_tutti.json) è segnata come doppia di quel menù ("doppia" = "italia-AAAA-MM-GG"): è il caso
della cena di Brindisi del G7 2024, offerta da Mattarella. Stessa data ma luogo diverso: solo un avviso.

Correzioni: giro2_conferme.json contiene l'esito del ricontrollo di 46 voci deboli del primo giro. Ogni
conferma indica file e posizione della voce originale; qui viene applicata così:
  - affidabilita prende il valore di "affidabilita_nuova";
  - "vini_corretti" e "piatti_corretti", se presenti, sostituiscono vini e piatti (lista vuota = tolti);
  - la data della conferma sostituisce quella della voce se è diversa e l'esito non è "non verificabile";
  - le fonti nuove si aggiungono; esito e dettaglio finiscono nei campi "verifica" e "verifica_dettaglio".
Se la conferma non combacia con la voce (paese diverso) il programma si ferma.

Metodo: ogni voce viene portata allo stesso schema, senza cambiare i testi:
  id            paese + data + numero d'ordine (stabile se i file non cambiano ordine)
  paese         paese che ospita
  data          "AAAA-MM-GG", oppure "AAAA-MM", "AAAA" o null se la fonte non la dice
  ospitante     da "ospitante" o "presidente_ospitante" (null se manca, es. Danimarca)
  ospite, occasione, luogo, categoria (solo Danimarca), piatti, fonti, tipo_fonte, affidabilita, note
  vini          [{vino, cantina, annata (numero o null), tipo, paese_vino, regione_vino, nota}]
  sigle         le sigle trovate nelle note: "aperta" (pagina letta), "sintesi" (solo riassunto del motore)
  organismo         true se "paese" non è un paese ma un vertice o un organismo (G7, G20, NATO...)
  ospite_italiano   true se la cena è per un ospite italiano (nota "CENA PER OSPITI ITALIANI" o ospite italiano)
  vino_italiano     true se almeno un vino ha paese_vino = Italia (mai per l'Italia e per gli organismi:
                    il G7 di Puglia si è tenuto in Italia)
  vuota             true se non ci sono né piatti né vini (la voce resta, segnata: spesso è una cena
                    per un ospite italiano di cui non si è trovato il menù)
  da_confermare     true se affidabilita è "bassa", oppure se le note hanno la sigla [sintesi] e la voce
                    non è stata confermata, corretta o integrata dal ricontrollo
  verifica, verifica_dettaglio   esito e testo del ricontrollo del secondo giro (solo voci ricontrollate)
  ospite_non_indicato   true se la fonte non dice chi era l'ospite
  completata    da quale rapporto vengono i dati aggiunti con completamenti.json (solo voci completate)
  appunti       note di lavoro del quinto giro (mai in pagina)
  giro          da 1 a 5
  doppia        id della voce del secondo giro che racconta la stessa cena (la voce resta, ma non va contata)
  file          file di provenienza
Non scarta nulla. Si può rilanciare quante volte si vuole: riscrive il file da capo.
Uso: python strumenti/unisci_esteri.py
"""
import json, pathlib, re, sys, collections, unicodedata

BASE = pathlib.Path(__file__).resolve().parent.parent
ESTERI = BASE / 'dati' / 'esteri'
OUT = BASE / 'dati' / 'esteri_tutti.json'
FILE = ['danimarca', 'usa', 'area_sud_uk', 'area_nord', 'area_francese', 'area_mondo',
        'giro2_asia_america', 'giro2_est', 'giro2_mediterraneo', 'giro2_storici',
        'giro3_africa', 'giro3_medioriente_asiacentrale', 'giro3_asia_oceania', 'giro3_europa_organismi',
        'giro3_americhe', 'giro3_fonti_trasversali',
        'giro4_africa', 'giro4_balcani_est', 'giro4_europa_storica', 'giro4_medioriente', 'giro4_usa_giappone',
        'giro4_francia_italiani',
        'giro5_africa', 'giro5_medioriente', 'giro5_asia_pacifico', 'giro5_americhe', 'giro5_europa']
# tra due doppioni vale il file che viene dopo in FILE, tranne queste coppie (vale il primo dei due)
PREFERITI = [('giro3_americhe', 'giro3_europa_organismi'), ('giro3_americhe', 'giro3_fonti_trasversali')]
TIPI_VINO = {'spumante': 'bollicine', 'champagne': 'bollicine', 'liquoroso': 'fortificato'}   # nomi diversi per lo stesso tipo
TIPI_FONTE = {'collezione/asta': 'asta-collezione'}
ORGANISMI = {'G7', 'G20', 'NATO', 'Unione Europea', 'Comunità politica europea', 'Commonwealth (CHOGM)', 'Mercosur',
             'Vertice iberoamericano', 'Organizzazione di Shanghai per la cooperazione (SCO)'}
ITALIANO = re.compile(r"\bital|mattarella|napolitano|ciampi|vittorio emanuele|emilio colombo|aldo moro", re.I)
PAESI = {'Comunita politica europea': 'Comunità politica europea', 'Cumbre Iberoamericana': 'Vertice iberoamericano',
         'Iugoslavia': 'Jugoslavia'}
NON_DETTO = re.compile(r"^non indicat", re.I)   # "non indicato dalla fonte" al posto di un nome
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
            'tipo': TIPI_VINO.get(pulisci(v.get('tipo')), pulisci(v.get('tipo'))) or 'non_noto', 'paese_vino': pulisci(v.get('paese_vino')),
            'regione_vino': pulisci(v.get('regione_vino')), 'nota': nota}


def applica_conferme(per_file):
    """Applica giro2_conferme.json alle voci originali (in memoria: i file di partenza non si toccano)."""
    conferme = json.load(open(ESTERI / 'giro2_conferme.json', encoding='utf-8'))
    esiti = collections.Counter()
    for c in conferme:
        nome = c['file'].replace('.json', '')
        m = per_file[nome][c['indice']]
        if m['paese'] != c['paese']:
            sys.exit('ERRORE: la conferma %s[%d] non combacia: %s / %s' % (c['file'], c['indice'], m['paese'], c['paese']))
        esiti[c['esito']] += 1
        m['affidabilita'] = c['affidabilita_nuova']
        if c.get('vini_corretti') is not None:
            m['vini'] = c['vini_corretti']
        if c.get('piatti_corretti') is not None:
            m['piatti'] = c['piatti_corretti']
        if c.get('data') and c['data'] != m.get('data') and c['esito'] != 'non verificabile':
            print('  data corretta: %s %s -> %s (%s)' % (m['paese'], m.get('data'), c['data'], (m.get('ospite') or '')[:30]))
            m['data'] = c['data']
        for f in c.get('fonti') or []:
            u = f.split()[0] if f else ''
            if u.startswith('http') and u not in (m.get('fonti') or []):
                m.setdefault('fonti', []).append(u)
        m['_verifica'] = c['esito']
        m['_verifica_dettaglio'] = c['dettaglio']
    print('conferme applicate:', dict(esiti))


def applica_completamenti(per_file):
    """Aggiunge vini, piatti e fonti alle voci indicate in completamenti.json (in memoria)."""
    comp = [c for c in json.load(open(ESTERI / 'completamenti.json', encoding='utf-8')) if 'paese' in c]
    for c in comp:
        trovate = [m for voci in per_file.values() for m in voci
                   if m['paese'] == c['paese'] and m.get('data') == c['data'] and c['ospite_contiene'].lower() in (m.get('ospite') or '').lower()]
        if len(trovate) != 1:
            sys.exit('ERRORE: completamento %s %s %s: trovate %d voci invece di una' % (c['paese'], c['data'], c['ospite_contiene'], len(trovate)))
        m = trovate[0]
        if c.get('sostituisci_piatti'):
            m['piatti'] = list(c['sostituisci_piatti'])
        if c.get('aggiungi_vini'):
            gia = {(v.get('vino'), v.get('annata')) for v in m.get('vini') or []}
            m['vini'] = (m.get('vini') or []) + [v for v in c['aggiungi_vini'] if (v['vino'], v.get('annata')) not in gia]
        for f in c.get('aggiungi_fonti') or []:
            if f not in (m.get('fonti') or []):
                m.setdefault('fonti', []).append(f)
        m['_completata'] = c['origine']
        print('  completata: %s %s (%s): %d piatti, %d vini' % (c['paese'], c['data'], c['ospite_contiene'], len(m['piatti']), len(m['vini'])))


def parole(testo):
    t = unicodedata.normalize('NFD', (testo or '').lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return {w for w in re.findall(r'[a-z]{4,}', t)} - {'presidente', 'della', 'degli', 'delle', 'repubblica', 'stato', 'stati',
                                                         'visita', 'regina', 'principe', 'primo', 'ministro', 'capi', 'governo'}


def segna_doppioni(tutte):
    ordine = {nome + '.json': i for i, nome in enumerate(FILE)}
    preferiti = {(a + '.json', b + '.json') for a, b in PREFERITI}
    gruppi = collections.defaultdict(list)
    for m in tutte:
        if m['data'] and len(m['data']) == 10:
            gruppi[(m['paese'], m['data'])].append(m)
    for (paese, data), voci in gruppi.items():
        for i, a in enumerate(voci):
            for b in voci[i + 1:]:
                if a['file'] == b['file'] or a['doppia'] or b['doppia']:
                    continue
                if not (parole(a['ospite']) & parole(b['ospite'])) and not (parole(a['occasione']) & parole(b['occasione'])):
                    print('  stesso giorno, ospiti diversi, tenute tutte e due: %s (%s) / %s (%s)' % (a['id'], (a['ospite'] or '')[:30], b['id'], (b['ospite'] or '')[:30]))
                    continue
                # quale vale: il file preferito, altrimenti quello che viene dopo
                if (a['file'], b['file']) in preferiti:
                    vale, no = a, b
                elif (b['file'], a['file']) in preferiti:
                    vale, no = b, a
                else:
                    vale, no = (a, b) if ordine[a['file']] > ordine[b['file']] else (b, a)
                # più pasti nello stesso giorno: si accoppiano solo quelli con l'occasione più simile
                simili = [x for x in voci if x['file'] == vale['file'] and not x['doppia']]
                if len(simili) > 1:
                    vale = max(simili, key=lambda x: len(parole(x['occasione']) & parole(no['occasione'])))
                no['doppia'] = vale['id']
                print('  doppia: %s (%s) resta segnata, vale %s (%s)' % (no['id'], no['file'], vale['id'], vale['file']))
    # voci estere nello stesso giorno di un menù italiano: doppie se anche il luogo combacia, altrimenti un avviso
    italia = {m['data']: m for m in json.load(open(BASE / 'dati' / 'menu_tutti.json', encoding='utf-8'))}
    for m in tutte:
        if m['data'] in italia:
            it = italia[m['data']]
            if parole(m['luogo']) & parole(it['luogo']):
                m['doppia'] = 'italia-' + m['data']
                print('  doppia di un menù italiano: %s (%s) resta segnata, vale il menù del Quirinale del %s (%s)' % (m['id'], m['luogo'], m['data'], it['luogo']))
            else:
                print('  stesso giorno di un menù italiano, luogo diverso, tenuta: %s' % m['id'])


def main():
    tutte, conta_id = [], collections.Counter()
    per_file = {nome: json.load(open(ESTERI / (nome + '.json'), encoding='utf-8')) for nome in FILE}
    applica_conferme(per_file)
    applica_completamenti(per_file)
    for nome in FILE:
        for m in per_file[nome]:
            note = m.get('note') or ''
            ospite = pulisci(m.get('ospite'))
            senza_ospite = bool(ospite and NON_DETTO.search(ospite))
            if senza_ospite:
                ospite = None
            if m.get('luogo') and NON_DETTO.search(m['luogo']):
                m['luogo'] = None
            data = pulisci(m.get('data'))
            if data and not re.fullmatch(r'\d{4}(-\d{2}(-\d{2})?)?', data):
                sys.exit('ERRORE: data in formato non previsto: %r (%s)' % (data, nome))
            vini = [vino(v) for v in m.get('vini') or []]
            piatti = [p.strip() for p in m.get('piatti') or [] if p and p.strip()]
            sigle = sorted(set(re.findall(r'\[(aperta|sintesi)\]', note)))
            m['paese'] = PAESI.get(m['paese'], m['paese'])
            base = slug(m['paese']) + '-' + (data or 'senza-data')
            conta_id[base] += 1
            tutte.append({
                'id': base + ('-%d' % conta_id[base] if conta_id[base] > 1 else ''),
                'paese': m['paese'], 'data': data,
                'ospitante': pulisci(m.get('ospitante') or m.get('presidente_ospitante')),
                'ospite': ospite, 'occasione': pulisci(m.get('occasione')), 'luogo': pulisci(m.get('luogo')),
                'categoria': pulisci(m.get('categoria')),
                'piatti': piatti, 'vini': vini, 'fonti': m.get('fonti') or [],
                'tipo_fonte': TIPI_FONTE.get(pulisci(m.get('tipo_fonte')), pulisci(m.get('tipo_fonte'))), 'affidabilita': pulisci(m.get('affidabilita')),
                'note': note.strip() or None, 'sigle': sigle,
                'organismo': m['paese'] in ORGANISMI,
                'ospite_italiano': m['paese'] != 'Italia' and ('CENA PER OSPITI ITALIANI' in note or bool(ospite and ITALIANO.search(ospite))),
                'vino_italiano': m['paese'] != 'Italia' and m['paese'] not in ORGANISMI and any(v['paese_vino'] == 'Italia' for v in vini),
                'vuota': not piatti and not vini,
                'da_confermare': m.get('affidabilita') == 'bassa' or ('sintesi' in sigle and m.get('_verifica') not in ('confermata', 'corretta', 'integrata')),
                'verifica': m.get('_verifica'), 'verifica_dettaglio': m.get('_verifica_dettaglio'),
                'completata': m.get('_completata'), 'appunti': pulisci(m.get('appunti')),
                'ospite_non_indicato': senza_ospite,
                'giro': int(nome[4]) if nome.startswith('giro') else 1, 'doppia': None,
                'file': nome + '.json',
            })
    segna_doppioni(tutte)
    # ordine: paese, poi dalla più recente (le voci senza data in fondo)
    tutte.sort(key=lambda m: (m['paese'], m['data'] is None, [-int(x) for x in (m['data'] or '0').split('-')]))
    OUT.write_text(json.dumps(tutte, ensure_ascii=False, indent=1), encoding='utf-8', newline='\n')
    print('scritto', OUT, '-', len(tutte), 'voci,', round(OUT.stat().st_size / 1024), 'KB')
    per = collections.Counter(m['paese'] for m in tutte)
    print('per paese:', ', '.join('%s %d' % x for x in per.most_common()))
    for k in ('vuota', 'da_confermare', 'ospite_italiano', 'vino_italiano', 'doppia', 'organismo', 'ospite_non_indicato'):
        print(k + ':', sum(1 for m in tutte if m[k]))
    print('senza data o con data incompleta:', sum(1 for m in tutte if not m['data'] or len(m['data']) < 10))
    print('ospiti italiani:', '; '.join('%s %s %s' % (m['paese'], m['data'], (m['ospite'] or '')[:28]) for m in tutte if m['ospite_italiano']))


if __name__ == '__main__':
    main()
