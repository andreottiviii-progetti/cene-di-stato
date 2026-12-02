# Giro 4: conta le voci francesi da menustory senza ospite indicato e le voci per decennio.
import json, collections, sys
sys.stdout.reconfigure(encoding='utf-8')
d = json.load(open('giro4_francia_italiani.json', encoding='utf-8'))
fr = [x for x in d if x['paese'] == 'Francia']
print('senza ospite:', sum('non indicato' in str(x['ospite']) for x in fr), 'su', len(fr))
print(sorted(collections.Counter(str(x['data'])[:3] + '0' for x in fr).items()))
