# Classificazione semplice di righe di vino francese (annata, tipo, regione, cantina) da liste note. Solo per menù francesi.
import re
CHAMP=['vve clicquot','clicquot','grande dame','perrier jouet','champagne','dom pérignon','dom perignon','krug','bollinger','mumm','taittinger','moët','moet','roederer','pol roger','veuve','laurent-perrier','laurent perrier','heidsieck','pommery','lanson','ruinart','perrier-jouët','perrier jouët','perrier-jouet','gosset','philipponnat','drappier','billecart','deutz','jacquesson','joseph perrier','piper','delamotte','ayala','paillard','venoge','henriot','cristal','salon','blanc de blancs','brut','dom ruinart','clos des goisses','abelé','abele','bruno paillard','charles heidsieck','canard-duchêne','canard duchene','mercier','lallier','jeeper','pannier','gardet','vilmart','larmandier','cattier','louis roederer']
DOLCE=['sauternes','yquem','suduiraut','rieussec','climens','coutet','guiraud','barsac','loupiac','monbazillac','coteaux du layon','quarts de chaume','vendanges tardives','sélection de grains','selection de grains','jurançon','muscat','bonnezeaux','late harvest','liquoreux','rayne-vigneau','lafaurie','doisy','filhot','nairac','sigalas','la tour blanche','bastor']
BIANCO=['montagny','roussette','marestel','chablis','pouilly-fuissé','pouilly fuissé','pouilly-fumé','pouilly fumé','sancerre','meursault','montrachet','puligny','corton-charlemagne','corton charlemagne','riesling','traminer','gewurz','gewürz','sylvaner','pinot gris','muscadet','vouvray','savennières','saumur blanc','condrieu','hermitage blanc','blanc','chablis','chassagne-montrachet blanc','saint-véran','saint-veran','mâcon','macon-villages','mâcon-villages','graves blanc','entre-deux-mers','chenin','sauvignon','chardonnay','clos sainte hune','clos ste hune','château grillet','chateau grillet','menetou','quincy','reuilly','cassis blanc','palette blanc','tokay','klevner','pinot blanc','auxey-duresses blanc','saint-aubin','rully blanc','bâtard','batard','bienvenues','chevalier','criots','musigny blanc','corton charlemagne','laville','domaine de chevalier blanc','fiefs vendéens','soave']
ROSSO=['haut-bailly','cap de mourlin','croizet-bages','laroze','la borderie','trottevieille','bel orme','moulin riche','marquis de terme','beau-site','la tour de by','laschenaye','grandes murailles','gaudin','clos du marquis','feytit','hauts de lynch','margaux','latour','lafite','mouton','haut-brion','haut brion','pétrus','petrus','cheval blanc','ausone','gruaud','léoville','leoville','pichon','beychevelle','talbot','lynch','palmer','lagune','angélus','angelus','figeac','trotanoy','lafleur','certan','canon','fombrauge','pauillac','saint-julien','saint-émilion','saint-emilion','pomerol','médoc','medoc','bordeaux','beaune','gevrey','chambertin','clos de vougeot','nuits','volnay','pommard','vosne','romanée','romanee','richebourg','la tâche','echezeaux','échezeaux','morey','chambolle','savigny','corton','mercurey','santenay','hermitage','côte-rôtie','cote-rotie','châteauneuf','chateauneuf','cornas','crozes','saint-joseph','bandol','chinon','bourgueil','cahors','madiran','fronsac','côtes de bourg','cotes de bourg','côtes de castillon','graves','haut-médoc','haut-medoc','moulis','listrac','saint-estèphe','saint-estephe','cos d','montrose','calon','batailley','duhart','branaire','ducru','la mission','cantemerle','giscours','kirwan','brane','rauzan','lascombes','durfort','cantenac','malescot','prieuré','siran','la gaffelière','gaffelière','pavie','clinet','nenin','gazin','la conseillante','petit-village','latour-martillac','smith haut','pape clément','pape-clément','carbonnieux','olivier','bouscaut','fieuzal','malartic','sociando','potensac','phélan','phelan','chasse-spleen','poujeaux','lanessan','larose','mission','l\'évangile','evangile','lagrange','gloria','saint-pierre','plain-point','la fleur','beauséjour','beausejour','bel-air','belair','grand-puy','haut-bages','pontet','clerc milon','d\'armailhac','armailhac','lilian','tertre','du tertre','cantenac','rouge','pinot noir','volnay','aloxe','ladoix','bouzy','irancy','brouilly','morgon','fleurie','moulin-à-vent','moulin a vent','juliénas','chénas','saint-amour','chiroubles','régnié','beaujolais','gigondas','vacqueyras','lirac','tavel','côtes du rhône','cotes du rhone','vacqueyras','bandol','palette','chambolle','nuits-saint-georges','vougeot','charmes','mazis','ruchottes','clos','l\'hospitalet','haut-sarpe','sarpe']
REG=[('Champagne',CHAMP),('Bordeaux (Sauternes)',['sauternes','yquem','suduiraut','rieussec','climens','coutet','guiraud','barsac','rayne-vigneau','lafaurie','doisy','filhot','nairac','sigalas']),
('Alsazia',['riesling','traminer','gewurz','gewürz','sylvaner','pinot gris','tokay','klevner','pinot blanc','clos sainte hune','clos ste hune','alsace','hugel','trimbach','zind','schlumberger']),
('Loira',['sancerre','pouilly-fumé','pouilly fumé','muscadet','vouvray','savennières','chinon','bourgueil','saumur','coteaux du layon','quarts de chaume','bonnezeaux','menetou','quincy','reuilly','anjou','cheverny','touraine']),
('Rodano',['hermitage','côte-rôtie','cote-rotie','châteauneuf','chateauneuf','cornas','crozes','saint-joseph','condrieu','château grillet','chateau grillet','gigondas','vacqueyras','lirac','tavel','côtes du rhône','cotes du rhone']),
('Borgogna',['chablis','pouilly-fuissé','pouilly fuissé','meursault','montrachet','puligny','corton','beaune','gevrey','chambertin','clos de vougeot','nuits','volnay','pommard','vosne','romanée','romanee','richebourg','la tâche','echezeaux','échezeaux','morey','chambolle','savigny','mercurey','santenay','saint-véran','saint-veran','mâcon','macon','saint-aubin','rully','auxey','aloxe','ladoix','bâtard','batard','chassagne','musigny','bonnes-mares','charmes','mazis','irancy','givry']),
('Beaujolais',['brouilly','morgon','fleurie','moulin-à-vent','moulin a vent','juliénas','chénas','saint-amour','chiroubles','régnié','beaujolais']),
('Bordeaux',['margaux','latour','lafite','mouton','haut-brion','haut brion','pétrus','petrus','cheval blanc','ausone','gruaud','léoville','leoville','pichon','beychevelle','talbot','lynch','palmer','lagune','angélus','angelus','figeac','trotanoy','lafleur','certan','canon','fombrauge','pauillac','saint-julien','saint-émilion','saint-emilion','pomerol','médoc','medoc','bordeaux','fronsac','graves','moulis','listrac','saint-estèphe','saint-estephe','montrose','calon','batailley','duhart','branaire','ducru','cantemerle','giscours','kirwan','brane','rauzan','lascombes','durfort','malescot','la gaffelière','gaffelière','pavie','clinet','gazin','conseillante','petit-village','latour-martillac','smith haut','pape clément','pape-clément','carbonnieux','fieuzal','malartic','sociando','chasse-spleen','poujeaux','lanessan','larose','mission','évangile','evangile','lagrange','gloria','plain-point','beauséjour','grand-puy','haut-bages','pontet','clerc milon','armailhac','tertre','haut-sarpe','côtes de bourg','cotes de bourg','côtes de castillon','entre-deux-mers','de fieuzal','domaine de chevalier','la fleur','cos d']),
('Giura/Savoia',['arbois','château-chalon','vin jaune','jura','savoie','apremont']),
('Provenza',['bandol','cassis','palette','bellet','côtes de provence']),
('Sud-Ovest',['cahors','madiran','jurançon','monbazillac','bergerac','gaillac','irouléguy'])]
def anno(s):
    m=re.findall(r'(?<!\d)((?:19|20)\d\d)(?!\d)',s)
    return int(m[-1]) if m else None
