# Giro 5 - Nord Africa e Medio Oriente (sigla: medioriente)

Raccolta di 14 menù nel file `giro5_medioriente.json` (47 vini in tutto, 11 con annata). Ricerche web usate: 25 su circa 30. Programmi: `strumenti/giro5_mo_candidati.py` (trova i menù nelle pagine già scaricate) e `strumenti/giro5_mo_build.py` (scrive il JSON; rilanciandolo si rigenera). Nessuna pagina nuova scaricata in `grezzi/`: ho letto le pagine solo con lettura diretta. Il JSON si carica con `json.load` senza errori e ha tutti i campi, più il campo `appunti`.

## In breve

I paesi del perimetro non pubblicano quasi mai i menù delle loro cene. Il solo filone che ha dato risultati è un'idea nuova: **le pagine di menustory.com dei presidenti francesi più vecchi (Loubet e Doumergue), già scaricate nel giro 4 ma mai lette per questo scopo**. Il giro 4 aveva usato solo le pagine da Auriol a Macron. In quelle due pagine ci sono i banchetti dei viaggi ufficiali in **Algeria (1903 e 1930) e in Tunisia (1903 e 1931)**, quando i due paesi erano territori francesi. Sono gli unici menù "di Algeria e Tunisia" trovati.

## Cosa c'è (paese = luogo del pasto; per i due viaggi coloniali il paese è quello del luogo)

| Paese | Data | Ospite | Piatti | Vini | Annate |
|---|---|---|---|---|---|
| Algeria | 26/4/1903 | Loubet (presidente francese), banchetto a Bône (Annaba) | 13 | 10 (Lafite 1874, Margaux 1893, Yquem 1890 e altri) | 3 |
| Tunisia | 27/4/1903 | Colazione di Loubet per il Bey di Tunisi | 11 | nessuno scritto | 0 |
| Algeria | 5/1930 (non datato) | Doumergue, cena al Palazzo di Mustapha, Algeri | 9 | 3 (Hospices de Beaune, Mumm) | 0 |
| Algeria | 5/5/1930 | Doumergue, banchetto delle Delegazioni finanziarie, Algeri | 10 | 6 (3 algerini, Sauternes 1922, Moillard 1919, Moët) | 2 |
| Algeria | 7/5/1930 | Doumergue, colazione alla prefettura di Costantina | 8 | 6 (5 algerini, spumante 1906) | 1 |
| Algeria | 7/5/1930 | Doumergue, cena a Costantina (Liceo) | 8 | 5 (4 algerini, Moët) | 0 |
| Algeria | 8/5/1930 | Doumergue, banchetto a Bône | 9 | 5 (4 algerini, Heidsieck) | 0 |
| Tunisia | 10/4/1931 | Doumergue, gran cena del Bey al Dar el-Bey | 9 | nessuno scritto | 0 |
| Tunisia | 11/4/1931 | Doumergue, banchetto alla Residenza di Francia (cuscus alla gazzella) | 10 | nessuno scritto | 0 |
| Tunisia | 13/4/1931 | Doumergue, colazione del comune di Sfax | 8 | 5 (Carthage bianco e rosso, Targui, Pommard, Heidsieck) | 0 |
| Tunisia | 16/4/1931 | Doumergue, colazione del comune di Biserta | 12 | 2 (Mornag bianco e rosso) | 0 |
| Libano | 22/2/2016 | Cena all'ambasciata di Francia a Beirut (ospite non indicato) | 6 | 2 (Bordeaux 2012 e 2010) | 2 |
| Francia | 3/5/2006 | Villepin a Matignon per il primo ministro tunisino Ghannouchi | 5 | 3 (Corton-Charlemagne 2000, Léoville-Poyferré 1999, Grand Siècle 1995) | 3 |
| Stati Uniti | 8/4/1969 | Nixon per re Hussein di Giordania (cena ristretta) | 4 | non scritti | 0 |

