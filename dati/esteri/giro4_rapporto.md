# Quarto giro di ricerca: cene di Stato estere (2/12/2026)

Sei agenti, ognuno su un'area. Nessun blocco aggirato: le pagine che rispondevano 403, 429 o con un controllo anti-robot sono state lasciate stare. Ricerche web usate: circa 140 su 200 (molti dati vengono da archivi aperti interrogati con programmi, non da ricerche).

## In breve
- **254 menù nuovi**: 252 con i piatti, 196 con i vini, 179 con le annate; 561 vini in tutto.
- Nessun doppione con i giri 1-3 (stesso paese e stessa data). Tutti i file si caricano e hanno tutti i campi (controllo: `giro4_valida.py`).
- **La miniera del giro: menustory.com**, una collezione privata di cartoncini di menù dell'Eliseo con una pagina per ogni presidente francese, da Auriol a Macron. Da lì 158 menù francesi, quasi tutti con vini e annate.
- **Le aree povere restano povere**: Balcani, Est, Golfo e Africa pubblicano quasi mai i menù. I menù "africani" trovati sono soprattutto cene date da capi africani in visita all'estero.
- **Presidenti italiani ospiti all'estero: ancora nessun menù.** Trovati invece menù per capi di governo italiani all'Eliseo e un pranzo a Roma del 1957 visto da fonte francese.

