# Giro 5 - Asia e Pacifico (paesi non ancora presenti nei dati).
# Metodo: ogni voce e' stata letta a mano da una pagina web aperta (o dall'estratto di ricerca, dove segnalato in "appunti");
# questo programma raccoglie le voci, controlla i campi e scrive dati/esteri/giro5_asia_pacifico.json.
# Si rilancia da solo: python -I strumenti/giro5_asia_build.py
import json, pathlib

RAD = pathlib.Path(__file__).resolve().parent.parent
OUT = RAD / "dati/esteri/giro5_asia_pacifico.json"

def v(vino, cantina, annata, tipo, paese, regione):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo, "paese_vino": paese, "regione_vino": regione}

M = []

# ---------------- COREA DEL NORD ----------------
M.append(dict(
    paese="Corea del Nord", data="2024-06-19",
    ospitante="Kim Jong Un (leader della Corea del Nord)",
    ospite="Vladimir Putin (presidente della Russia), visita di Stato a Pyongyang",
    occasione="Banchetto dopo la firma del trattato di partenariato strategico",
    luogo="Mokran House (Mongnan-gwan), Pyongyang",
    piatti=[
        "Duck liver with truffle aspic (fegato d'anatra con gelatina al tartufo)",
        "Lobster salad (insalata di aragosta)",
        "Salted fish with fragrant herbs (pesce salato con erbe aromatiche)",
        "Vegetable salad with cheese (insalata di verdure con formaggio)",
        "Guksu on a brass platter (tagliatelle coreane servite su vassoio di ottone)",
    ],
    vini=[],
    fonti=["https://nknews.org/?p=944211"],
    tipo_fonte="stampa", affidabilita="media",
    note="Il pranzo-banchetto aveva tre portate, con piatti sia coreani sia russi. La fonte elenca solo la prima portata e il guksu; bevande non riportate.",
    appunti="NK News (foto RIA Novosti); data dalla didascalia 'Wednesday evening, June 19, 2024'. Seconda e terza portata non pubblicate nell'articolo. Ricerca su vini/bevande senza esito."))

# ---------------- BANGLADESH ----------------
M.append(dict(
    paese="Bangladesh", data="2016-10-14",
    ospitante="Md Abdul Hamid (presidente del Bangladesh)",
    ospite="Xi Jinping (presidente della Cina), visita di Stato a Dacca",
    occasione="Banchetto di Stato",
    luogo="Bangabhaban (palazzo presidenziale), Dacca",
    piatti=[
        "Starter: poached giant king prawn served with mango and apple salsa (gamberone in camicia con salsa di mango e mela)",
        "Soup: cream of mushroom soup served with assorted homemade breads (crema di funghi con pani fatti in casa)",
        "Entree: smoked eel fish on crispy salad bed with a drizzle of light oyster sauce (anguilla affumicata su letto di insalata croccante con salsa leggera di ostriche)",
        "Chicken tikka with minted house sauce and poppadum (pollo tikka con salsa alla menta e poppadum)",
        "Kachchi biriyani with shami kabab served with aloo-bukhara chutney and yogurt dressing (biriyani kachchi con kebab shami, chutney di prugne e patate e salsa allo yogurt)",
        "Szechuan style shredded beef with onions, capsicum and mixed vegetables, plain rice (manzo a listarelle in stile Sichuan con cipolle, peperoni e verdure, riso bianco)",
        "Traditional malaichop, seasonal fresh fruits, tea and freshly brewed coffee with petit fours (dolce malaichop, frutta di stagione, tè e caffè con piccola pasticceria)",
    ],
    vini=[],
    fonti=["https://bdnews24.com/bangladesh/bangladesh-treats-president-xi-to-kachchi-biryani-other-dhakai-delicacies",
           "https://www.thedailystar.net/backpage/kachchi-biriyani-xi-1298860"],
    tipo_fonte="stampa", affidabilita="media",
    note="Cena preparata e servita dagli chef dell'hotel Pan Pacific Sonargaon. Menù misto bengalese e cinese; solo tè e caffè tra le bevande.",
    appunti="Due quotidiani concordano sul menù; il Daily Star dice 'ieri' in un articolo del 14/10 (data incerta di un giorno), bdnews24 dice venerdì (14/10)."))

