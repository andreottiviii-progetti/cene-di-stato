# Trasforma i candidati menustory (grezzi/giro4_francia_italiani/menustory_cand.json) in voci nel formato del progetto
# e scrive giro4_francia_italiani_dati2.py (lista MENUSTORY). Uso: python -I -X utf8 giro4_francia_italiani_menustory_voci.py
import json,re,os,sys,pprint
base=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,base)
import giro4_francia_italiani_vini_lib as V, giro4_francia_italiani_gloss as GL
C=json.load(open(os.path.join(base,'grezzi','giro4_francia_italiani','menustory_cand.json'),encoding='utf-8'))
PAG={'u_general-de-gaulle':'a_la_table_du_general-de-gaulle','u_president-georges-pompidou':'a_la_table_du_president-georges-pompidou','u_president-valery-giscard-destaing':'a_la_table_du_president-valery-giscard-destaing','u_president-francois-mitterrand':'a_la_table_du_president-francois-mitterrand','u_president-jacques-chirac':'a_la_table_du_president-jacques-chirac','u_president-nicolas-sarkozy':'a_la_table_du_president-nicolas-sarkozy','u_president-francois-hollande':'a_la_table_du_president-francois-hollande','u_president-emmanuel_macron':'a_la_table_du_president-emmanuel_macron','u_president-rene-coty':'a_la_table_du_president-rene-coty','u_president-vincent-auriol':'a_la_table_du_president-vincent-auriol'}
ESCLUDI={15,60,103,158,184,197,205,230,289,436,448,459,437,431,387,391,394,372,241,407,426,427,430,355,413,397,218,298,305,321,410,392,367,280,264,208,211,216,228,89,60}
# NB: lasciati fuori i pranzi interni (categorie professionali, parlamentari, militari, ecc.) e i pasti privati; restano cene e pranzi per ospiti, vertici, ricevimenti.
OV={
55:dict(luogo='Strasburgo',ospite='Grandi eletti (rappresentanti locali) in occasione della visita alla Corte europea dei diritti dell uomo',occasione='Pranzo repubblicano offerto dal presidente Macron a Strasburgo (31/10/2017)',ospitante='Emmanuel Macron (presidente della Repubblica francese)'),
112:dict(ospite="Giovanni Spadolini (presidente del Consiglio dei ministri d'Italia)",occasione="Pranzo ufficiale per il presidente del Consiglio italiano in visita a Parigi (ospite italiano in Francia)"),
142:dict(ospite="Amintore Fanfani (presidente del Consiglio dei ministri d'Italia)",occasione="Cena ufficiale per il presidente del Consiglio italiano in visita a Parigi (ospite italiano in Francia)"),
229:dict(ospite="Emilio Colombo (presidente del Consiglio) e Aldo Moro (ministro degli Esteri), in visita ufficiale a Parigi per due giorni",occasione="Pranzo ufficiale per la delegazione italiana (ospiti italiani in Francia)"),
319:dict(ospite="Silvio Berlusconi (presidente del Consiglio dei ministri d'Italia)",occasione="Pranzo ufficiale per il presidente del Consiglio italiano (ospite italiano in Francia)"),

36:dict(paese='Unione Sovietica',data='1966',ospitante="Aleksej Kosygin (presidente del Consiglio dei ministri dell'URSS)",ospite="Charles de Gaulle (presidente della Repubblica francese) e signora de Gaulle",luogo="non chiaro (la pagina scrive 'Palais des Affaires Etrangères')",occasione="Cena di Stato offerta dal capo del governo sovietico (viaggio di de Gaulle in URSS)",
 piatti=["Caviar, dos d'esturgeon (caviale, dorso di storione)","Crème Marigny","Bar braisé au vin blanc (branzino brasato al vino bianco)","Filet de charolais bouquetière (filetto di manzo con verdure)","Salade verte (insalata verde)","Pêches melba (pesche melba)"],
 vini=[("Vodka",None,None,'altro','Unione Sovietica',None),("Tsinandali",None,1962,'bianco','Unione Sovietica (Georgia)','Kakheti'),("Moukouzani (Mukuzani)",None,1962,'rosso','Unione Sovietica (Georgia)','Kakheti'),("Brut Soviétique (spumante sovietico)",None,1963,'spumante','Unione Sovietica',None)],
 nota="La pagina dà la data 2/10/1966, ma il viaggio di de Gaulle in URSS fu dal 20/6 al 1/7/1966: la data va verificata (qui scritto solo l'anno). Il luogo scritto sulla carta è 'Palais des Affaires Etrangères'."),
168:dict(paese='Germania',ospitante="Richard von Weizsäcker (presidente della Germania) e baronessa von Weizsäcker",ospite="François Mitterrand (presidente della Francia) e signora Mitterrand",luogo="Ambasciata di Germania, Parigi",occasione="Cena di ricambio offerta dal presidente tedesco in visita a Parigi",
 piatti=["Paupiette de turbot au vin du Rhin (involtino di rombo al vino del Reno)","Médaillons d'agneau Beauharnais (medaglioni d'agnello)","Salades de saison (insalate di stagione)","Plateau de fromages (vassoio di formaggi)","Glace au miel garnie de fruits rouges (gelato al miele con frutti rossi)"],
 vini=[("Johannisberger Klaus Riesling Kabinett trocken","Domänenweingut Schloss Schönborn",1988,'bianco','Germania','Rheingau'),("Château Haut-Marbuzet","Château Haut-Marbuzet",1985,'rosso','Francia','Bordeaux (Saint-Estèphe)'),("Dom Ruinart Blanc de Blancs","Ruinart",None,'spumante','Francia','Champagne')]),
340:dict(paese='Iugoslavia',ospitante="non indicato (menù con piatti e vini jugoslavi)",ospite="René Coty (presidente della Repubblica francese)",luogo="non indicato",occasione="Cena in onore del presidente francese Coty",
 piatti=["Caviar de Kladovo (caviale di Kladovo)","Crêpes de sarrasin (crêpe di grano saraceno)","Consommé Rubis","Suprêmes de soles Cherbourgeoise (filetti di sogliola)","Riz pilaw (riso pilaf)","Poularde de Bresse Princesse (pollastra di Bresse)","Fonds d'artichaut Marigny (fondi di carciofo)","Salade tourangelle (insalata)","Fromages (formaggi)","Mousse glacée Petit Duc","Tuiles dentelles (dolci croccanti)"],
 vini=[("Slivovitz (Sljivovica)",None,None,'altro','Iugoslavia (Serbia)',None),("Žilavka d'Herzégovine",None,None,'bianco','Iugoslavia (Erzegovina)','Erzegovina'),("Cabernet de Brda",None,None,'rosso','Iugoslavia (Slovenia)','Brda'),("Cuvée réservée de Radgona",None,None,'non_noto','Iugoslavia (Slovenia)','Radgona')],
 nota="La pagina non dice dove si svolse la cena né chi la offrì: i piatti e i vini sono jugoslavi e la data è l'8/5/1956 (non verificato nella fonte)."),
346:dict(paese='Italia',ospitante="Sindaco di Roma",ospite="René Coty (presidente della Repubblica francese), in visita di Stato in Italia 9-13/5/1957",luogo="Palazzo Braschi, Roma",occasione="Pranzo offerto dal sindaco di Roma durante la visita di Stato di Coty (pranzo in Italia, fonte estera)",
 piatti=["Pilaff di scampi salsa Newburg","Punta di bue al Barolo","Patate duchessa, carote, piselli e cipolline al burro","Asparagi della Riviera salsa Mousseline","Biscotto ghiacciato all'arancio","Lingue di gatto","Panieri di frutta","Caffè","Cocktail con canapé e salati"],
 vini=[("Lacrima d'Arno","Melini",1950,'non_noto','Italia','Toscana'),("Bardolino","Bolla",1947,'rosso','Italia','Veneto'),("Spumante Martini Riserva Montelera","Martini & Rossi",1950,'spumante','Italia','Piemonte'),("Liguori (liquori)",None,None,'liquore','Italia',None)],
 nota="Menù in italiano riprodotto da menustory.com (collezione privata). Tipo e regione dei vini dedotti dal nome del produttore; 'Lacrima d'Arno' è un vino Melini di cui la fonte non dice il colore."),
433:dict(paese='Germania',ospitante="Franz Josef Strauss (ministro-presidente della Baviera) e signora",ospite="Valéry Giscard d'Estaing (presidente della Repubblica francese) e signora Giscard d'Estaing",luogo="Residenz, Würzburg",occasione="Pranzo durante il viaggio ufficiale in Germania (7-11/7/1980)",
 piatti=["Soupe de quenelles de veau (zuppa con quenelle di vitello)","Lavaret du lac de Chiemsee au beurre (coregone del lago Chiemsee)","Pommes de terre persillées (patate al prezzemolo)","Pigeon farci de Franconie (piccione ripieno)","Girolles naturelles (finferli)","Haricots verts extra-fins (fagiolini)","Assiette de salade","Glace à la vanille avec des fraises des bois (gelato alla vaniglia con fragoline di bosco)"],
 vini=[("Hörsteiner Abtsberg Riesling Spätlese","Staatlicher Hofkeller Würzburg",1976,'bianco','Germania','Franconia'),("Dorfprozeltener Predigtstuhl Frühburgunder Auslese","Staatlicher Hofkeller Würzburg",1976,'rosso','Germania','Franconia'),("Dom Pérignon","Moët & Chandon",1973,'spumante','Francia','Champagne')]),
129:dict(paese='Regno Unito',ospitante="Corporazione della Città di Londra (Guildhall)",ospite="François Mitterrand (presidente della Repubblica francese) e signora Mitterrand",luogo="Guildhall, Londra",occasione="Ricevimento e banchetto della City per la visita di Stato di Mitterrand",
 piatti=["Kaspin","Délice de truite saumonée Jarnac (trota salmonata)","Suprême de pintade Montmorency (petto di faraona alle ciliegie di Montmorency)","Pommes olives","Légumes arlequin","Pavlova","Café","Petits fours"],
 vini=[("Barbeito Rainwater (Madeira)","Barbeito",None,'fortificato','Portogallo','Madeira'),("Montagny","Louis Latour",1982,'bianco','Francia','Borgogna'),("Château Gruaud-Larose","Château Gruaud-Larose",1976,'rosso','Francia','Bordeaux (Saint-Julien)'),("Moët & Chandon Dry Impérial Rosé","Moët & Chandon",1976,'spumante','Francia','Champagne'),("Taylor's Late Bottled Vintage","Taylor's",1978,'fortificato','Portogallo','Douro'),("J de Malliac V.S.O.P. (cognac)",None,None,'altro','Francia','Cognac')],
 nota="Il piatto 'Kaspin' è scritto così sulla carta (probabilmente un'entrata); un commentatore su X spiega che il 'suprême de pintade Montmorency' è alla ciliegia."),
376:dict(paese='Regno Unito',ospitante="Corporazione della Città di Londra (Guildhall)",ospite="Valéry Giscard d'Estaing (presidente della Repubblica francese) e signora",luogo="Guildhall, Londra",occasione="Ricevimento e pranzo della City durante la visita di Stato di Giscard (24/6/1976)",
 piatti=["Sea trout, tarragon sauce (trota di mare con salsa all'dragoncello)","Roast English lamb, damson cheese, mint sauce (agnello arrosto inglese)","New buttered potatoes","Broad beans, salsify (fave, scorzonera)","Raspberries and Cornish cream (lamponi con panna della Cornovaglia)","Coffee"],
 vini=[("Gewurztraminer Château de Mittelwihr","Château de Mittelwihr",1971,'bianco','Francia','Alsazia'),("Savigny-lès-Beaune Marconnets",None,1970,'rosso','Francia','Borgogna'),("Bollinger (magnum)","Bollinger",1969,'spumante','Francia','Champagne'),("Glenfiddich Malt Whisky o Drambuie",None,None,'altro','Regno Unito','Scozia')]),
154:dict(paese='Grecia',ospitante="Presidenza greca del Consiglio europeo",ospite="Capi di Stato e di governo del Consiglio europeo (a Rodi, 2-3/12/1988)",luogo="Rodos Palace Hotel, Rodi",occasione="Menù del Consiglio europeo di Rodi (vini francesi)"),
156:dict(paese='Marocco',ospitante="Re Hassan II",ospite="Capi di Stato di Francia e d'Africa (vertice Africa-Francia, Casablanca)",luogo="Casablanca (Préfecture de Ben M'sik Sidi Othman)",occasione="Cena di gala per il vertice franco-africano",
 piatti=["Méchoui (agnello arrosto)","Pastilla aux pigeons (pasticcio di piccione)","Tagine de poulets aux oignons et aux olives","Tagine de viande aux petits pois et aux artichauts","Tagine de viande aux olives Meslalla et au citron","Semoule de riz à la viande et aux légumes","Charlotte à la framboise"],vini=[]),
162:dict(luogo="a bordo di un volo Air France per Budapest",occasione="Pranzo a bordo (menù Air France) durante la visita di Stato in Ungheria",ospitante="Air France (per il presidente Mitterrand)",ospite="François Mitterrand (presidente della Repubblica francese) e signora Mitterrand"),
250:dict(luogo="a bordo di un volo Air France per La Réunion",occasione="Cena a bordo (menù Air France) durante il viaggio del presidente alla Réunion",ospitante="Air France (per il presidente Chirac)",ospite="Jacques Chirac (presidente della Repubblica francese)"),
252:dict(luogo="Castello Reale, Varsavia",occasione="Pranzo offerto dal presidente Chirac durante la visita in Polonia (12/9/1996)",ospite="Autorità polacche"),
200:dict(ospite="Capi di Stato e personalità (50° anniversario della fine della guerra in Europa)",luogo="Palazzo dell'Eliseo, Parigi",occasione="Pranzo per il 50° anniversario della fine della guerra in Europa (8/5/1995)",ospitante="François Mitterrand (presidente della Repubblica francese)"),
320:dict(ospitante="François Fillon (primo ministro)",ospite="Sceicco Nasser Mohammed Al-Ahmed Al-Jaber Al-Sabah (primo ministro del Kuwait)",luogo="Hôtel de Matignon, Parigi",occasione="Pranzo del primo ministro per la visita ufficiale del primo ministro del Kuwait"),
144:dict(luogo="Saint-Pierre-et-Miquelon (la pagina scrive 'Saint Pierre')",ospite="Autorità locali (tappa del viaggio ufficiale in Canada, 25-29/5/1987)",occasione="Pranzo durante la tappa a Saint-Pierre-et-Miquelon"),
166:dict(piatti=["Émincé d'avocat au crabe de cocotier","Gingembre et pamplemousse","Cochon de lait rôti et son farci au jus de serettes (maialino da latte arrosto)","Duo de mousse au chocolat en boîte surprise et son coulis de fraises"],ospitante='François Mitterrand (presidente della Repubblica francese)',luogo="Hôtel Taharaa, Papeete (Polinesia francese)",ospite="Sindaci della Polinesia francese",occasione="Pranzo del presidente con i sindaci della Polinesia francese"),
147:dict(luogo="Ambasciata di Francia, Montevideo",ospite="Julio María Sanguinetti (presidente dell'Uruguay) e signora",occasione="Pranzo offerto dal presidente francese in visita in Uruguay"),
154:dict(paese='Grecia',ospitante="Presidenza greca del Consiglio europeo",ospite="Capi di Stato e di governo del Consiglio europeo (Rodi, 2-3/12/1988)",luogo="Rodos Palace Hotel, Rodi",occasione="Menù del Consiglio europeo di Rodi (vini francesi)"),
}
LUOGHI=[(r"Palais de l.[EÉ]lys[ée]e|Élysée|Elysée","Palazzo dell'Eliseo, Parigi"),(r"Château de Versailles Orangerie|Versailles Orangerie","Castello di Versailles (Orangerie)"),(r"Versailles","Castello di Versailles"),(r"Rambouillet","Castello di Rambouillet"),(r"Fontainebleau","Castello di Fontainebleau"),(r"Chambord","Castello di Chambord"),(r"Palais des Affaires [EÉ]trang[èe]res|Quai d.Orsay|Minist[èe]re des Affaires|Minist[èe]re Affaires|Relations Ext[ée]rieures","Quai d'Orsay (Ministero degli Esteri), Parigi"),(r"Palais du Louvre","Palazzo del Louvre, Parigi"),(r"Pavillon de Marly","Padiglione di Marly"),(r"Marigny","Hôtel de Marigny, Parigi"),(r"Nice","Nizza"),(r"Evian","Evian")]
def luogo(h):
    for rx,t in LUOGHI:
        if re.search(rx,h): return t
    return "non indicato dalla fonte"
