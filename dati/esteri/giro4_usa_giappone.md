# Giro 4 - Stati Uniti (anni scoperti) e Giappone (sigla usa_giappone)

File dati: `giro4_usa_giappone.json` (21 voci), costruito da `giro4_usa_giappone_build.py` + `giro4_usa_giappone_dati1.py` / `dati2.py` (si rilancia aggiungendo nuovi file `dati3.py`...).
Altri programmi: `giro4_usa_giappone_nypl.py` (dataset NYPL), `giro4_usa_giappone_scarica.py`, `..._reagan_indice.py`, `..._reagan_sonda.py`, `..._reagan_sonda2.py`, `..._loc.py` (bloccato).
Ricerche web (WebSearch) usate: 29 su 30. Pagine aperte con WebFetch: circa 30 in più, non contate come ricerche.

## Numeri (menù / con piatti / con vini / con annate)

| Paese e decennio | Menù | Con piatti | Con vini | Con annate |
|---|---|---|---|---|
| Stati Uniti 1950 | 1 | 1 | 0 | 0 |
| Stati Uniti 1960 | 6 | 5 | 1 | 0 |
| Stati Uniti 1970 | 2 | 2 | 0 | 0 |
| Stati Uniti 1980 | 10 | 10 | 5 | 4 |
| Stati Uniti 1990 | 2 | 2 | 0 | 0 |
| Giappone (banchetti imperiali) | 0 | 0 | 0 | 0 |
| Totale | 21 | 20 | 6 | 4 |

Note sul conteggio:
- Le 4 voci con annate sono tutte del 1980-88: Gorbaciov a Washington 1987, Gorbaciov a Mosca 1988, de la Madrid 1984, Lee Kuan Yew 1985 (vini californiani con annata, fonte ufficiale o UPI).
- Due voci hanno ospite giapponese alla Casa Bianca: **Hirohito 1975** (menù completo, fonte Ford Library, nessun vino nominato) e il dessert "Bavarois Sato" 1965 (un solo piatto).
- Voci "fuori Casa Bianca" ma con i Reagan ospitanti: Mosca 31/5/1988 (Spaso House), San Francisco 3/3/1983 (regina Elisabetta), Williamsburg 18/10/1981 (Mitterrand).
- Una decina di voci hanno uno o due piatti (spesso il dessert dedicato all'ospite) e affidabilità bassa: vengono da un grafico di Foreign Policy e da un articolo NBC; servono come segnaposto per gli anni '50-'60, dove i dati veri non si trovano online.
- **Ospiti italiani**: nessuna voce nuova nel JSON (le cene USA per Segni, Moro, Saragat, Leone, Pertini, Cossiga, Andreotti, Scalfaro erano già presenti), ma ci sono completamenti, vedi sotto.

## Le 3 scoperte migliori

1. **Reagan Library: i fascicoli digitalizzati (PDF con testo ricercabile)** contengono i comunicati dell'ufficio stampa della First Lady con "The menu" e "The wine" di ogni cena. Aperti: cena di Stato per Gorbaciov a Washington (8/12/1987: salmone Columbia River, vitello, sorbetto al tè; Jordan Chardonnay 1984, Stags' Leap Cabernet Lot 2 1978, Iron Horse Brut 1984) e la cena offerta dai Reagan a Mosca (31/5/1988: bisque di astice, pollo al tartufo; La Crema Chardonnay 1986, Chalone Pinot Noir 1981, Scharffenberger Summit Cuvée 1984).
2. **Hirohito alla Casa Bianca, 2/10/1975**: menù completo dal fascicolo Weidenfeld della Ford Library (astice alla Bellevue, medaglioni di vitello, mousse di lamponi), che il sito della Ford Library dava come "non trovato".
3. **UPI Archives** (upi.com/Archives, un articolo per cena) riporta menù e vini con annata per le cene Reagan: de la Madrid 1984, Lee Kuan Yew 1985, Pertini 1982 (vini mancanti nel nostro database), Mitterrand a Williamsburg 1981. Si trovano con la ricerca web limitata al dominio upi.com. Va letto con WebFetch (gli script ricevono 403).

## Fonti nuove utili

