# Stati Uniti 1983-1994: cene/pranzi ufficiali di Reagan, Bush padre e Clinton da pagine pubbliche (White House Historical Association e Wine History Project).
WH = "https://winehistoryproject.org/wines-in-the-white-house-reagan-bush-and-clinton-administrations/"
EDNA = lambda tipo, nome, ann: V(nome, "Edna Valley Vineyard", ann, tipo, "Stati Uniti", "California (Edna Valley, San Luis Obispo)")
LISTA = [
E("Stati Uniti","1984-01-10","Ronald Reagan","Zhao Ziyang (premier, Cina), visita ufficiale","Cena di Stato","Casa Bianca",
  ["Boeuf farci en croute (manzo in crosta)","Turbot in court-bouillon (rombo)","Sorbetto al melograno (pomegranate sorbet)"],[],
  ["https://www.whitehousehistory.org/press-room/chinese-state-visits"],"archivio","media","[aperta] Pagina della White House Historical Association; nessun vino riportato. Dopo la cena: il violinista Isaac Stern."),
E("Stati Uniti","1985-07-23","Ronald Reagan","Li Xiannian (presidente, Cina)","Cena di Stato, 125 invitati","Casa Bianca, State Dining Room",
  ["Lobster (aragosta)","Summer zucchini (zucchine estive)","Veal fillet (filetto di vitello)","Lime sabayon (sabayon al lime)"],[],
  ["https://www.whitehousehistory.org/press-room/chinese-state-visits"],"archivio","media","[aperta] Pagina della White House Historical Association; nessun vino riportato. Intrattenimento: Gregg Baker e Grace Bumbry."),
E("Stati Uniti","1983-04-08","Ronald Reagan","Osvaldo Hurtado (presidente dell'Ecuador)","Pranzo ufficiale","Casa Bianca",
  ["Cold cress soup (crema fredda di crescione)","Saltimbocca di vitello con tagliatelle verdi","Cuori di carciofo ripieni di funghi","Ginger mousse with apricot sauce (mousse allo zenzero)"],
  [EDNA("bianco","Edna Valley Vineyard Chardonnay",1981)],[WH],"archivio","media","[aperta] Sito Wine History Project (non ufficiale, elenca i menu della Casa Bianca). Pranzo, non cena."),
E("Stati Uniti","1983-07-19","Ronald Reagan","Isa bin Salman Al Khalifa (emiro del Bahrein)","Cena ufficiale","Casa Bianca",
  [],[EDNA("bianco","Edna Valley Vineyard Chardonnay",1981)],[WH],"archivio","media","[aperta] Wine History Project (non ufficiale); piatti non indicati. Data dall'elenco delle cene di Stato (19/7/1983)."),
E("Stati Uniti","1991-10-22","George H. W. Bush","Vaclav Havel (presidente della Cecoslovacchia) e Olga Havlova","Cena di Stato","Casa Bianca",
  ["Terrine of salmon and seafood (terrina di salmone e frutti di mare)","Roast veal with apple-brandy sauce, potato nest and red pepper puree (arrosto di vitello)","Belgian endive, lettuce and cheese salad (insalata con caprino, chevre e erborinato)","Nougat glace with raspberry sauce and caramel (nougat gelato)"],
  [EDNA("bianco","Edna Valley Vineyard Chardonnay",1990),V("Caymus Pinot Noir Special Select","Caymus Vineyards",1986,"rosso","Stati Uniti","California (Napa)"),V("Ferrari-Carano Eldorado Gold","Ferrari-Carano",1989,"dolce","Stati Uniti","California (Sonoma, vendemmia tardiva)")],
  [WH],"archivio","media","[aperta] Wine History Project (non ufficiale); data come indicata dal sito. L'unica cena di Stato con piatti e vini completi nel periodo Reagan-Bush su questo sito."),
E("Stati Uniti","1994-06-28","Bill Clinton","Eduardo Frei Ruiz-Tagle (presidente del Cile)","Pranzo ufficiale","Casa Bianca",
  ["Cold Hood River shrimp (gamberi freddi)","Roasted yellowtail snapper in tomato, saffron and fennel broth (ricciola arrosto)","Watercress and endive with Asiago crisps","Melon sorbet"],
  [EDNA("bianco","Edna Valley Vineyard Chardonnay",1991)],[WH],"archivio","media","[aperta] Wine History Project (non ufficiale). Pranzo."),
]
