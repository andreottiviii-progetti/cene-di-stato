# Giro 4 - Africa (sigla africa): rapporto

File dei dati: `giro4_africa.json` (8 menù, JSON valido). Programmi: `giro4_africa_dati1.py`, `dati2.py`, `dati3.py` (i dati) e `giro4_africa_build.py` (li unisce e controlla i campi). Si rilancia con `python -I giro4_africa_build.py`.
Ricerche web usate: 30 su 30. In più ho aperto direttamente pagine, API pubbliche e un'immagine e un PDF di menù (non contano come ricerche).

## Cosa ho trovato

| Paese (chi ospita) | Menù | Con piatti | Con vini | Con annate |
|---|---|---|---|---|
| Etiopia (cena dell'imperatore a L'Aia, 1954) | 1 | 1 | 1 (3 vini) | 1 |
| Liberia (cena di Tubman a Wassenaar, 1956) | 1 | 1 | 1 (4 vini) | 1 |
| Costa d'Avorio (cena di Houphouët-Boigny ad Amsterdam, 1970) | 1 | 1 | 1 (5 voci, una troncata) | 1 |
| Regno Unito (ospiti africani: Zuma 2010, Tinubu 2026) | 2 | 2 | 2 | 2 |
| Stati Uniti (ospiti africani: Mandela 1994, vertice Stati Uniti-Africa 2014) | 2 | 2 | 2 | 2 |
| Egitto (colazione della regina madre Nazli, 1936) | 1 | 1 | 0 (il menù non ha vini) | 0 |
| **Totale** | **8** | **8** | **7** | **7** |

### Le tre scoperte migliori
1. **Cene date da capi africani durante le visite di Stato nei Paesi Bassi (stampa olandese digitalizzata, Delpher).** Tre cene "di ricambio" con menù e vini, che nessun giro aveva: Hailé Selassié all'Hotel des Indes (4/11/1954: Johannisberger Riesling 1953, Charmes-Chambertin 1947, Taittinger Coronation Rosé; quattro giornali concordano), il presidente Tubman della Liberia (17/10/1956: caviale, consommé di coda di canguro, capriolo, riso jollof; Krug 1947, Schloss Vollrads 1952, "Nuits-Cailles" 1929, Heidsieck) e Houphouët-Boigny all'Amstel Hotel (3/6/1970: avocat Ivoire, faraona, ananas Grand-Bassam; Montrose 1962, Pol Roger 1961, ma il testo è rovinato).
2. **Casa Bianca, cena per Mandela, 4/10/1994.** Cartoncino ufficiale letto sull'immagine (Clinton Library): verdure a strati con citronella e curry rosso, halibut in crosta di sesamo, formaggio di New York; Joseph Phelps Viognier 1993, Peter Michael Chardonnay 1991, Piper Sonoma Tête de Cuvée 1985. Non era nei dati USA.
3. **Cena del vertice Stati Uniti-Africa, 5/8/2014**, con il programma ufficiale (PDF diffuso da NPR) che corregge la stampa: tre vini (Black Coyote e Vision Cellars, cantine di afroamericani, più lo spumante Thibaut-Janisson della Virginia) e manzo frollato, non wagyu.
Bonus: Regno Unito per Tinubu (18/3/2026, Windsor, senza carne per il Ramadan; Bâtard-Montrachet 2022, Pichon Comtesse 2000, Roederer Vintage 2000, cocktail analcolico di zobo) e per Zuma (3/3/2010, nessun vino sudafricano; Lynch-Bages 1986, Royal Vintage Port 1963).

