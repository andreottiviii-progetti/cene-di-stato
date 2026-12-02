# Giro 4 – Europa storica (anni mancanti dei paesi europei ricchi), 2/12/2026

Sigla: europa_storica. Dati in `giro4_europa_storica.json` (40 menù, 25 vini in totale). Si rigenera con `giro4_europa_storica_build.py` (legge `giro4_europa_storica_dati1.py` … `dati5.py`). Controllo: `giro4_europa_storica_valida.py` (nessun problema; il JSON si carica con json.load).

Ricerche web (WebSearch) usate: 17 (più 2 rifiutate dal sistema per il filtro dei domini). Il resto è stato fatto aprendo pagine e interfacce pubbliche.

## In breve
- **Non è venuto il buco grosso**: il Regno Unito prima del 2000 resta quasi vuoto (2 voci). Le fonti inglesi che avrebbero i menù (Royal Collection Trust, Times, British Pathé, Telegraph) sono chiuse ai programmi o a pagamento; le case d'asta danno solo la data e il titolo del lotto, non le portate.
- **La miniera è stata la Biblioteca nazionale norvegese** (api.nb.no): i giornali digitalizzati si interrogano con l'interfaccia pubblica e il testo delle pagine arriva senza blocchi (gli articoli sono accessibili "da ovunque"). I giornali norvegesi descrivono molte galamiddag del Re: 17 menù (in Norvegia, nelle visite del Re all'estero e una a Holyrood) dal 1962 al 2010. Quasi mai citano i vini.
- **Delpher** ha dato 9 menù (6 con vini, quasi tutti con annate) del 1970-1989, poi ha bloccato (429). Il coordinatore ha chiesto di non riprovare: le ricerche rimaste sono elencate in fondo.
- **Pagine ufficiali della Casa reale svedese** (kungahuset.se): 9 menù di galamiddag dal 2013 al 2025, ma senza vini.
- Nessun menù con ospite italiano è stato trovato in questo giro (vedi "Ospite italiano").

## Tabella: paese ospitante e decennio
(menù / con piatti / con vini / con annate)

| paese | decennio | menù | piatti | vini | annate |
|---|---|---|---|---|---|
| Regno Unito | 1960 | 2 | 2 | 0 | 0 |
| Paesi Bassi | 1970 | 3 | 3 | 3 | 3 |
| Paesi Bassi | 1980 | 3 | 3 | 1 | 1 |
| Spagna | 1980 | 2 | 2 | 0 | 0 |
| Spagna | 2010 | 1 | 1 | 1 | 0 |
| Norvegia | 1970 | 1 | 1 | 1 | 1 |
| Norvegia | 1980 | 3 | 3 | 0 | 0 |
| Norvegia | 1990 | 8 | 8 | 1 | 0 |
| Norvegia | 2010 | 1 | 1 | 0 | 0 |
| Svezia | 1990 | 1 | 1 | 0 | 0 |
| Svezia | 2010 | 5 | 5 | 0 | 0 |
| Svezia | 2020 | 4 | 4 | 0 | 0 |
| Danimarca | 1990 | 1 | 1 | 0 | 0 |
| Finlandia | 1990 | 1 | 1 | 0 | 0 |
| Islanda | 1990 | 1 | 1 | 0 | 0 |
| Iugoslavia | 1970 | 1 | 1 | 1 | 0 |
| Suriname | 1970 | 1 | 1 | 1 | 1 |
| Messico | 2010 | 1 | 1 | 0 | 0 |
| **Totale** | | **40** | **40** | **9** | **6** |

Germania: nessuna voce (vedi sotto). Il paese è quello che ospita: le cene "di ricambio" offerte dal Re di Norvegia all'estero (Copenaghen 1991, Stoccolma 1992, Madrid 1983) sono sotto "Norvegia".