- Reagan Library, PDF dei fascicoli digitalizzati (nessun robots.txt, scaricabili con curl):
  - Cena Gorbaciov 1987, Social Affairs: https://www.reaganlibrary.gov/public/digitallibrary/smof/socialaffairs/socialaffairsrecords/oa18715/40-528-7890430-OA18715-003-2018.pdf
  - First Lady Press Office, "Gorbachev Dinner (1)-(4)", box OA 18757: https://www.reaganlibrary.gov/public/digitallibrary/smof/firstladypressoffice/oa18757/40-739-7821343-oa18757-001-2017.pdf (da -001 a -006)
  - First Lady Press Office, viaggio in URSS 1988, box OA 18755: https://www.reaganlibrary.gov/public/digitallibrary/smof/firstladypressoffice/oa18755/40-739-7821343-oa18755-001-2017.pdf
  - Cena per la regina a San Francisco 1983 (Social Affairs, OA 18466, folder 2 di 3, senza menù nel testo riconosciuto): https://www.reaganlibrary.gov/public/2022-04/40-528-7890430-OA18466-002-2022.pdf
  - Indice dei fascicoli sulle cene di Stato Reagan (con cartelle "Menu/Miscellaneous"): https://www.reaganlibrary.gov/public/archives/textual/topics/statedin.pdf
  - I PDF digitalizzati si trovano solo con la ricerca web (nomi tipo `40-528-7890430-OA18715-003-2018.pdf`); provando i numeri vicini (OA 18700-18790) non ne ho trovati altri della First Lady Press Office oltre ai box 18755 e 18757.
- Ford Library, Hirohito 1975: https://www.fordlibrarymuseum.gov/library/document/0126/1489699.pdf (cartella "State Dinners - 10/2/75 - Japan", scansione da 22 MB, testo riconosciuto).
- UPI Archives (per cena Reagan): https://www.upi.com/Archives/1984/05/15/Singer-Vikki-Carr-conductor-Fred-Waring-and-actor-Ricardo/7989453441600/ ; https://www.upi.com/Archives/1985/10/08/Actor-Sylvester-Stallone-promised-Tuesday-to-give-President-Reagan/1721497592000/ ; https://www.upi.com/Archives/1982/03/26/Crooners-Frank-Sinatra-and-Perry-Como-stole-the-show/6036385966800 ; https://www.upi.com/Archives/1991/05/14/Elite-guest-list-for-Queens-dinner/9440674193600/
- Foreign Policy, grafico "All the President's Meals" (menù parziali 1957-2019, quasi senza citazioni): https://foreignpolicy.com/2019/02/16/all-the-presidents-meals-state-dinners-white-house-infographic/
- White House Historical Association, pagina sulle cene di Stato italiane (menù da Segni 1964 a Renzi 2016): https://whitehousehistory.org/press-room/press-timelines/italian-state-dinners-at-the-white-house
- NBC/Today "60 anni di pasti alla Casa Bianca per l'India": https://www.today.com/news/60-years-white-house-meals-india-wbna34115951
- Biblioteca Bush: elenco dei 22 cartoncini di menù (Calligraphy Office, 1989-92): https://www.bush41library.gov/digital-research-room/finding-aid/foia/records-white-house-menus

## Cercato SENZA risultato