M.append(dict(
    paese="Bangladesh", data="2015-06-06",
    ospitante="Sheikh Hasina (prima ministra del Bangladesh)",
    ospite="Narendra Modi (primo ministro dell'India), visita a Dacca",
    occasione="Cena ufficiale (banchetto) interamente vegetariana",
    luogo="Hotel Pan Pacific Sonargaon, Dacca",
    piatti=[
        "Khaman dhokla (tortino salato di ceci al vapore)",
        "Vegetable shammi kebab (polpettine di verdure e legumi)",
        "Paneer butter masala (formaggio fresco in salsa di burro e pomodoro)",
        "Potol dolma (pointed gourd ripieno)",
        "Bagara baingan (melanzane in salsa di arachidi e sesamo)",
        "Dal tadka (lenticchie speziate)",
        "Hyderabadi vegetable biriyani (riso con verdure alla maniera di Hyderabad)",
        "Khichidi (riso e lenticchie)",
        "Green mango chutney (chutney di mango verde)",
        "Seasonal mixed salad (insalata di stagione)",
        "Rasgulla con frutta esotica (dolce di formaggio fresco in sciroppo)",
    ],
    vini=[],
    fonti=["https://bdnews24.com/bangladesh/indian-treats-by-indian-chef-for-indian-pm-modi-in-dhaka",
           "https://today.thefinancialexpress.com.bd/print/modi-offered-westin-dhaka-culinary"],
    tipo_fonte="stampa", affidabilita="media",
    note="Preparata da uno chef indiano. Secondo la stampa i piatti erano 19; ne sono nominati 11 (unione di due articoli). Bevande non riportate.",
    appunti="bdnews24 nomina 8 piatti; The Financial Express aggiunge chutney, insalata e dessert. Per la cena di sabato il Financial Express indica lo stesso hotel (Pan Pacific Sonargaon)."))

M.append(dict(
    paese="Bangladesh", data="2015-06-07",
    ospitante="Md Abdul Hamid (presidente del Bangladesh)",
    ospite="Narendra Modi (primo ministro dell'India), visita a Dacca",
    occasione="Pranzo ufficiale vegetariano",
    luogo="Sala da pranzo di Stato di Bangabhaban, Dacca",
    piatti=[
        "Saffron butter milk (bevanda: latticello allo zafferano)",
        "Crispy potato and apple chaat (patate croccanti e mela in stile chaat)",
        "Vegetable shammi kebab (polpettine di verdure e legumi)",
        "Khandvi (rotolini di farina di ceci)",
        "Palak dal ka shorba (zuppa di spinaci e lenticchie)",
        "Lucknavi paneer do piyaza (formaggio fresco con cipolle, stile Lucknow)",
        "Jodhpuri dhingri aur makai ka kofta (polpette di funghi e mais, stile Jodhpur)",
        "Amritsari pindi choley (ceci speziati, stile Amritsar)",
        "Gujarati undhyu (verdure miste del Gujarat)",
        "Aamti (legumi in salsa dolce-aspra)",
        "Dal makhni (lenticchie nere al burro)",
        "Saffron pulav, lauki thepla, bhatura, naan, green salad, papad, mango chutney (riso allo zafferano, pani e contorni)",
        "Rasmalai, mishti doi, chanar sandesh e frutta (dolci bengalesi e frutta)",
    ],
    vini=[],
    fonti=["https://bdnews24.com/bangladesh/indian-treats-by-indian-chef-for-indian-pm-modi-in-dhaka",
           "https://today.thefinancialexpress.com.bd/print/modi-offered-westin-dhaka-culinary"],
    tipo_fonte="stampa", affidabilita="media",
    note="Ventidue piatti secondo la stampa, cucina indiana vegetariana, catering dell'hotel Westin Dacca. Nessun vino.",
    appunti="Data 7/6/2015 dedotta (articoli dell'8 e del 7 giugno). Il Financial Express non elenca i piatti."))

M.append(dict(
    paese="Bangladesh", data="2024-01-11",
    ospitante="Mohammed Shahabuddin (presidente del Bangladesh)",
    ospite="Governo appena nominato (25 ministri e 11 sottosegretari) e circa mille invitati",
    occasione="Ricevimento ufficiale dopo il giuramento del governo",
    luogo="Bangabhaban, Dacca",
    piatti=[
        "Lamb seekh kebab (spiedino di agnello speziato)",
        "Chicken shashlik (spiedini di pollo)",
        "Bhetki fish finger (bastoncini di pesce bhetki)",
        "Sauteed mushrooms, paneer samucha, spinach (funghi saltati, samosa di formaggio fresco, spinaci)",
        "Vegetable pie (torta di verdure)",
        "Pati-shapta pitha e baklava (dolci)",
        "Fruit basket: oranges, apples, grapes (cesto di frutta)",
        "Tea and coffee (tè e caffè)",
    ],
    vini=[],
    fonti=["https://www.tbsnews.net/bangladesh/newly-appointed-ministers-be-served-seekh-kebab-baklava-bangabhaban-feast-773306"],
    tipo_fonte="stampa", affidabilita="media",
    note="Ricevimento ufficiale della presidenza, non un banchetto di Stato per ospiti stranieri. Menù comunicato dall'ufficio del presidente alla vigilia; l'elenco non e' completo.",
    appunti="Da tenere a parte nei confronti con le cene di Stato (e' un buffet per oltre 1.000 persone). Il piatto 'vegetable pie' viene dal riassunto di un'altra ricerca (Dhaka Tribune / TBS), non riaperto."))