def pulisci(s): return re.sub(r'\s+',' ',s).strip(' ,;')
TIT=r"((Son Excellence|Son Altesse Royale|Son Altesse|Sa Majesté|Leurs Altesses Royales|Leurs Excellences|Monsieur le|Monsieur|Madame|M\.|Mme|son Excellence)\s*)+"
def ospite(h):
    m=re.search(r"en l.honneur (?:de |des |du |d.)?(.*?)(?: par (?:Monsieur|Madame|M\.|le Président|le Premier|le Ministre|Sa Majest|Le Roi|le maire)| [àa] l.occasion| Palais| Château| Ministère| Domaine| Hôtel| Illustr| Quai| Résidence|$)",h)
    if m and m.group(1).strip(): return pulisci(re.sub(TIT,'',m.group(1),count=1))
    m=re.search(r"offert [àa] (M\.? ?.*?|Monsieur .*?)(?: Palais| Château| Ministère|$)",h)
    if m: return pulisci(re.sub(TIT,'',m.group(1),count=1))
    m=re.search(r"(?:^|\s)(?:Dîner|Déjeuner) (?:Président )?([A-Z][\w\.éèô]+(?: [A-Z][\w\.]+)?)-(?:M\.? )?([A-Z][\w\. ]+?)(?: Premier| Hôtel|$)",h)
    if m: return pulisci(m.group(2)+' (incontro con '+m.group(1)+')')
    m=re.search(r"Dîner (M\. [\w ]+ - M\. [\w ]+)",h)
    if m: return pulisci(m.group(1))
    return "non indicato dalla fonte"