Totale: 14 menù, tutti con piatti; 10 con vini; 7 con vini algerini o tunisini (nomi veri di vini locali del periodo: Kébir, Tsmara, Targui, Staouëli, Carthage, Mornag).

## Cose da sapere prima di unire i dati

- **Stessa data, due menù**: il 7/5/1930 a Costantina ci sono una colazione e una cena (menù diversi). Non sono un doppione.
- **Paese**: per i viaggi in Algeria e Tunisia ho scritto come paese il luogo (Algeria, Tunisia), anche se l'ospite d'onore è il presidente francese e l'ospitante è spesso un comune o un residente francese. Il 10/4/1931 invece ospita davvero il Bey di Tunisi. Se si preferisce segnarli sotto "Francia", basta cambiare il campo `paese`.
- **Menù non datato**: la cena di Mustapha ha la data "1930-05" perché la carta dice "non datato" (il programma musicale è del 4 maggio).
- **Ghannouchi 2006**: il pranzo è a Parigi (Francia). L'ho tenuto perché l'ospite è tunisino e la data non era nel giro 4.
- **Beirut 2016**: affidabilità bassa, perché la fonte non dice chi era l'ospite né chi offriva.
- **Fonte**: tutte le voci francesi vengono da menustory.com (collezione privata, affidabilità media); i vini sono separati a mano nome per nome. Cantine e regioni dedotte dai nomi quando non scritte; "Targui" assegnato all'Algeria per il nome.

## Completamenti per voci già presenti (non nel JSON)

- **Francia, 14/10/1993, cena di Balladur per Rafic Hariri (Libano)**: nel giro 4 questa voce ha solo "Jus de Fruits" come vino. Sulla carta ci sono anche **Corton-Charlemagne** (senza annata), **Château Cos d'Estournel 1987** e **Comtes de Champagne Taittinger Rosé 1983**. Il programma del giro 4 si è fermato al succo di frutta. Sugli altri 16 menù con "jus de fruits" ho controllato quelli del perimetro: solo Hariri perde i vini (i due principi sauditi del 1981 e 1985 non avevano vini).
- **Giordania, Nixon-Hussein 8/4/1969**: se in futuro si legge l'immagine della carta (archives.whitehousehistory.org, Henry Haller Collection 1126479) si può controllare ordine delle portate e vini.

## Cercato senza risultato (e dove)