## File
| file | cosa contiene | voci |
|---|---|---|
| giro4_francia_italiani.json | Eliseo 1950-2020 (menustory.com), ospiti italiani | 167 |
| giro4_europa_storica.json | Norvegia, Svezia, Paesi Bassi 1970-89, Spagna, Regno Unito | 40 |
| giro4_usa_giappone.json | Casa Bianca 1956-1991 (Reagan, Bush padre, anni '60) | 21 |
| giro4_medioriente.json | Israele, Cipro, Turchia, ospiti mediorientali | 11 |
| giro4_africa.json | capi africani ospitanti o ospiti | 8 |
| giro4_balcani_est.json | Serbia, Jugoslavia, Monaco, Croazia, Slovenia | 7 |

Ogni file ha il suo rapporto (`giro4_<sigla>.md`) con fonti, ricerche fallite e completamenti, e i programmi che lo rigenerano (`giro4_<sigla>_build.py` + `_dati*.py`). Copertura di partenza: `giro4_copertura.txt` (da `giro4_copertura.py`).

## Menù nuovi per paese (chi ospita)
| paese | menù | con piatti | con vini | con annate | vini |
|---|---|---|---|---|---|
| Francia | 159 | 159 | 158 | 153 | 443 |
| Stati Uniti | 25 | 24 | 9 | 7 | 24 |
| Norvegia | 13 | 13 | 2 | 1 | 6 |
| Svezia | 10 | 10 | 0 | 0 | 0 |
| Regno Unito | 7 | 6 | 5 | 4 | 23 |
| Paesi Bassi | 6 | 6 | 4 | 4 | 8 |
| Israele | 4 | 4 | 2 | 1 | 4 |
| Spagna | 3 | 3 | 1 | 0 | 2 |
| Jugoslavia (scritta anche "Iugoslavia") | 3 | 3 | 2 | 0 | 6 |
| Monaco | 2 | 2 | 0 | 0 | 0 |
| Germania | 2 | 2 | 2 | 2 | 6 |
| Cipro | 2 | 2 | 1 | 0 | 2 |
| Etiopia | 1 | 1 | 1 | 1 | 3 |
| Liberia | 1 | 1 | 1 | 1 | 4 |
| Costa d'Avorio | 1 | 1 | 1 | 1 | 5 |
| Suriname | 1 | 1 | 1 | 1 | 7 |
| Grecia | 1 | 1 | 1 | 1 | 3 |
| Italia (pranzo per Coty, 1957) | 1 | 1 | 1 | 1 | 4 |
| Unione Sovietica | 1 | 1 | 1 | 1 | 4 |
| Croazia | 1 | 1 | 1 | 0 | 3 |
| Cina | 1 | 1 | 1 | 0 | 2 |
| Turchia | 1 | 1 | 1 | 0 | 2 |
| Egitto, Serbia, Slovenia, Danimarca, Finlandia, Islanda, Messico, Marocco | 1 ciascuno | 1 | 0 | 0 | 0 |
| **Totale** | **254** | **252** | **196** | **179** | **561** |

## Cose da sapere prima di unire i dati
- **Francia da menustory**: piatti e vini separati da un programma, controllati a campione (anch'io: 4 voci a caso, giuste). Le traduzioni tra parentesi sono parziali; tipo e regione dei vini dedotti dal nome. Affidabilità "media" per tutte.
- **75 dei 158 menù francesi non dicono chi era l'ospite** ("non indicato dalla fonte"): alcuni potrebbero essere pranzi interni, non cene di Stato. Da segnare a parte o lasciare fuori dai confronti.
- Il 8/11/1994 (vertice franco-africano) ha due menù diversi nella stessa data: non è un doppione.
- Cremlino per de Gaulle: la fonte dice 2/10/1966, ma il viaggio fu a giugno-luglio; nel file c'è solo "1966".
- "Jugoslavia" e "Iugoslavia" vanno unificate all'unione.
- Le cene "di ricambio" (date da un capo di Stato in visita, nel paese che lo ospita) hanno come paese chi offre la cena: per esempio Etiopia per la cena di Hailé Selassié all'Aia nel 1954.
- Voci deboli da tenere segnate: Slovenia 2008 (menù solo annunciato), Obama da Peres 2013 (annunciato), Atatürk 1934 (intervista, senza giorno), Norvegia 1978 (testo sporco), El Pardo 1983, Siviglia 1988, Monaco 1935 (caccia privata, non cena di Stato).

## Le scoperte migliori
- **Reagan, documenti ufficiali**: Gorbaciov alla Casa Bianca 8/12/1987 (Jordan Chardonnay 1984, Stags' Leap Cabernet 1978, Iron Horse 1984) e la cena dei Reagan a Mosca 31/5/1988 (La Crema 1986, Chalone Pinot Noir 1981, Scharffenberger 1984).
- **Mandela alla Casa Bianca, 4/10/1994**: cartoncino ufficiale della Clinton Library con tre vini californiani e annate.
- **Cene date da capi africani nei Paesi Bassi** (dai giornali olandesi di Delpher): Hailé Selassié 1954 (Charmes-Chambertin 1947), Tubman 1956 (consommé di coda di canguro, riso jollof, Krug 1947), Houphouët-Boigny 1970 (Montrose 1962).
- **Atatürk, 1934**: due vini turchi con nomi francesi, "Perle d'Ankara" e "Rubis de Çankaya".
- **Giuliana d'Olanda in Suriname, 1978**: sette vini francesi con annate.
- **Norvegia**: 13 cene di gala 1962-2010 dai giornali della Biblioteca nazionale (Mandela 1999, compleanno di Olav V 1978).
- **Ospiti italiani all'Eliseo**: Colombo e Moro 1971 (Chevalier-Montrachet 1962, Ausone 1957), Spadolini 1981, Fanfani 1987, Berlusconi 2010. E il pranzo per il presidente francese Coty a Roma, Palazzo Braschi 11/5/1957 (Lacrima d'Arno Melini 1950, Bardolino Bolla 1947, Spumante Martini 1950).

## Completamenti per voci già presenti (non nei file giro4, da applicare all'unione)
- **Pertini alla Casa Bianca 25/3/1982**: oggi senza vini. Dall'archivio UPI: Jekel Chardonnay 1980, Louis Martini Cabernet 1968, Schramsberg demi-sec 1979.
- **Croazia 30/6/2013**: annate di tutti i vini e piatti per portata. **Croazia 12/2/2018** (Vučić) e **Slovenia 5/6/2019**: menù completo dei piatti.
- **Svezia 13/11/2018 (Mattarella)**: menù completo di 4 portate su kungahuset.se.
- **Israele** (Lettonia 2022, Kenya e Zambia 2023) e **NATO Ankara 2026**: piatti dettagliati.
- **Napolitano all'Eliseo 21/11/2012**: anche i piatti.
- Dettagli e link nei rapporti dei singoli agenti.

## Cercato senza risultato
- **Balcani ed Est**: Ucraina, Moldavia, Montenegro, Albania, Macedonia del Nord, San Marino, Liechtenstein, Islanda (presidenza). Bosnia, Kosovo e Andorra non cercati per fine delle ricerche.
- **Africa**: Sudafrica, Marocco, Tunisia, Algeria, Nigeria, Ghana, Senegal, Ruanda, Tanzania e altri: solo cronache senza menù. Le cantine sudafricane non si vantano di cene di Stato.
- **Medio Oriente**: Giordania, Kuwait, Bahrein, Emirati, Qatar, Libano, Oman, Iran dello Scià (oltre Persepoli), Dolmabahçe.
- **Giappone**: nessun banchetto imperiale nuovo (l'Agenzia della Casa imperiale non pubblica menù).
- **Germania 1950-2010** e **Regno Unito prima del 2000**: stampa chiusa o a pagamento; aste con solo titolo del lotto. Il buco resta.
- **Presidenti italiani all'estero**: Leone nei Paesi Bassi 1973 (6 articoli, galadiner senza menù), Segni a Parigi 1964, Ciampi a Londra 2005, Mattarella a Berlino, Madrid, Tokyo, Pechino.

## Fonti nuove
- menustory.com (Eliseo, tutti i presidenti; robots.txt lo permette).
- Reagan Library (PDF con testo dei comunicati della First Lady: menù e vini).
- Archivio UPI (upi.com/Archives): menù e vini delle cene Reagan.
- Biblioteca nazionale norvegese (api.nb.no): giornali con ricerca pubblica.
- kungahuset.se: galamiddag svedesi 2013-2025 (solo piatti).
- royal-menus.com: menù di corte storici (Serbia 1904, Jugoslavia 1933, Monaco).
- Clinton Library (cartoncini in immagine), programma NPR del vertice USA-Africa 2014.

## Fonti bloccate (non aggirate) e cose da fare a mano
- **Delpher** in blocco 429 per troppe richieste in parallelo di un agente (errore suo, fermato). Le ricerche rimaste (cene di Corte olandesi 1970-74, Senghor, Bourguiba, Mandela 1999, cene del Quirinale viste da giornali olandesi) sono pronte in `giro4_europa_storica_delpher_serie.py` e `giro4_africa_delpher_dopo.py`: da lanciare **una sola volta** e solo dopo qualche ora.
- Gallica, e-newspaperarchives.ch, Library of Congress/Chronicling America (Cloudflare); Royal Collection Trust, British Pathé, Kennedy Library, mofa.go.jp, Mount Vernon (403); kongehuset.no, royalcourt.no (429); Trove e Papers Past non riprovati.
- **catalog.archives.gov** vieta i robot: lì ci sono 22 cartoncini dei menù di Bush padre 1989-92, tra cui **Cossiga 1989 e Andreotti 1990**. Si possono aprire solo a mano nel browser.
- I menù delle cene del primo ministro giapponese sono PDF su mofa.go.jp (403).
- Nella cartella `grezzi/giro4_usa_giappone/` c'è il dataset NYPL estratto (circa 150 MB, pubblico dominio): non va nel repository.
