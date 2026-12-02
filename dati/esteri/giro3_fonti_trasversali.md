# Giro 3, sigla fonti_trasversali: rapporto

File dei dati: `giro3_fonti_trasversali.json` (165 menù, JSON valido). Programmi: `giro3_fonti_trasversali_dati1.py` ... `dati5.py` (i dati) e `giro3_fonti_trasversali_scrivi.py` (li unisce, toglie i doppioni con gli altri file per paese+data, controlla il JSON). Si possono rilanciare: `python -I giro3_fonti_trasversali_scrivi.py`.

Ricerche web usate: 22 su 30. Il resto del lavoro è fatto aprendo pagine (WebFetch) e leggendo due immagini di menù a mano.

## In sintesi
- La scoperta grossa è **menustory.com** (Yves Françoise): un sito con le pagine "A la table du Président ..." che trascrive, presidente per presidente, i pasti ufficiali francesi per capi di Stato e sovrani stranieri dal 1900 a oggi, **con i vini e le annate**. Ho messo dentro 128 menù francesi (1896-2024), 123 con vini e 113 con annate. Nessun altro file li aveva.
- Seconda scoperta: i menù del **Cremlino sovietico** (9 menù, 1966-1988) dal New East Digital Archive. Solo piatti, nessun vino.
- Terza: **royal-menus.com** (menù di corte 1845-1935). Quasi tutti solo piatti. Qui ne ho messi quelli non ancora presi dagli altri.
- I cataloghi d'asta e i musei grossi (Millon, Drouot, Gazette Drouot, Interencheres, Royal Collection, DigitaltMuseum, Nobel) rispondono 403 al mio accesso, oppure mostrano il lotto senza trascrivere il menù.

## Menù per paese (piatti, vini, annate)

| Paese | Menù | Con vini | Con annate |
|---|---|---|---|
| Francia (pasti per ospiti stranieri) | 128 | 123 | 113 |
| Unione Sovietica | 9 | 0 | 0 |
| Regno Unito | 6 | 1 (Guildhall 1950) | 1 |
| Russia | 5 | 2 (champagne e punch senza marca) | 0 |
| Austria-Ungheria | 3 | 1 (champagne senza marca) | 0 |
| Germania | 2 | 0 | 0 |
| Nauru, Taiwan, Egitto, Polonia, Paesi Bassi, Portogallo, Monaco, Etiopia, Grecia, Vaticano, Svezia, Belgio | 1 ciascuno | Taiwan, Monaco, Belgio hanno una bevanda o un vino | 0 |

Per la Francia: 1896-1912 (Faure, Loubet, Fallières) 21 menù; 1927-1939 (Doumergue e Lebrun, con la visita dei sovrani britannici del luglio 1938 in quattro pasti) 8; dopoguerra Coty 2 (Auriol 1950 è a Londra, sotto Regno Unito); de Gaulle 7; Pompidou 14; Giscard 17; Mitterrand 25; Chirac 14; Sarkozy 11; Hollande 4; Macron 5. Il tipo del vino (rosso, bianco, champagne, dolce, liquore) è dedotto dal nome da un programma: la cantina compare nel nome ma il campo `cantina` è quasi sempre vuoto.