- **Giordania**: kingabdullah.jo e Jordan Times (nessun menù nelle notizie di cene per Norvegia, Italia, Obama, matrimonio del principe ereditario; kingabdullah.jo oggi non risponde), Blauw Bloed 2020 (visita norvegese: solo "frutti di mare e pesce"), royal-house.nl 2018 (nessun menù), banchetto di Stato di Amman con la Svezia 2022, cena a Erevan con Abdullah 2019 (solo un ristorante privato).
- **Tunisia**: TAP e presidenza non pubblicano menù; cene di Carthage per Mohammed VI 2014 e per Macron 2018: solo cronaca; Bourguiba alla Casa Bianca 1961 e 1968 (confermate le cene, nessuna carta online); Bourguiba all'Aia 1965-1971 e Juliana a Tunisi (articoli dell'archivio Delpher già scaricati dal giro 4: nessun menù nei primi 2000 caratteri letti).
- **Algeria dopo l'indipendenza**: Mattarella-Tebboune (Algeri 2021, Roma luglio 2025), Hollande 2012 (Palais du Peuple, Tlemcen), Chirac 2003, visita del sultano dell'Oman in Algeria (Oman Observer): solo cronaca, nessun menù.
- **Libia**: Gheddafi a Roma 2009 e 2010 (cena di gala a Tor di Quinto: nessun menù; pranzo al Quirinale con branzino ripieno e torta gelato, ma è una voce del Quirinale e non l'ho presa), Gheddafi a Parigi 2007 (nessun menù nelle pagine di menustory Sarkozy).
- **Libano, Iraq, Siria, Yemen, Palestina**: nessun menù locale. Per i menù francesi per ospiti libanesi, siriani, yemeniti e palestinesi (Hariri, Assad, Arafat) vedi giro 3 e 4; il pranzo di Giscard per il presidente dello Yemen del Nord (4-6/7/1977) è nelle cronache ma la carta non è nella pagina.
- **Kuwait, Bahrein, Qatar, Oman**: cene a Windsor 2010 (Qatar, banchetto a St George's Hall: royal.uk non pubblica il menù), 2026 (Oman: già nei dati); Madrid 4/11/2025 per il sultano dell'Oman: solo anteprima, menù senza carne di maiale e senza alcol (Hola, El Debate), nessun piatto vero; Kuwait alla Casa Bianca 12/7/1988 (pranzo Reagan per il principe ereditario: la scheda della White House Historical Association ha la carta solo in immagine); Kuwait alla Casa Bianca 11/12/1968: solo programma; Bundespräsident (Bellevue): nessun banchetto per questi paesi trovato.
- **Armenia**: la presidenza e Armenpress descrivono le cene di Stato di Sargsyan (Hollande 2014, Medvedev 2010), Sarkissian (Mattarella 2019, Zourabichvili 2019) e di Macron 2026 a Erevan, ma mai i piatti.
- **Georgia**: nessuna cena ufficiale con menù trovata (solo guide turistiche; Bush a Tbilisi 2005 ha cenato al ristorante, khinkali e kebab).
- **Uzbekistan, Kirghizistan, Tagikistan, Turkmenistan**: cercato in russo; l'unico menù è la cena di Akorda per Mirziyoyev (Astana, agosto 2024) che è già nei dati del giro 3 come Kazakistan.
- **Afghanistan**: cena di Kennedy per re Zahir Shah 5/9/1963: confermata, carta non online.
- **Aste**: la collezione Marguin (Millon, 2024, circa 4000 menù francesi) è sulla stampa senza elenco dei lotti per i paesi del perimetro.

## Fonti nuove utili

- **menustory.com, pagine di Loubet, Doumergue, Chirac, Hollande**: gli unici menù di Algeria e Tunisia. Le pagine di Lebrun, Millerand, Fallières, Sadi Carnot, Mac-Mahon e Doumer (lette in locale) non hanno altri banchetti nel perimetro.
- **White House Historical Association** (whitehousehistory.org e archives.whitehousehistory.org): schede dei menù della Casa Bianca; le carte in immagine non sono leggibili con la lettura del testo.
- **Ford Library**, guida "White House State Dinners 1974-76": ha le 4 cene per Hussein e Nouira (già nei dati) e una cartella (PDF di oltre 10 MB, non letto) per la cena del vicepresidente Ford per Hussein il 12-13/3/1974.

## Fonti bloccate (non aggirate)

- armenpress.am (403), slate.fr (403: articolo sui pasti ufficiali da Kennedy a Gheddafi), kingabdullah.jo (DNS non risponde), PDF Ford oltre 10 MB (troppo grande per la lettura).
- Non riprovati: Delpher, Gallica (blocchi del giro 4).

## Buchi da riprendere

1. Letture di immagini: carta del pranzo Reagan per il Kuwait (12/7/1988, Roland Mesnier Collection 1140684) e della cena Nixon-Hussein (Haller 1126479), con lettura da Opus o Sonnet.
2. Cena del vicepresidente Ford per Hussein, 12-13/3/1974 (PDF Ford, 0023/002302722).
3. Cena di Kennedy per Bourguiba (3/5/1961) e per Zahir Shah (5/9/1963), Johnson per Bourguiba (15/5/1968) e per l'emiro del Kuwait (11/12/1968): cercare nelle cartelle della Kennedy e Johnson Library e sui giornali dell'epoca (Evening Star su Chronicling America, di solito stampava i menù).
4. Cena Giscard per il presidente dello Yemen del Nord, luglio 1977: la carta non è sulla pagina di menustory.
5. Aste e collezioni di carte con ospiti del perimetro (Marguin/Millon: elenco dei lotti).
