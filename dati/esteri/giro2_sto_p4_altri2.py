def R(*urns):
    return ["http://resolver.kb.nl/resolve?urn=%s:ocr" % u for u in urns]
fr = lambda vino, cant, ann, tipo, reg: V(vino, cant, ann, tipo, "Francia", reg)
NOTA_OCR = " Fonte: giornale olandese digitalizzato (Delpher), testo letto da scansione OCR."
LISTA = [
E("Paesi Bassi","1956-10-15","Regina Giuliana e principe Bernardo (Paesi Bassi)","William Tubman (presidente della Liberia), visita di Stato","Banchetto di gala (primo giorno)","Palazzo Reale, Amsterdam (Burgerzaal)",
  ["Medaillons de saumon en gelee","Consomme Rachel","Timbale de filets de sole Camelite","Noix de ris de veau braisee Excelsior (noce di animelle)","Biscuit glace Sultane","Friandises, fruits"],
  [fr("Dom Perignon","Moet & Chandon",1947,"spumante","Champagne"),fr("Meursault",None,1945,"bianco","Borgogna"),fr("Chateau Moulinet","Moulinet",1934,"rosso","Bordeaux (Pomerol)")],
  R("MMKB19:000259014:mpeg21:a00073","ddd:011207888:mpeg21:a0049"),"stampa","alta","[aperte] Due giornali del 16/10/1956 concordi. Lo stesso Chateau Moulinet, del 1931, e' scritto nel menu per Figueres (5/10/1956): errore OCR probabile in uno dei due."+NOTA_OCR),
E("Belgio","1960-05-30","Baldovino (re dei Belgi)","Regina Giuliana (Paesi Bassi) e principessa Beatrice, visita di Stato 30 maggio-1 giugno 1960 (il principe Bernardo era malato)","Banchetto di gala (primo giorno)","Palazzo Reale, Bruxelles (sala da ballo)",
  ["Consomme madrilene","Medaillon de saumon au beurre de Montpellier","Pintadeau forestiere, pommes paille (faraona)","Asperges de Malines, sauce mousseline","Fraises Melba"],
  [V("Gewurztraminer",None,1953,"bianco","Francia","Alsazia"),fr("Chateau Pontet-Canet","Pontet-Canet",None,"rosso","Bordeaux (Pauillac)"),fr("Moet & Chandon","Moet & Chandon",1953,"spumante","Champagne")],
  R("KBNRC01:000036667:mpeg21:a0130","MMKB19:002051024:mpeg21:a00002"),"stampa","media","[aperte] Il menu e' in un articolo del 31/5/1960 (NRC); il secondo giornale conferma la cena e i brindisi. L'annata di Pontet-Canet e' illeggibile nell'OCR ('19-1/7', forse 1947). Primo giro: nessun menu di Laeken/Bruxelles prima del 2025."+NOTA_OCR),
E("Belgio","1960-06-01","Regina Giuliana (Paesi Bassi)","Baldovino (re dei Belgi), principessa Paola, principe Alberto e altri (56 invitati) - cena di ricambio",
  "Cena di gala di ricambio (ultima sera della visita)","Ambasciata dei Paesi Bassi, Bruxelles (cucina portata da Soestdijk)",
  ["Kreeftgerecht (aragosta)","Schildpadsoep (zuppa di tartaruga)","Gebraden runderhaas, voorjaarsgroenten (filetto di manzo con verdure primaverili)","Hazelnotenijs (gelato alla nocciola)","Aardbeien (fragole)"],
  [fr("Dom Perignon","Moet & Chandon",1947,"spumante","Champagne"),fr("Corton-Charlemagne",None,1956,"bianco","Borgogna"),fr("Chateau Leoville Las Cases","Leoville Las Cases",1934,"rosso","Bordeaux (Saint-Julien)")],
  R("MMHCO02:163781027:mpeg21:a00152"),"stampa","media","[aperta] Una pagina (2/6/1960). Il giornale nota che gli ingredienti erano olandesi, tranne aragosta, tartaruga e nocciole."+NOTA_OCR),
E("Svezia","1957-05-23","Regina Giuliana e principe Bernardo (Paesi Bassi)","Gustavo VI Adolfo (re di Svezia), a chiusura della visita di Stato olandese a Stoccolma","Galadiner di commiato offerto dai Paesi Bassi","Grand Hotel, Stoccolma (sala degli specchi)",
  [],
  [fr("Dom Perignon","Moet & Chandon",1947,"spumante","Champagne")],
  R("MMKB19:000347046:mpeg21:a00008"),"stampa","bassa","[aperta] Una pagina (24/5/1957): cita solo lo champagne; le portate non sono nel brano letto. Tutto il cibo e i servizi furono portati dai Paesi Bassi (cinque cuochi di Soestdijk)."+NOTA_OCR),
E("Regno Unito","2005-03-15","Elisabetta II","Carlo Azeglio Ciampi (Presidente della Repubblica Italiana), visita di Stato 15-18 marzo 2005","Banchetto di Stato","Buckingham Palace",
  ["Chicken and tomato soup","Poached sea bass fillet","Saddle of lamb with new potatoes, carrots, broad beans, green and yellow baby squash","Salad","Vanilla and chocolate terrine, fresh fruit"],
  [V("Bollinger Grande Annee","Bollinger",1996,"spumante","Francia","Champagne"),V("La Ina Fino",None,None,"liquoroso","Spagna","Jerez"),V("Puligny-Montrachet 1er Cru Le Clavaillon","Domaine Leflaive",1998,"bianco","Francia","Borgogna"),V("La Poja","Allegrini",1999,"rosso","Italia","Veneto (Valpolicella)"),V("Fonseca Porto","Fonseca",1970,"liquoroso","Portogallo","Douro")],
  ["https://firth.com/pe/p_eye023","https://www.royal.uk/state-banquet-president-italy-15-march-2005","https://archivio.quirinale.it/aspr/discorsi/HIST-004-002751/presidente/carlo-azeglio-ciampi/toast-by-h-e-the-president-of-the-italian-republic-carlo-azeglio-ciampi-at-the-state-banquet-given-by-h-m-queen-elizabeth-ii-and-h"],"stampa","media",
  "conferma di area_sud_uk 2005-03-15 (La Poja Allegrini 1999), ma SOLO IN PARTE: ho riaperto la stessa pagina del sito fan ColinFirth.com ('In the Public Eye', 18/3/2005), che riporta menu e vini senza citare una fonte. NON ho trovato nessun quotidiano dell'epoca (Times, Telegraph, Corriere, Repubblica) ne' la cantina Allegrini che lo confermino. Le pagine ufficiali (royal.uk, archivio del Quirinale) hanno solo i discorsi e non il menu; i PDF del Quirinale (diari 2005) danno 403. Quindi: banchetto certo, vini da una sola pagina non ufficiale: media, non alta."),
]