def ospitante(h,pres):
    m=re.search(r"offert par (?:Monsieur|M\.|Madame) ?(?:le Président de la République et Madame )?([\wéèôç\.' -]+?)(?: Pr[ée]sident| Premier| Ministre| Ministère| Garde| Président|,| Palais| à l| en l|$)",h)
    if m and not re.match(r"(?i)(le|Président|Monsieur)",m.group(1)):
        n=m.group(1).strip()
        n=re.sub(r"(?i)sarkosy","Sarkozy",n); n='François Mitterrand' if n=='Mitterrand' else n
        role=''
        if re.search(r"Premier Ministre",h[m.end()-1:m.end()+25]): role=' (primo ministro)'
        elif re.search(r"Ministre",h[m.end()-1:m.end()+25]): role=' (ministro)'
        elif re.search(r"Pr[ée]sident de la R[ée]publique",h[m.end()-1:m.end()+40]): role=' (presidente della Repubblica francese)'
        return n+role
    if re.search(r"offert (?:par )?(?:Monsieur )?le Pr[ée]sident de la R[ée]publique",h): return pres+" (presidente della Repubblica francese)"
    if re.search(r"Palais de l.[EÉ]lys",h) or re.search(r"Chambord|Rambouillet|Versailles|Fontainebleau",h): return pres+" (presidente della Repubblica francese; dedotto dal luogo e dalla pagina del presidente)"
    return "governo francese (ospitante non indicato dalla fonte)"
