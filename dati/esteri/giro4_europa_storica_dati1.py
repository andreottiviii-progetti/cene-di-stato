# Paesi Bassi 1970-1989 e visite all'estero della famiglia reale olandese: da Delpher (giornali olandesi, OCR resolver.kb.nl)
LISTA = []
D = "https://www.delpher.nl/nl/kranten/view?coll=ddd&identifier="
def URL(urn):
    return "http://resolver.kb.nl/resolve?urn=%s" % urn

LISTA.append(E("Paesi Bassi", "1970-06-02", "Regina Giuliana (Paesi Bassi)", "Félix Houphouët-Boigny (presidente della Costa d'Avorio), visita di Stato", "Galadiner di Stato", "Palazzo Reale sulla Dam, Amsterdam (Krijgsraadzaal), 140 invitati",
  ["Délices de homard à la Parisienne (tartine/delizie di astice)", "Consommé aux nids d'hirondelles (consommé di nidi di rondine), paillettes al sbrinz", "Paupiettes de sole Belle-Alliance (involtini di sogliola)", "Selle d'agneau à la printanière (sella d'agnello primaverile)", "Biscuit glacé Madeleine (semifreddo)", "Friandises (piccola pasticceria)", "Fruits (frutta)"],
  [V("Champagne Brut", "Veuve Clicquot-Ponsardin", 1964, "spumante", "Francia", "Champagne"), V("Pouilly-Fuissé", None, 1964, "bianco", "Francia", "Borgogna (Mâconnais)"), V("Château Nénin", "Château Nénin", 1961, "rosso", "Francia", "Bordeaux (Pomerol)")],
  [URL("ddd:110612213:mpeg21:a0098")], "stampa", "media",
  "Menù e vini dall'articolo 'Vorstelijk diner' (giornale olandese, 3/6/1970, 'gisteravond' = 2 giugno; il giornale è un quotidiano nazionale di Delpher). Dettagli di tavola: tovaglia Hortensia del 1837, servizio Sèvres, argenteria con lo stemma dello Stato. Le portate sono scritte nell'articolo in abbinamento ai vini: champagne all'aperitivo/antipasto, Pouilly-Fuissé con la sogliola, Nénin con l'agnello. Data dedotta dal 'gisteravond'. [aperta]"))

LISTA.append(E("Paesi Bassi", "1970-10-20", "Regina Giuliana e principe Bernardo (Paesi Bassi)", "Josip Broz Tito (presidente della Iugoslavia), visita di Stato", "Galadiner di Stato", "Palazzo Reale sulla Dam, Amsterdam (Krijgsraadzaal), 132 invitati",
  ["Koude ham (prosciutto freddo, antipasto)", "Koninginnesoep (zuppa alla regina)", "Tongfilets (filetti di sogliola)", "Selderie (sedano)", "IJs (gelato)", "Versnaperingen (dolcetti)", "Fruit (frutta)"],
  [V("Champagne Brut", "Veuve Clicquot-Ponsardin", 1964, "spumante", "Francia", "Champagne")],
  [URL("ABCDDD:010836053:mpeg21:a0007")], "stampa", "media",
  "Articolo 'Gala-diner' del 20/10/1970, scritto la mattina stessa (annuncio del menù, non resoconto): 'vini francesi, a cominciare da uno champagne Veuve Clicquot-Ponsardin brut 1964'. Gli altri vini non sono nominati. Servizio Sèvres, musica della banda dei Marines. [aperta]"))

LISTA.append(E("Iugoslavia", "1972-09-20", "Josip Broz Tito (presidente)", "Regina Giuliana e principe Bernardo (Paesi Bassi), visita di Stato", "Cena di Stato offerta da Tito", "Palazzo Bianco, Belgrado, circa 30 invitati",
  ["Caviale del Danubio da Kladovo", "Trota di Ocrida (Ohrid)", "Anatra selvatica dai boschi macedoni"],
  [V("Vini iugoslavi (non nominati)", None, None, "altro", "Iugoslavia", None), V("Champagne (non nominato)", None, None, "spumante", "Francia", "Champagne")],
  [URL("ddd:011198140:mpeg21:a0255")], "stampa", "media",
  "Breve nota di giornale olandese del 21/9/1972: cena 'in piccolo gruppo di 30 persone' con specialità iugoslave 'annaffiate con vini iugoslavi e champagne'. La data della cena è dedotta dal giornale del giorno dopo (data della cena 20/9, da confermare). La stessa nota dice che la Regina avrebbe ricambiato con una cena in cui i vini arrivavano dai Paesi Bassi con l'aereo militare. [aperta]"))