def has(s,L):
    s=s.lower()
    return any(w in s for w in L)
def classifica(riga,par=''):
    """riga: testo della riga di vino; par: eventuale riga tra parentesi successiva. Ritorna dict vino."""
    full=(riga+' '+par).strip()
    a=anno(full)
    if re.match(r'(?i)\s*(jus|eau|caf[ée]|th[ée]|vin nature)',riga) and not re.search(r'(?i)champagne',riga): return {'vino':riga.strip(),'cantina':None,'annata':None,'tipo':'analcolico' if re.match(r'(?i)\s*(jus|eau|caf|th)',riga) else 'non_noto','paese_vino':None,'regione_vino':None}
    low=full.lower()
    lowb=low.replace('cheval blanc','cheval-b')
    if has(low,CHAMP) and not has(low,['château'])  or low.startswith('champagne'): tipo='spumante'; reg='Champagne'
    elif has(low,DOLCE): tipo='dolce'; reg='Bordeaux (Sauternes)' if has(low,['sauternes','yquem','suduiraut','rieussec','climens','coutet','guiraud','barsac']) else None
    elif has(lowb,['montagny','roussette','blanc','chablis','riesling','traminer','meursault','montrachet','pouilly','sancerre','corton-charlemagne','corton charlemagne','sylvaner','muscadet','vouvray','gewurz','gewürz','pinot gris','tokay','condrieu','saint-véran','mâcon','savennières','sauvignon','chardonnay']) and not has(low,['rouge']): tipo='bianco'; reg=None
    elif has(low,ROSSO): tipo='rosso'; reg=None
    else: tipo='non_noto'; reg=None
    if has(low,['rosé','rose de']) : tipo='rosato'
    if reg is None:
        for r,L in REG:
            if has(low,L): reg=r; break
    # cantina
    cant=None
    m=re.match(r"\s*(Château|Chateau|Clos|Domaine)\s+[^\(\d]+",riga)
    if m: cant=re.sub(r'\s+$','',m.group(0))
    if tipo=='spumante':
        m=re.search(r"(?i)(dom p[ée]rignon|krug|bollinger|mumm|taittinger|mo[ëe]t(?: & chandon)?|roederer|pol roger|veuve clicquot|laurent[- ]perrier|heidsieck|pommery|lanson|ruinart|perrier[- ]jou[ëe]t|gosset|philipponnat|drappier|billecart[- ]salmon|deutz|jacquesson|joseph perrier|piper[- ]heidsieck|delamotte|ayala|bruno paillard|de venoge|henriot|salon)",riga)
        if m: cant=m.group(1).title()
    if cant is None:
        pm=re.search(r'\(([^)]+)\)',riga)
        if pm and not has(pm.group(1),[x for _,L in REG for x in L]) and not re.search(r'(?i)cru|grand|cl[aâ]ss|AOC|pr[eé]mier|1er|2ème',pm.group(1)): cant=pm.group(1)
    return {'vino':re.sub(r'\s+',' ',full),'cantina':cant,'annata':a,'tipo':tipo,'paese_vino':'Francia','regione_vino':reg}
WINEWORDS=CHAMP+DOLCE+BIANCO+ROSSO+['château','chateau','cuvée','cuvee','domaine','clos ','grand cru','premier cru','1er cru','vin ','rosé','jus de','eau de','évian','badoit','vittel','perrier']