def occ(h,i):
    base='Pranzo' if re.match(r"^\W*(D[ée]jeuner|d[ée]jeuner|Déjeuner)",h) or re.search(r"^[^|]{0,60}D[ée]jeuner",h) and not re.match(r"^\W*D[îi]ner",h) else 'Cena'
    s=base+' ufficiale'
    m=re.search(r"[àa] l.occasion (?:de |du |des |d.)(.*?)(?: par (?:Monsieur|M\.|Madame)| Palais| Château| Ministère| Domaine| Hôtel|$)",h)
    if m: s+=' in occasione di '+pulisci(m.group(1))
    elif re.search(r"Sommet|sommet",h): s+=' (vertice)'
    return s
import unicodedata
def norm_(x): return ''.join(c for c in unicodedata.normalize('NFD',x.lower()) if unicodedata.category(c)!='Mn')
def trad(d):
    d=pulisci(d)
    t=GL.tr(d)
    return d if (t is None or norm_(t)==norm_(d.split(' ')[0])) else d+' ('+t+')'
def unisci(rows):
    out=[]
    for x in rows:
        x=x.strip()
        if out and (x[:1].islower() or out[-1].endswith((',','/',' de',' à',' au',' aux',' et',' d\'',' en'))): out[-1]=out[-1].rstrip(',')+' '+x
        else: out.append(x)
    return out