# ---------------- NEPAL ----------------
M.append(dict(
    paese="Nepal", data="2019-10-12",
    ospitante="Bidya Devi Bhandari (presidente del Nepal)",
    ospite="Xi Jinping (presidente della Cina), visita di Stato a Kathmandu",
    occasione="Cena di Stato",
    luogo="Hotel Soaltee Crowne Plaza, Kathmandu",
    piatti=[
        "Momo, bara e bhatmas sandheko (ravioli al vapore, frittelle di lenticchie, soia nera saltata: antipasti nepalesi)",
        "Kwaati (zuppa di germogli di legumi misti)",
        "Pot roast lamb chop in oyster garlic sauce (costoletta di agnello brasata con salsa di ostriche e aglio)",
        "Norwegian salmon (salmone norvegese)",
        "Cantonese pan fried noodles (tagliolini saltati alla cantonese)",
        "Dolce di datteri, cioccolato e mascarpone (date-chocolate-mascarpone dessert)",
        "Gulmi coffee e Ilam tea (caffe' di Gulmi e te' di Ilam)",
    ],
    vini=[],
    fonti=["https://kathmandupost.com/food/2019/10/13/lack-of-authentic-dishes-on-nepal-china-state-dinner-menu-riles-foodies"],
    tipo_fonte="stampa", affidabilita="media",
    note="Menù di quattro portate; la stampa nepalese lo criticò per i pochi piatti locali. Come bevande il caffe' di Gulmi e il te' di Ilam, prodotti nepalesi.",
    appunti="Data 12/10/2019 dedotta ('sabato', articolo del 13/10). L'articolo cita anche la cena per Pranab Mukherjee (novembre 2016, Soaltee, salmone norvegese) senza menù completo."))

# ---------------- MONGOLIA ----------------
M.append(dict(
    paese="Mongolia", data="2026-07-10",
    ospitante="Ukhnaagiin Khurelsukh (presidente della Mongolia)",
    ospite="Lee Jae-myung (presidente della Corea del Sud) e consorte Kim Hye-kyung, con circa 40 imprenditori coreani",
    occasione="Cena di Stato",
    luogo="Ulaanbaatar (sede non indicata)",
    piatti=[
        "Smoked salmon and ox tongue (salmone affumicato e lingua di manzo)",
        "Tomato and bell pepper cream soup (crema di pomodoro e peperoni)",
        "Grilled halibut fillet (filetto di halibut alla griglia)",
        "Braised beef cheek (guancia di manzo brasata)",
        "Marquise chocolate cake (torta al cioccolato 'marquise')",
    ],
    vini=[],
    fonti=["https://view.asiae.co.kr/en/article/2026071019341697337"],
    tipo_fonte="stampa", affidabilita="media",
    note="Menù annunciato dalla presidenza coreana alla vigilia della cena. Serata con musica e danze coreane. Bevande non riportate.",
    appunti="Fonte Asia Economy (inglese), briefing della Casa Blu a Ulaanbaatar. Un'altra ricerca aveva riportato 'braised beef shoulder': la pagina aperta dice 'beef cheek'. Menù annunciato, non confermato dopo l'evento."))