## Le scoperte migliori
1. **Paesi Bassi 1970, tre menù da Delpher.** Houphouët-Boigny (2/6/1970): sei portate in francese con Veuve Clicquot 1964, Pouilly-Fuissé 1964 e Château Nénin 1961. Tito (20/10/1970): champagne Veuve Clicquot 1964. Suharto: citato, testo non leggibile (non messo in JSON).
2. **Suriname, febbraio 1978**: la Regina Giuliana mangia "pom kip" e zuppe surinamesi, con sei vini francesi con annate (Chablis Moreau 1970, Bordeaux 1968, Sauternes 1968, Château Capet 1970 e Pommery brut). È una cena fuori dal giro europeo ma con piatti e vini alla pari.
3. **Norvegia, 2/7/1978**: cena di gala del governo per il 75° compleanno di Olav V, con la "carta dei vini" stampata il giorno prima: Château Tanesse 1974, un Mosella (Reiler vom Heißen Stein), uno spumante di Saumur e Champagne Lanson Brut. (OCR sporco: nomi da ricontrollare sulla pagina originale.)
4. **Spagna 1988**: il pranzo alla Moncloa per Elisabetta II con piatti di Arzak, cucinati senza aglio su richiesta degli inglesi.
5. **Norvegia 1999**: gala per Mandela (vino bianco sudafricano e rosso spagnolo, senza nomi) e per Göncz.

## Numeri per paese (voci nuove)
Norvegia 13, Svezia 10, Paesi Bassi 6, Spagna 3, Regno Unito 2, Danimarca 1, Finlandia 1, Islanda 1, Iugoslavia 1, Suriname 1, Messico 1. Germania 0, UE 0.

## Fonti nuove utili (con cosa contengono)
- **Biblioteca nazionale norvegese, API pubblica dei giornali**: `https://api.nb.no/catalog/v1/items?q=...&searchType=FULL_TEXT_SEARCH&filter=mediatype:aviser&filter=year:AAAA` per cercare; `.../items/<id>/contentfragments?q=...` per sapere in quali pagine compare la parola; `.../metadata/<id>/altos/<pagina>` per il testo OCR della pagina. Il filtro per anno funziona con `filter=year:AAAA` (non con fromDate/toDate). Solo i numeri con `accessAllowedFrom=EVERYWHERE`. Programma: `giro4_europa_storica_nb.py`. Licenza dei giornali di solito CC BY-NC-ND (uso non commerciale, senza modifiche): nel JSON ci sono solo i fatti (piatti, vini) e il link `https://www.nb.no/items/<id>`, non il testo.
- **Delpher (KB), SRU pubblica**, con il filtro per data nella forma `date >= "1970-01-01" and date <= "1970-12-31"` (le parole in AND). Il testo OCR si prende da `http://resolver.kb.nl/resolve?urn=<urn>:ocr`. Programmi: `giro4_europa_storica_delpher_cerca.py`, `..._delpher_testi.py`, `..._delpher_serie.py`.
- **kungahuset.se** (archivio notizie "aldre-nyheter" e "nyheter"): ogni pagina di statsbesök ha il menù in svedese; le pagine che ho aperto non citano mai i vini. URL tipo `https://www.kungahuset.se/arkiv/aldre-nyheter/AAAA-MM-GG-statsbesok-fran-<paese>---dag-1`.
- **Directo al Paladar** sul pranzo alla Moncloa 1988: `https://www.directoalpaladar.com/cultura-gastronomica/menu-que-se-sirvio-unica-visita-isabel-ii-a-espana-se-me-advirtio-que-su-majestad-era-muy-exigente-pastas`.
- **Hola** (cene di gala del Palazzo Reale 2015-2017, menù qualche volta, vini solo generici); **Quién** per la cena a Città del Messico del 2015.
- **Blog IWFS e Westgarth Wines**: menù della cena a Buckingham Palace per i Kennedy (5/6/1961); il blog Westgarth dice che i vini non furono resi noti.