## Fonti nuove utili (con link)
- Delpher, API pubblica SRU della Biblioteca Reale olandese: https://jsru.kb.nl/sru/sru (collezione `DDD_artikel`) e testo OCR da `http://resolver.kb.nl/resolve?urn=<urn>:ocr`. Contiene stampa olandese fino al 1995 con menù di galadiner. Attenzione: dopo circa 100 richieste in pochi minuti dà **429 con blocco di circa 50 minuti, e ogni nuova richiesta durante il blocco lo allunga** (non fare controlli ripetuti).
- Menù Hailé Selassié 1954: http://resolver.kb.nl/resolve?urn=KBNRC01:000041434:mpeg21:a0042:ocr (e altri tre articoli).
- Menù Tubman 1956: http://resolver.kb.nl/resolve?urn=MMRHCE02:163622016:mpeg21:a00067:ocr
- Menù Houphouët 1970: http://resolver.kb.nl/resolve?urn=KBNRC01:000033220:mpeg21:a0034:ocr
- Clinton Library, cartoncino Mandela: https://www.clintonlibrary.gov/sites/default/files/images/mandelastatedinnermenu.jpg (pagina https://www.clintonlibrary.gov/education/ceremonial-head-state; la biblioteca ha altre pagine "Powers of the Presidency").
- Programma ufficiale della cena 2014: http://media.npr.org/documents/2014/aug/menu.pdf
- Hello! per il banchetto Tinubu: https://www.hellomagazine.com/royalty/890356/the-royal-first-at-the-state-banquet/
- Blog Schiller Wine (menù Zuma 2010): https://schiller-wine.blogspot.com/2010/03/queen-elizabeth-ii-gives-state-banquet.html
- royal-menus.com ha un sitemap pubblico (`/pages-sitemap.xml`, 137 pagine) che permette di vedere in una volta tutto ciò che c'è: per l'Africa solo Egitto (1896, già nei dati; 1936, ora inserito) ed Etiopia (1935 e Atene 1954, già nei dati).

## Paesi cercati SENZA risultato (e dove ho cercato)
- **Sudafrica, cene date a Pretoria e Città del Capo**: ricerche "served at state banquet" con cantine (Klein Constantia, Meerlust, Kanonkop, Graham Beck); Graham Beck Brut compare solo agli insediamenti di Mandela (1994) e Mbeki (1999), non a cene di Stato; i vini del pranzo per l'insediamento di Ramaphosa 2019 (Bridge of Hope, altri vini di produttori neri) escono da un articolo del Daily Dispatch bloccato (403), quindi non verificati. Cena di Mandela a Vergelegen per Clinton (27/3/1998): esiste (finding aid Clinton Library) ma senza menù nelle pagine aperte. Mandela in visita di Stato nel Regno Unito 1996 e nei Paesi Bassi 1999: nessun menù trovato.
- **Marocco, Tunisia, Algeria** in francese ("dîner d'État", "au menu"): solo cronache (Médias24, Le Matin, SNRT per la cena di Macron a Rabat 2024). Vini marocchini/tunisini/algerini/etiopici serviti ai banchetti (Thalvin, Celliers de Meknès, Rift Valley, Gouder, Magon): nessun risultato.
- **Ruanda, Tanzania, Uganda, Zambia, Zimbabwe, Namibia, Botswana, Angola, Mozambico, Camerun, Gabon, Senegal, Nigeria, Ghana, Mauritius, Seychelles**: cercati con la ricerca ristretta ai giornali di Ghana, Ruanda, Tanzania, Uganda, Zimbabwe, Sudafrica, Egitto, Nigeria; solo cronache senza elenco dei piatti.
- **Visite di Stato di africani in corti europee** (a): Paesi Bassi, Belgio, Spagna, Portogallo, Germania, Svezia. Nei Paesi Bassi la Corte non pubblica i menù delle visite africane (Capo Verde 10/12/2018: solo programma e discorsi; Kenya 18/3/2025 e Sudafrica 2023: solo discorsi); Portogallo, Spagna, Belgio, Germania, Svezia: nessuna visita africana con menù.
- **Giappone, corte imperiale** (pranzi/cene per capi africani): ricerca in giapponese senza menù; le pagine del Ministero degli Esteri sul vertice TICAD (2019 e 2025) rispondono 403.
- **Cena del vertice Stati Uniti-Africa 14/12/2022**: nessun menù né vino nelle fonti aperte.
- **Anni Quaranta**: Cena del sultano del Marocco con Roosevelt e Churchill (Anfa, 22/1/1943): documentata (FRUS, biblioteca Roosevelt), nessun menù. Pranzi sul Quincy (1945, Farouk e Hailé Selassié): non trovato nulla.