# ---------------- LAOS ----------------
M.append(dict(
    paese="Laos", data="2016-09-06",
    ospitante="Bounnhang Vorachith (presidente del Laos)",
    ospite="Barack Obama (presidente degli Stati Uniti), prima visita di un presidente USA in Laos",
    occasione="Pranzo di Stato",
    luogo="Palazzo presidenziale, Vientiane",
    piatti=[
        "Deep-fried bacon roll stuffed with minced prawn (rotolo di pancetta fritto ripieno di gambero tritato)",
        "Braised duck breast (petto d'anatra brasato)",
        "Deep-fried Mekong fish (pesce del Mekong fritto)",
    ],
    vini=[],
    fonti=["https://www.wtvq.com/?p=98770",
           "https://obamawhitehouse.archives.gov/the-press-office/2016/09/06/remarks-president-obama-state-luncheon-president-bounnhang-laos"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="Secondo l'agenzia AP i due presidenti brindarono con vino rosso, senza indicare l'etichetta. Obama nel discorso ricorda di non aver ancora assaggiato la birra Beerlao.",
    appunti="Elenco dei piatti letto solo nell'estratto AP della ricerca (la pagina wtvq/lex18 ora reindirizza alla home): affidabilita bassa. Il discorso ufficiale (obamawhitehouse) conferma data, luogo e ospite ma non nomina piatti."))

# ---------------- TONGA ----------------
M.append(dict(
    paese="Tonga", data="1953-12",
    ospitante="Salote Tupou III (regina di Tonga)",
    ospite="Elisabetta II (regina del Regno Unito), viaggio nel Commonwealth 1953-54",
    occasione="Grande banchetto tradizionale (feast) per la visita della Regina",
    luogo="Mala'e (spianata cerimoniale), Nuku'alofa",
    piatti=[
        "Pork, suckling pigs (maiale e maialini da latte arrosto)",
        "Chicken (pollo)",
        "Crayfish and lobsters (aragoste e gamberi di fiume)",
        "Yams (igname)",
        "Pineapples (ananas)",
    ],
    vini=[],
    fonti=["https://asiapacificreport.nz/?p=78983",
           "https://learningonscreen.ac.uk/newsonscreen/search/index.php/story/105651"],
    tipo_fonte="stampa", affidabilita="bassa",
    note="Circa 2.000 invitati; gli ospiti erano serviti dai nobili tonganesi, con danze e canti. Nessuna bevanda riportata.",
    appunti="Solo elenco di cibi, senza portate. Altre fonti parlano di 350 maiali e migliaia di polli (cifre discordanti, non riportate). Giorno non confermato (la visita fu a meta' dicembre). A Fiji nello stesso viaggio non c'e' un banchetto documentato, solo doni di cibo (50 maiali, 10 tonnellate di banane)."))

# ---------------- USA (ospiti del perimetro) ----------------
M.append(dict(
    paese="Stati Uniti", data="1983-12-07",
    ospitante="Ronald Reagan (presidente degli Stati Uniti)",
    ospite="Re Birendra e regina Aishwarya del Nepal, visita di Stato",
    occasione="Cena di Stato",
    luogo="Casa Bianca, Washington",
    piatti=[
        "Vegetable pate (paté di verdure)",
        "Sesame seed twists (treccine al sesamo)",
        "Saddle of lamb (sella d'agnello)",
        "Wild rice with mushrooms (riso selvatico con funghi)",
        "Braised celery au gratin (sedano brasato gratinato)",
        "Spinach and water chestnut salad (insalata di spinaci e castagne d'acqua)",
        "Brie cheese (brie)",
        "Sugar swan with sorbet and fruit (cigno di zucchero con sorbetto e frutta)",
        "Petits fours (piccola pasticceria)",
    ],
    vini=[
        v("Trefethen Chardonnay", "Trefethen", "1980", "bianco", "Stati Uniti", "Napa Valley, California"),
        v("Jordan Cabernet Sauvignon", "Jordan", "1979", "rosso", "Stati Uniti", "Alexander Valley, California"),
        v("Korbel Blanc de Noir", "Korbel", None, "spumante", "Stati Uniti", "California"),
    ],
    fonti=["https://www.upi.com/Archives/1983/12/07/Comedian-Joan-Rivers-famed-for-her-irreverent-jokes-about/7686439621200/"],
    tipo_fonte="stampa", affidabilita="alta",
    note="Il re del Nepal presento' qui la sua proposta di fare del Nepal una 'zona di pace'. Fonte: agenzia UPI del giorno stesso, con piatti e vini.",
    appunti="Ospite del perimetro Asia (Nepal) ma cena data dagli USA: da unire alla serie Stati Uniti. Regioni dei vini dedotte dai nomi delle cantine."))

M.append(dict(
    paese="Stati Uniti", data="1984-06-18",
    ospitante="Ronald Reagan (presidente degli Stati Uniti)",
    ospite="Junius R. Jayewardene (presidente dello Sri Lanka) e consorte, visita di Stato",
    occasione="Cena di Stato",
    luogo="Casa Bianca, Washington",
    piatti=[
        "Poached salmon (salmone in camicia)",
        "Supreme of Cornish game hen with black cherries (petto di galletto con ciliegie nere)",
        "Brie cheese (brie)",
    ],
    vini=[],
    fonti=["https://www.upi.com/Archives/1984/06/18/President-and-Mrs-Reagan-called-on-longtime-friend-Frank/3156456379200"],
    tipo_fonte="stampa", affidabilita="media",
    note="Intrattenimento di Frank Sinatra. La stampa parla di tre vini senza nominarli.",
    appunti="Ospite del perimetro Asia (Sri Lanka) ma cena data dagli USA. Menù parziale (tre piatti nominati); vini non nominati nella fonte UPI."))

CAMPI = ["paese","data","ospitante","ospite","occasione","luogo","piatti","vini","fonti","tipo_fonte","affidabilita","note","appunti"]
for m in M:
    assert list(m.keys()) == CAMPI, m["paese"]
    assert m["tipo_fonte"] in ("ufficiale","stampa","archivio","asta") and m["affidabilita"] in ("alta","media","bassa")
OUT.write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(M), "menu scritti in", OUT)