## Cercato SENZA risultato (dove)
- **Regno Unito prima del 2000**: royal-menus.com (collezione privata: solo menù fino al 1924 visibili), British Pathé (403), Royal Collection Trust `rct.uk` (403 su tutte le pagine "menus" e "state-visits"; la pagina sulla cena giapponese del 1971 è solo una foto), case d'asta (Spink lotto 20025000673: 15 menù 1994-2000 senza testo; Noonans 344972 e Chiswick: 403 o pagina senza testo; un lotto dice "State Banquet … Presidente della Repubblica federale tedesca, Buckingham Palace, 20/10/1958" ma senza menù), Mandela 1996 (solo discorsi su polity.org.za), Akihito 1998 e Yeltsin 1994 (nessuna fonte). Wikipedia e Wikimedia Commons: nessun menù.
- **Germania 1950-2010**: cercate le visite di Elisabetta II (1965 Brühl/Berlino/Monaco, 1992, 2004) e i banchetti a Bellevue; trovate solo foto d'archivio (Landesarchiv Berlin: "tavola per il banchetto nella Eichengalerie di Charlottenburg, 27/5/1965"), discorsi (royal.uk, Zeughaus 2/11/2004) e pagine di agenda senza menù (Medvedev 8/11/2011, Qatar 2010). La stampa tedesca (Spiegel, Zeit, FAZ) è chiusa ai programmi e alla ricerca (403 o pagina che si disegna con JavaScript).
- **Spagna 1975-2015**: i banchetti di Palazzo Reale per Mexico (9/6/2014), Perù (7/7/2015), Israele (6/11/2017): pagine aperte, menù e vini non citati. Cena di El Pardo per Olav V (1983) solo annunciata. Il Casa Real non pubblica i menù.
- **Svezia**: nessun menù prima del 2012 (la pagina del 2012 per la Finlandia dà 404). Nessun vino in nessuna pagina.
- **Norvegia dalla fonte ufficiale**: kongehuset.no risponde 429 / controllo Vercel (non aggirato). Tutto viene dalla stampa.
- **Paesi Bassi**: koninklijkhuis.nl non pubblica menù (solo programma).
- **Ricerca "Italias president"** sui giornali norvegesi: nessun menù con ospite italiano (la ricerca era ancora a metà quando l'ho fermata, fino al 1961).

## Fonti bloccate o a pagamento (non aggirate)
Delpher (429, vedi sotto), kongehuset.no (429/Vercel), rct.uk (403), britishpathe.com (403), Noonans (403), Chiswick (verifica del browser), La Vanguardia hemeroteca (403, CloudFront), Zeit (403), Spiegel (ricerca in JavaScript, nessun risultato leggibile), riviste Reales Sitios di Patrimonio Nacional (verifica anti-bot BunkerWeb), Deutsche Digitale Bibliothek: la pagina di ricerca è vietata dal robots.txt (ho fatto per errore una richiesta a `/searchresults`, poi mi sono fermato; ho aperto solo schede singole). Il filtro della ricerca web ha rifiutato spiegel.de, zeit.de, faz.net, elpais.com.

## Ospite italiano
Nessun menù nuovo con un presidente della Repubblica italiano. Completamento per una voce già presente (sotto).

## Completamenti per voci esistenti
- **Svezia, 13/11/2018, Mattarella** (voce "solo piatti parziali"): il menù completo è sulla pagina ufficiale `https://www.kungahuset.se/arkiv/aldre-nyheter/2018-11-13-statsbesok-fran-italien---dag-1` (sala Karl XI:s galleri, ospiti: presidente e Laura Mattarella, kronprinsessan, Prins Daniel, Carl Philip, Sofia). Quattro portate: "Lätthalstrad gravad lax med äppelvariation, västervikssenapsdressing och kavringskrisp" (salmone marinato con mela, salsa di senape, cracker di pane scuro); "Smörbakad Hjälmaregös med fänkålscrème, ugnsbakad fänkål och beurre blanc med forellrom och gräslöksolja" (lucioperca del lago Hjälmaren al burro con crema di finocchio e beurre blanc con uova di trota); "Ugnstekt tjäder med bakad spetskål, picklade betor, potatispuré, stekt säsongssvamp och krämig svartvinbärssås" (gallo cedrone arrosto con cavolo, barbabietole sottaceto, purè, funghi, salsa di ribes nero); "Saltkaramell mousse med hjortronmylta, gräddglass och nougatkrisp" (mousse al caramello salato con marmellata di lampone artico, gelato alla panna e croccante di nocciole). Vini: la pagina non ne cita.
- **Norvegia, giro del Nord (Finlandia/Islanda)**: nelle voci del giro 3 e dell'area Nord manca ancora un'indicazione per l'Islanda e la Finlandia come paesi ospitanti nel decennio 1990; le due voci nuove (Helsinki 23/3/1993, Reykjavik 7/9/1992) si possono affiancare.
- **Regno Unito, Kennedy 1961**: se il giro 2 o l'area USA ha già una voce per la cena del 5/6/1961 a Buckingham Palace, i piatti dei due blog (IWFS, Westgarth) la completano: crema di piselli; sogliola con asparagi e olandese; sella di agnello inglese con fagiolini al burro; soufflé al Grand Marnier. IWFS dà anche vini per una cena di gala USA del 1961 (Gruaud-Larose 1955, Puligny-Montrachet Les Pucelles 1958, Dom Pérignon 1952) per Truman: pista per chi cura gli Stati Uniti (non verificata da me).
- Menustory.com (già segnalato dal giro 3) resta la pista per i menù di Macron e dei presidenti francesi con annate.

## Ricerche Delpher rimaste da fare (blocco 429 non aggirato)
Il blocco è arrivato dopo troppe richieste ravvicinate (mie, in 6 processi in parallelo, e di un altro agente): errore mio, da non ripetere. Da rifare con una sola richiesta alla volta e 4 secondi di pausa (`giro4_europa_storica_delpher_serie.py out.json` fa proprio questo e si ferma dopo 3 errori; le query sono già dentro):
1. `galadiner and menu and wijnen` a finestre di 3 anni dal 1953 al 1995.
2. `staatsbanket and menu and champagne`, `diner and menu and Chateau and koningin`, `staatsbezoek and diner and champagne and menu`.
3. Banchetti all'estero visti dalla stampa olandese: `galadiner and Buckingham`, `galadiner and Bonn and menu`, `galadiner and Madrid and menu` (promettente per Regno Unito, Germania e Spagna: la stampa olandese riportò i menù degli ospiti della regina Giuliana).
4. Articoli già trovati ma con testo OCR troncato (Suharto, 3/9/1970, `KBPERS01:002876004:mpeg21:a00065`): rileggere l'articolo intero dall'interfaccia di Delpher.
Gli URN dei risultati utili sono in `grezzi/giro4_europa_storica/nl*.json`.

## Altre ricerche NB da completare (sono lente: circa 1 minuto per anno)
Non finite, fermate per tempo: `gallamiddag menyen kongeparet` (arrivata al 1986), `festmiddag Slottet menyen` (1956), `Italias president statsbesøk gallamiddag` (1976). I risultati parziali sono in `grezzi/giro4_europa_storica/nb8.json`, `nb9b.json`, `nb10.json`; il programma riprende da dove si è fermato (salta i numeri già salvati). Le stesse ricerche per Svezia e Danimarca non esistono: i giornali svedesi e danesi digitalizzati sono liberi solo per i secoli passati.

## Come leggere il campo "paese"
È il paese che ospita la cena (dove sta il padrone di casa). Per le cene di ricambio fuori casa ho messo il paese del Re che ospita (es. Norvegia per la cena di Harald V a Copenaghen) e il luogo reale nel campo "luogo".

## Prudenze
- Nessuna pagina è stata scaricata in blocco; richieste a NB e Delpher una alla volta (1-4 secondi di pausa). Nessun blocco aggirato.
- Le date marcate "dedotta" derivano da "ieri sera" negli articoli e vanno riconfermate se servono al giorno esatto.
- Molte voci sono "media": una sola fonte (un articolo di giornale letto per intero ma con testo OCR a volte sporco). Quelle "bassa" sono la cena di El Pardo 1983 (solo annuncio), il pranzo di Siviglia 1988 (Wikipedia senza fonte) e il risultato dei nomi OCR dei vini del 1978.