## Cosa vale di più (da guardare per primi)
1. **Francia, 21 luglio 1938, colazione a Versailles per Giorgio VI**: 14 vini con annata, tra cui Mouton 1918, Latour 1904, Yquem 1921 e sei champagne (Pommery 1895 per l'anno di nascita dei sovrani). Letto sull'immagine del supplemento di Paris-Soir, non solo dalla pagina.
2. **Francia, 6 ottobre 1896, Eliseo per Nicola II**: Yquem 1876, Lafite 1875, Clos Vougeot 1874.
3. **Francia, 1903-1909**: re d'Italia Vittorio Emanuele III a Versailles (15/10/1903, 16/10/1903) e Loubet a Roma (27/4/1904, Palazzo Farnese). Interessano per il confronto con il Quirinale.
4. **Francia, 21 novembre 2012**: Napolitano all'Eliseo (Suduiraut 1996, Léoville Las Cases 1995, Bruno Paillard 2002). Ospite italiano.
5. **Kremlino 1966-1988**: nove menù per Hassan II, Tito, Nasser, Sadat, Castro, Nixon, re Baldovino, Kissinger e Reagan.

## Per tipo di fonte: cosa offre e quanto è ricco

**1. Cataloghi d'asta** (Millon-Marguin 2024, Gazette Drouot, Interencheres, Drouot, Hermitage Fine Art, Vinterior, Invaluable)
- Millon, Gazette Drouot, Interencheres, Vinterior, Royal Collection: 403 sulle pagine dei lotti. Nessun menù letto.
- Hermitage Fine Art (lotto 218, 2018) apre, ma scrive solo che esiste il menù della colazione del 23/5/1902 sul Montcalm per Nicola II: non lo trascrive. Il menù di quella colazione l'ho preso da menustory.
- Stampa sulla vendita Marguin (ORF, FMT, Connexion, Gault&Millau): niente piatti né vini. La fonte vera per i menù Marguin resta il catalogo a mano, o gli articoli Slate (403 per me) e Le Figaro.
- Valutazione: povero per via web. Utile solo per sapere che un menù esiste e chi lo possiede.

**2. Wikimedia Commons**
- Le categorie "State dinners" hanno 7 sottocategorie (Cina 21 file, Israele 5, Giappone 8, Paesi Bassi 58, Taiwan 32 + 16 sottocategorie, Regno Unito 5, USA 204) ma quasi tutte sono foto di cene, non di cartoncini.
- Cartoncini veri trovati: **Nauru 25/3/2019** (letto, nel file) e **Taiwan-Niger 3/6/1994** (letto, nel file). In più il menù del G20 Hangzhou 2016 (Cina, già nei dati). "Banquet menus": 19 file, solo il cartoncino di Nauru è di Stato.
- Le 16 sottocategorie dei banchetti di Taiwan 2016-2026 sono foto dell'Ufficio del Presidente: ne ho aperta una (San Vincenti 2019) e non c'è il menù.
- Valutazione: poco, ma i due cartoncini sono belli e con licenza libera. Dove scavare: sottocategorie Taiwan 2022-2026 (Palau, Guatemala, Tuvalu, Eswatini 2026-10-09), da scorrere a mano per vedere se c'è la foto del cartoncino.

**3. Musei e biblioteche**
- NYPL "What's on the menu?": il mio indirizzo di ricerca dà 404 (il sito è cambiato): non letto.
- DigitaltMuseum: 403. Europeana: la ricerca "state banquet menu" dà zero risultati. Papers Past: pagina vuota (serve JavaScript).
- BnF / Archives diplomatiques, collezione Roger Braun (menù diplomatici 1930-39, cote 504QO): schede con data, serie e immagine, **senza testo** e con accesso da autorizzare.
- London Museum, Deutsche Digitale Bibliothek, Staatsbibliothek Berlin: schede con data e occasione, menù non trascritti (il PDF dei menù della Staatsbibliothek dà 404 al mio accesso).
- Royal Collection Trust (storie "The Grand Service", per esempio il banchetto di Edoardo VII per Vittorio Emanuele III, Windsor, novembre 1909): 403.
- Nobel (nobelprize.org/ceremonies/menus, menù con vini dal 1901): 403 per me, ma sono menù ricchi: da leggere a mano se interessa un confronto con una cena in presenza dei reali svedesi (non è cena di Stato).
- Valutazione: i cataloghi dicono che i menù esistono ma raramente li scrivono. Si salva solo ciò che ha immagini aperte.

**4. Club des Chefs des Chefs e chef di palazzo**
- Il club (cuochi dei capi di Stato, fondato nel 1977 da Gilles Bragard) non pubblica menù. Articoli generici (Planète Grandes Écoles, Gault&Millau) dicono che i cuochi si sentono prima di ogni cena per allergie e divieti. Nessun menù preciso.
- Una ricerca ha dato il Versailles del 1938 e ho scoperto lì menustory (vedi sopra).

**5. Cantine che scrivono "servito alla cena di Stato"**
- Ottime per USA e Regno Unito (Decanter, The Drinks Business, Hopkins, Iron Horse, Ridge, Ridgeview), ma quei paesi sono già coperti dagli altri.
- Nuovi trovati: **Mercosur 28/6/2012** (cena in cantina, Blend Presidencial Escorihuela Gascón, poi risultato già presente da altro agente) e **Belgio, visita di Stato in Francia, 15/10/2024** (cena dei sovrani belgi al Centre Pompidou con le bollicine belghe Le Chant d'Eole; il comunicato non dà piatti).
- Cercato **senza risultato**: cantine georgiane, armene, moldave, bulgare, croate; cantine sudafricane, australiane, neozelandesi, cilene; cantine austriache (Hofburg) e svizzere (Bundeshaus). Le ricerche restituiscono sempre USA e Regno Unito: servono ricerche in lingua locale e nelle riviste di settore di quei paesi.
- Spagna 2025: la manzanilla "Minuto" servita alla cena di Stato con l'ONU a Siviglia (10/7/2025, vinetur.com): non ho messo il menù perché l'articolo non lo scrive.

**6. Siti di archivio con menù trascritti (la vera ricchezza)**
- **menustory.com**: oro. Le pagine per presidente (Faure, Loubet, Fallières, Poincaré, Millerand, Doumergue, Lebrun, Auriol, Coty, de Gaulle, Pompidou, Giscard, Mitterrand, Chirac, Sarkozy, Hollande, Macron) hanno menù trascritti e, per i più vecchi, anche i vini dai giornali (Le Figaro) quando non sono sul menù. Pagine "Menus Etrangers" per paese: poche voci di Stato (Spagna 1902, Egitto 1925, ecc.).
- **royal-menus.com**: circa 70 menù di corte 1845-1935 con spiegazione dei piatti; **quasi mai i vini**. Aperte e messe: Austria-Ungheria 1887, 1891 e 1896; Russia 1896, 1911, 1913, 1914; Regno Unito 1874, 1897, 1903 (menustory), 1913; Egitto 1896; Germania 1890, 1906; Portogallo 1903; Paesi Bassi 1907; Monaco 1890 (**ha tre vini**); Etiopia 1935; Vaticano 1903; Svezia 1897 e altri. Diritti riservati al collezionista: ho messo solo i dati.
- **New East Digital Archive**: nove menù del Cremlino 1966-1988, solo piatti.
- **TASS**: ricevimento del 9 maggio 2025 a Mosca (80° della Vittoria): menù e "vini della Crimea e del Kuban", senza etichette (messo, affidabilità media: fonte di Stato).

## Paesi e fonti cercati SENZA risultato
- Austria (Hofburg, Bundespräsident): nessun menù con vini nelle ricerche in tedesco.
- Svizzera: l'EDA elenca le visite di Stato 1990-2025 (PDF `eda.admin.ch/.../Staatsbesuche 1990 bis 2025 in der Schweiz.pdf`) ma non i menù. SRF racconta che sotto il Von Wattenwyl-Haus ci sono circa 1200 bottiglie di 15 cantoni per i ricevimenti.
- Persepoli 1971: nel file Iran dell'altro agente la voce è già più ricca della mia; la mia è stata scartata come doppione.
- Cremlino 1972 (Nixon): menù non trovato. Biblioteca Nixon, almanacco del 22/5/1972, da provare.
- Giappone prima del 1945: nessuna fonte con vini e marche (cercato in giapponese); le tracce sono i lavori dell'Università Gakushuin sulla storia della cena di corte (Nagasako Minako) e la storia dei ristoranti che servivano la corte.

## Doppioni scartati (già presenti negli altri file)
Taiwan 2024-05-20, Regno Unito 1902-08-20, Thailandia 1910-01-27, Giappone 1904-05-26 e 1925-11-14, Iran 1971-10-14, Mercosur 2012-06-28.

## Dubbi e limiti
- Le voci di menustory su Mitterrand, Chirac, Sarkozy, Hollande e Macron e su de Gaulle, Pompidou, Giscard le ho lette da un riassunto della pagina, non copiate dalle immagini; per Lebrun 1938 ho letto io l'immagine del programma di Paris-Soir (tre menù) e le due letture non coincidono del tutto sui vini del Quai d'Orsay (nota nella voce).
- Ospitante e ospite: dove la pagina non nomina chi offre il pasto l'ho scritto nel campo e nelle note ("ospitante non scritto"); per i pasti offerti dal primo ministro o dal ministro degli Esteri ho dato il nome, non quello del presidente.
- Alcuni ospiti non sono capi di Stato (principi ereditari, un governatore, il segretario di Stato Kissinger a Mosca): segnato nelle note.
- Data dubbia: Cremlino 23/6/1973 per Nixon (Breznev era negli USA quel giorno: il pasto vero non è chiaro), Cremlino 1966-71 dove la fonte scrive Krusciov come ospitante (deposto nel 1964).
- Nel file ci sono menù con soli piatti e con soli vini: contano alla pari, come da mandato.

## Buchi da riprendere (in ordine di rendimento)
1. **menustory.com, altre pagine mai aperte**: Louis-Napoléon, Mac-Mahon, Grévy, Carnot, Faure (oltre la cena del 1896), Poincaré, Millerand, Deschanel, Doumer, il periodo 1940-1947; la parte di Loubet dopo il 30/11/1905 (la pagina si è fermata lì); Fallières con le immagini; le pagine "Menus Etrangers" di Allemagne, Belgique, Brésil (1907), Chine (1972), Etats-Unis (1939), Finlande (1937), Irlande, Israël, Pays-Bas (1969), Pologne (2011), Monaco (1978), Europe (2005).
2. **menustory.com, menù solo in immagine** (lì sono leggibili da me, come ho fatto per il 1938): Lebrun 1932-39 con circa 25 eventi con scansioni del Figaro (per esempio 4/7/1937, 8/3/1939, 4/6/1939, 9/7/1939); Edoardo VII all'Eliseo il 3/5/1906; il libretto Pommery con i pranzi del re dei Belgi (12/10/1938) e dei sovrani britannici (22/3/1939).
3. **de Gaulle, Pompidou, Giscard**: le pagine hanno altri pasti senza vini sul menù e quelli per capi di governo: non messi.
4. **royal-menus.com**: pagine non aperte come Churchill/Kaiser (messa), Guglielmo I a Ems 1879, Edoardo VII (Irlanda 1907, Derby), Maria Pia 1899, Poincaré a Pietroburgo (aperta), incoronazione Giorgio VI 1937, Alfonso XII 1885.
5. **Taiwan**: sottocategorie Commons dei banchetti 2016-2026 per cartoncini veri; la fonte buona sul 2024 (insediamento) è Foreign Policy, già usata dall'altro agente.
6. **Nobel**: menù con vini dal 1901, fonte ricchissima ma non di Stato.
7. **Catalogo Marguin (Millon, 31/5/2024)**: da leggere a mano su Millon.com o chiedere il catalogo.
8. **Le Figaro e Le Temps su Gallica**: per i pasti ufficiali francesi fino al 1940 riportano i vini quando il menù non li stampa (esempio: 1901). Non provato per il blocco anti-bot sulle ricerche.