## Fonti bloccate o non riuscite
- 403: Daily Dispatch su PressReader, UPI (cena Mandela 1994, articolo), Drinks Business (due articoli: "Champagne Drappier served at presidential banquet", agosto 2026, e "wines drunk by heads of state", 2020), abaa.org (menù di Düsseldorf 1954 per Hailé Selassié, dato da un libraio: esisterebbe, con vini del Reno e del 1949-52, ma non l'ho potuto leggere), Ministero degli Esteri giapponese, Gallica (Cloudflare "Attention required"), Liveauctioneers (pagina vuota).
- 429: Delpher (vedi sopra). Il lavoro è interrotto a metà: il programma `giro4_africa_delpher_dopo.py` aspetta quanto indica il server e poi fa 14 ricerche mirate (cena della Corte per Houphouët 2/6/1970, Senghor 1974, Bourguiba 1966, viaggi della Corte olandese in Etiopia 1969, Costa d'Avorio 1974, Tunisia 1974, Mandela 1999...), leggendo l'OCR e salvando in `grezzi/giro4_africa/` i testi con menù e vini. Non l'ho fatto girare: ogni controllo allunga il blocco.

## Completamenti per voci già presenti (non nel JSON)
- **Paesi Bassi, 1954-11 (Hailé Selassié, banchetto di Corte)**: la voce già presente è quella del 3 o 4 novembre. La cena di ricambio dell'imperatore (4/11 sera, Hotel des Indes) è ora in `giro4_africa.json` come voce separata; quindi il banchetto di Corte è più probabilmente quello del 3/11 (un giornale del 4/11 parla di "ieri" e la cena dell'imperatore è "giovedì sera" = 4/11).
- **Paesi Bassi, 1956-10-15 (Tubman)** e **Paesi Bassi, 1970 (Houphouët)**: per il 1956 la cena della Corte è già presente; per il 1970 non c'è la cena della Corte del 2/6/1970 al Palazzo sul Dam (Krijgsraadzaal). Dall'articolo NRC del 5/6/1970: cocktail, sogliola (paupiettes), agnello (lamsbout), friandises, frutta; vini non nominati. L'OCR è troncato: da completare con altri giornali (compito del programma in attesa).
- **Stati Uniti, elenco `usa_cene_elenco.json`**: la cena Mandela 1994-10-04 risultava non presente (`in_usa_json` falso): ora è in `giro4_africa.json`. Lo stesso elenco segna ancora "falso" per Hailé Selassié (1954, 1963, 1967, 1969, 1973), Bourguiba (1961, 1968), Hassan II (1963, 1991), Senghor 1966, Mobutu 1970, Kaunda 1978, Sadat 1981, Mubarak 1982, 1988, 1989: se non sono già in altri file, la Clinton Library e le biblioteche presidenziali (Kennedy, Johnson, Nixon...) pubblicano molti cartoncini come immagini, come quello di Mandela.
- **Etiopia 1935 (royal-menus)** e **Egitto 1896**: già presenti, confermati da royal-menus.com. Atene 1954 (Hailé Selassié, Corte greca): già presente (senza vini).
- **Kenya 2015 (Obama)**: la voce dell'altro giro cita Nederburg Cabernet e Sauvignon Blanc: non l'ho riverificata (Capital FM non provato).

## Note di metodo
- Nelle voci dei Paesi Bassi le date vengono dai giornali; il ruolo del paese è assegnato a chi ha offerto la cena (Etiopia, Liberia, Costa d'Avorio), anche se il luogo è nei Paesi Bassi: il campo `luogo` lo dice.
- Tutti i testi OCR di giornale possono avere errori di lettura; dove ho notato dubbi (Nuits-Cailles, secondo rosso del 1970, annata Pol Roger) è scritto nelle note.
- Ricerche web: usate tutte le 30. Il resto del lavoro è stato fatto aprendo pagine e API pubbliche (Delpher SRU e OCR, royal-menus, Clinton Library, NPR, Wikipedia, FRUS).