LISTA.append(E("Suriname", "1978-02", "Presidente Johan Ferrier e signora (Suriname)", "Regina Giuliana e principe Bernardo (Paesi Bassi), visita ufficiale", "Galadiner e pasti ufficiali al palazzo presidenziale", "Palazzo presidenziale, Paramaribo",
  ["Cocktail di gamberi jumbo del Suriname", "Brodo ai profumi di erbe surinamesi", "Pom (pollo con tuberi di tajer) con verdure e riso (piatto forte del galadiner)", "Zuppa di verdure surinamese (tajerblad, okra), zuppa di arachidi, zuppa di pesce", "Carne di cervo", "Pollo in vari modi speziati, pasticcio di pollo surinamese", "Heri-heri (pesce pescato dal principe con banane e tuberi), fagioli bruni con riso, riso con fagiolini"],
  [V("Muscadet de Sèvre-et-Maine", None, None, "bianco", "Francia", "Loira"), V("Beaujolais Flaminot", None, None, "rosso", "Francia", "Beaujolais"), V("Chablis Moreau", "Moreau", 1970, "bianco", "Francia", "Borgogna (Chablis)"), V("Bordeaux rouge", None, 1968, "rosso", "Francia", "Bordeaux"), V("Sauternes select", None, 1968, "dolce", "Francia", "Bordeaux (Sauternes)"), V("Château Capet", "Château Capet", 1970, "rosso", "Francia", "Bordeaux"), V("Champagne Brut", "Pommery", None, "spumante", "Francia", "Champagne")],
  [URL("ddd:010639232:mpeg21:a0119")], "stampa", "media",
  "Articolo 'Koningin eet pom' (giornale olandese, 24/2/1978, da Paramaribo). Vini 'versati' durante i pasti ufficiali senza dire quale a quale: li metto tutti sotto questa voce. Le grafie di Sauternes e di Château Capet sono quelle dell'OCR e possono contenere errori. La data esatta del galadiner non è nell'articolo (febbraio 1978). [aperta]"))

LISTA.append(E("Paesi Bassi", "1976-10-25", "Regina Giuliana (Paesi Bassi)", "Re Carlo XVI Gustavo e regina Silvia (Svezia), visita di Stato", "Galadiner di Stato", "Palazzo Reale sulla Dam, Amsterdam (Krijgsraadzaal), 125 invitati",
  ["Voorgerecht (antipasto, non specificato)", "Soep (zuppa)", "Schotel met vlees en groenten (piatto di carne con verdure)", "IJs (gelato)", "Fruit (frutta)"],
  [V("Champagne (brindisi)", None, 1969, "spumante", "Francia", "Champagne")],
  [URL("KBPERS01:002930022:mpeg21:a00095")], "stampa", "media",
  "Articolo 'Koninklijk welkom' (giornale olandese, 26/10/1976): 'un semplice menù' e 'uno champagne millesimato 1969' per il brindisi dei due sovrani. Data = 'ieri sera'. Produttore non indicato. Ospite scandinavo, non italiano. [aperta]"))

LISTA.append(E("Paesi Bassi", "1980-04-29", "Regina Giuliana e principessa Beatrice (Paesi Bassi)", "Ospiti reali e capi di Stato per l'insediamento di Beatrice", "Galadiner alla vigilia dell'abdicazione/investitura", "Hotel Amstel, Amsterdam; menù dello chef I. L. Becu",
  ["Artisjokbodems met kreeft (fondi di carciofo con astice)", "Bouillon met kervel (brodo al cerfoglio)", "Lamsrug op z'n Provençaals (sella d'agnello alla provenzale)", "Vanille-ijs met aardbeien (gelato alla vaniglia con fragole)"],
  [],
  [URL("ddd:011200784:mpeg21:a1278")], "stampa", "media",
  "Articolo del 26/4/1980 ('Het galadiner: lichte maaltijd'): il cuoco ha preparato in anteprima il menù che la Regina offre 'martedì sera' (29/4) nell'Amstel Hotel. Consiglio del maresciallo di corte: menù sobrio, la Regina non ama i pasti pesanti. È un menù annunciato (foto di prova), non il resoconto della cena; vini non indicati. Non è un 'banchetto di Stato' ma una cena di gala per gli ospiti reali. [aperta]"))