def build():
    voci=[]
    for c in C:
        i=c['i']
        if i in ESCLUDI: continue
        h=re.sub(r'\s+',' ',c['head'])
        ov=OV.get(i,{})
        pres=c['pres']
        pagina=PAG.get(c['pres_k'],'')
        dishes=unisci(c['dishes'])
        dishes=[trad(d) for d in dishes if not re.search(r"(?i)^(présidé par|secrétaire d'|monsieur |madame )",d)]
        wines=[]
        for w,par in c['wines']:
            if re.search(r'(?i)sommet|conseil|programme|photo',w): continue
            r=V.classifica(w,par)
            wines.append(r)
        if 'piatti' in ov: dishes=ov['piatti']
        if 'vini' in ov:
            wines=[dict(vino=a,cantina=b,annata=c_,tipo=d,paese_vino=e,regione_vino=f) for a,b,c_,d,e,f in ov['vini']]
        for w in wines:
            if isinstance(w['annata'],int): pass
        e=dict(paese=ov.get('paese','Francia'),data=ov.get('data',c['data']),ospitante=ov.get('ospitante') or ospitante(h,pres),ospite=ov.get('ospite') or ospite(h),occasione=ov.get('occasione') or occ(h,i),luogo=ov.get('luogo') or luogo(h),piatti=dishes,vini=wines,
               fonti=['https://www.menustory.com/'+pagina+'.html'],tipo_fonte='archivio',affidabilita='media',
               note="Menù cartaceo riprodotto (carta del menù fotografata) e trascritto dal sito menustory.com, collezione privata di menù ufficiali. "+(ov['nota']+' ' if ov.get('nota') else '')+("Il testo dei piatti è stato separato dai vini in modo automatico e rivisto a campione: tipo, regione e produttore dei vini sono dedotti dal nome (cantina vuota = non scritta sulla carta). Le traduzioni tra parentesi sono parziali (solo il primo ingrediente). " if True else '')+"[aperta]")
        voci.append(e)
    return voci
if __name__=='__main__':
    v=build()
    with open(os.path.join(base,'giro4_francia_italiani_dati2.py'),'w',encoding='utf-8') as f:
        f.write('# Voci estratte da menustory.com (menù dei presidenti francesi): generato da giro4_francia_italiani_menustory_voci.py\nMENUSTORY=')
        pprint.pprint(v,stream=f,width=200,sort_dicts=False)
    print(len(v))