- **NYPL "What's on the menu?"**: scaricato l'archivio una volta (36 MB, 4 file CSV) in `grezzi/giro4_usa_giappone/nypl/` ed elaborato con `giro4_usa_giappone_nypl.py` (348 menù con "White House", "state dinner", "president", "ambassad"...). Nessuna cena della Casa Bianca dopo il 1945; i menù di capi di Stato sono di prima del 1930 (Nicola II, Siam, imperatore del Giappone a Taft 1905...) e quelli del dopoguerra sono di hotel (Waldorf per Churchill 1946, Union Club per l'emiro Saud 1947). Utile per i giri storici, non per questo.
- **Eisenhower (1953-61)**: Elisabetta II 1957, Khrushchev 1959, Heuss 1958, Gronchi 1956 (visita di Stato italiana, 27-28/2/1956): nessun menù trovato online (ricerche + pagine WHHA, Eisenhower Library non raggiungibile). Resta solo il pranzo per Nehru del dicembre 1956 (2 piatti).
- **Kennedy (1961-63)**: cene per Nehru 1961 (solo una portata: agnello con fagioli, pomodori, spinaci con panna, menù scritto in francese, fonte stories.state.gov), Ayub Khan a Mount Vernon 1961, Radhakrishnan 1963 (la WHHA ha la foto del menù ma non la trascrizione), Malraux 1962 (Google Arts & Culture ha il titolo ma non il testo): nessun menù trascritto. Unico dato: Almaden Pinot Noir a Prado 1961, di cui l'attribuzione è da verificare.
- **Johnson (1963-69)**: solo dessert dedicati agli ospiti (Foreign Policy) e le cene italiane già note. Il Mondale Library ha il menù di una cena Johnson del 27/4/1966 con vini (Krug Johannisberg Riesling, Louis Martini Pinot Noir, Almaden Blanc de Blancs) ma la pagina dà 403: non letta, lascio la pista (https://mondale-librarycollections.law.umn.edu/dinner-menu).
- **Reagan 1981-88**: nessun menù trovato per Thatcher 1981 e 1988, Nakasone 1987 (solo "orange surprise" come dessert), Mitterrand 1984, Zhao Ziyang 1984, Li Xiannian 1985, Kohl, Gandhi (trovato solo il menù senza vini). I fascicoli "Menu/Miscellaneous" esistono nel Reagan Library (indice statedin.pdf) ma non risultano digitalizzati.
- **Bush padre 1989-92**: i 22 cartoncini di menù (Bhutto 1989, Hassan II, Aquino, Mubarak, Menem 1991, Weizsäcker 1992, Roh, Wałęsa, Diouf, Kaifu 2/3/1990, Shamir, Mazowiecki, Antall, Ben Ali, Giamaica 1992 ecc.) sono su catalog.archives.gov, il cui robots.txt vieta tutto: da vedere a mano nel browser. Le cene Bush con vini note sono quelle già presenti (Havel 1991).
- **Giappone**: nessun menù di banchetto imperiale nuovo. Ho cercato in giapponese e in inglese ("宮中晩餐会 メニュー/献立/ワイン", per Reagan 1983, Elisabetta II 1975, Bush 1992, ospiti 2023-2025). Risultati: solo descrizioni generali (cucina francese con vini francesi: Borgogna bianco, Bordeaux rosso, Dom Pérignon come champagne; ja.wikipedia "宮中晩餐会" dice solo "pasto completo alla francese, di solito agnello" e per Trump 2019 "bistecca di manzo"), articoli Bunshun (2019) senza nomi di piatti né vini. L'Agenzia della Casa imperiale non pubblica menù con vini. Il ministero degli Esteri pubblica i menù delle cene del primo ministro (non del Palazzo imperiale) ma il sito è bloccato (vedi sotto).
- Cena Bush-Miyazawa dell'8/1/1992 (quella in cui Bush si sentì male): solo il luogo (residenza del primo ministro), nessun menù.

## Fonti bloccate (non aggirate)

- catalog.archives.gov (robots.txt: Disallow tutto): cartoncini dei menù Bush 1989-92 e altri.
- loc.gov e chroniclingamerica.loc.gov: Cloudflare ("Just a moment"), 403/308; l'interfaccia JSON non è raggiungibile da programma. Quindi niente Evening Star 1953-63.
- mofa.go.jp (Akamai, 403 anche su robots.txt): PDF dei menù delle cene del primo ministro (100893492, 100596978, 100954130 ecc.). Pista buona: da scaricare a mano.
- jfklibrary.org asset-viewer: 403. mountvernon.org (cena Ayub Khan 1961), atlasobscura.com (vini alla Casa Bianca), csmonitor.com (menù reale 1957): 403. mondale-librarycollections.law.umn.edu: 403.
- upi.com: i programmi con User-Agent proprio ricevono 403 (il robots.txt consente la lettura ma vieta ClaudeBot e l'addestramento dell'IA): ho letto le pagine solo con WebFetch, una per una.
- eisenhowerlibrary.gov: errore DNS (EAI_AGAIN); fordlibrarymuseum.gov: errore DNS da curl, raggiungibile da WebFetch.
- reaganlibrary.gov: la ricerca di sito dà risposta vuota (serve JavaScript); gli indici (white-house-inventories, finding aid) funzionano, ma nei PDF dei finding aid i fascicoli "digitized" sono per lo più altre cose.

## Completamenti per voci già esistenti (non nel JSON)

- **Pertini, 25/3/1982 (voce attuale: 0 vini)**: UPI 26/3/1982 dà i vini: Jekel Chardonnay 1980, Louis Martini Cabernet Sauvignon 1968, Schramsberg demi-sec 1979 ("champagne"); piatti parziali: mousse di gamberi in gelatina con "cheese twists", filetto di vitello in crosta dorata con salsa alle erbe fini, asparagi al burro, insalata bibb, bel paese con fragole e amaretti; Sinatra e Como cantarono "Santa Lucia" con Pertini. https://www.upi.com/Archives/1982/03/26/Crooners-Frank-Sinatra-and-Perry-Como-stole-the-show/6036385966800 (la WHHA, per questa cena, dice "nessun menù").
- **Altri ospiti italiani (WHHA, pagina "Italian State Dinners")**, da confrontare coi piatti già presenti: Segni 14/1/1964 (granchio del Maryland, filetto di manzo, patate a waffle, fagiolini, indivia e crescione, brie, mousse al moka); Moro 20/4/1965 ("Pompano Moro", controfiletto con sedano brasato e asparagi, charlotte russe); Colombo 18/2/1971 (salmone Columbia River, filet mignon "Potenza"); Andreotti 6/12/1976 (filetto di dentice meunière, galletto Rock Cornish, crocchette di riso selvatico, zucchine con funghi, insalata di cuori di palma, soufflé al cioccolato); Andreotti 26/7/1977 (cocktail di frutti di mare, agnello arrosto, soufflé gelato); Cossiga 11/10/1989 (mozzarella alle erbe dall'Italia, medaglione di vitello alla piemontese, porcini gratinati, gnocchi al jalapeño); Andreotti 6/3/1990 (terrina di funghi, mousseline al tartufo, corona d'agnello, tartufi al cioccolato); Scalfaro 2/4/1996; Saragat 19/9/1967 (solo la torta di compleanno). https://whitehousehistory.org/press-room/press-timelines/italian-state-dinners-at-the-white-house
- **Cossiga 11/10/1989 e Andreotti 6/3/1990**: cartoncini esistono alla Bush Library (elenco), ma catalog.archives.gov è bloccato: i vini si vedono solo a mano.
- **Gronchi, Eisenhower, 28/2/1956**: visita di Stato confermata (history.state.gov, FRUS 1955-57 vol. XXVII), menù non trovato.
- **Nakasone 30/4/1987** (voce USA con ospite giapponese, non presente): trovato solo il dessert "orange surprise" (didascalia Foreign Policy); toast su presidency.ucsb.edu. Non aggiunto: troppo poco.
- **Reagan, cene non presenti ma con ospiti che avevano già un menù da altre fonti**: Thatcher 26/2/1981 e 16/11/1988, Suzuki 7/5/1981, Mitterrand 22/3/1984 (stato dei fascicoli nel Reagan Library: "Menu/Table Settings" non digitalizzati).

## Buchi da riprendere (ordine di utilità)

1. Reagan Library: chiedere o cercare con la ricerca web altri PDF digitalizzati "Dinner (nome ospite)" della collezione Social Affairs (cartelle OA 11504-11537, 12289, 13778, 15073, 18475, 18718 sono quelle con "Menu/Miscellaneous" nell'indice statedin.pdf). Il fascicolo di San Francisco 1983 ha altre due parti (1 di 3, 3 di 3) non cercate.
2. catalog.archives.gov: i 22 cartoncini Bush (Hassan, Salinas, Cossiga, Andreotti, Kaifu 1990...) sono da aprire a mano nel browser.
3. MOFA Giappone: PDF dei menù delle cene del primo ministro (scaricare a mano).
4. Eisenhower Library, JFK Library, LBJ Library: i siti rispondevano 403 o DNS; riprovare più tardi o a mano. Pista: "WHO Social Office" finding aid dell'Eisenhower Library (https://www.eisenhowerlibrary.gov/sites/default/files/finding-aids/pdf/who-social-office.pdf) e raccolta Henry Haller della WHHA (library.whitehousehistory.org, ha PDF dei menù ma serve il visualizzatore).
5. Libro di Frederick J. Ryan Jr., "Wine and the White House: A History" (2020): elenco dei vini di quasi tutte le cene di Stato; non online.

## Note di metodo

- Tutte le traduzioni in italiano dei piatti sono mie. Le regioni dei vini sono aggiunte da me in base alla cantina (le fonti danno solo nome, a volte annata): le note delle voci lo dicono.
- Le voci basate sul grafico di Foreign Policy (8) hanno affidabilità bassa perché senza citazione della fonte originale, e sono marcate [aperta] o [sintesi] a seconda di cosa ho effettivamente letto. In particolare la voce "Prado 1961" (Almaden Pinot Noir) è marcata [sintesi] e va verificata.
- Per le pagine lette con WebFetch (estrazione automatica di un modello piccolo) ho usato [aperta] solo quando il testo dei piatti e dei vini era coerente con una seconda fonte o con il PDF originale (Reagan, Ford); per il resto ho scritto nella nota da dove viene.