LISTA.append(E("Paesi Bassi", "1989-10", "Regina Beatrice e principe Claus (Paesi Bassi)", "Mário Soares (presidente del Portogallo), visita di Stato", "Galadiner di Stato", "Palazzo reale, Paesi Bassi (luogo non indicato nel testo)",
  ["Kreeft met groene kruidensaus (astice con salsa verde alle erbe)", "Gebraden rundvleesfilet met groene peper saus, verse groenten en Parijse aardappeltjes (filetto di manzo arrosto con salsa al pepe verde)", "IJsparfait met wilde bosaardbeitjes (parfait gelato con fragoline di bosco)"],
  [V("Chablis", "Vau de Vey", 1985, "bianco", "Francia", "Borgogna (Chablis)"), V("Château Léoville Barton", "Léoville Barton", 1976, "rosso", "Francia", "Bordeaux (Saint-Julien)"), V("Champagne Lanson Black Label Brut", "Lanson", None, "spumante", "Francia", "Champagne")],
  [URL("ddd:010645888:mpeg21:a0518")], "stampa", "media",
  "Articolo 'Koninklijk onthaal licht verteerbaar' (6/10/1989). Il giornale dice che il galadiner 'è stato offerto questa settimana' al presidente portoghese (visita di Stato di Soares: ottobre 1989, data esatta non nell'articolo). Lo stesso articolo cita anche: pranzo/cena per Bush del 17/7/1989 (pasticcio di pesce con salsa all'aneto, zuppa chiara di quaglia, bistecca di vitello con funghi, gelato alle fragole; nessun vino) e un galadiner interamente vegetariano per il presidente dell'India (senza data). Vedi la voce a parte per Bush. [aperta]"))

LISTA.append(E("Paesi Bassi", "1989-07-17", "Regina Beatrice e principe Claus (Paesi Bassi)", "George H. W. Bush e signora (Stati Uniti), visita lampo", "Pasto ufficiale durante la visita-lampo", "Paesi Bassi (luogo non indicato)",
  ["Vispasteitje met dillesaus (pasticcio di pesce con salsa all'aneto)", "Heldere kwartelsoep (zuppa chiara di quaglia)", "Kalfsbiefstuk met wilde paddestoelen (bistecca di vitello con funghi selvatici)", "IJs met aardbeiensaus (gelato con salsa di fragole)"],
  [],
  [URL("ddd:010645888:mpeg21:a0518")], "stampa", "media",
  "Dallo stesso articolo del 6/10/1989: 'tijdens hun bliksembezoek aan Nederland' il 17 luglio dello stesso anno. Vini non indicati. Non è chiaro se pranzo o cena. [aperta]"))

LISTA.append(E("Norvegia", "1986-05-13", "Re Olav V (Norvegia)", "Regina Beatrice e principe Claus (Paesi Bassi), visita di Stato", "Galadiner di Stato", "Palazzo Reale, Oslo, dalle 20",
  ["Ossestaartsoep (zuppa di coda di bue)", "Visfilet (filetto di pesce)", "Lamsvlees (agnello)", "Ananas", "Kaas (formaggi)", "Fruit (frutta) e bonbons"],
  [],
  [URL("KBNRC01:000028681:mpeg21:a0037"), URL("KBNRC01:000028678:mpeg21:a0060")], "stampa", "media",
  "Articolo di NRC Handelsblad del 14/5/1986 (inviato a Oslo): menù descritto, nessun vino. Tavole con candelieri d'oro e rose arancioni. La corte non aveva ancora pubblicato il menù il giorno prima (articolo del 10/5). [aperta]"))
