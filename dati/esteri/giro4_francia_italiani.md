# Giro 4, area "francia_italiani": rapporto (2/12/2026)

Cercavo due cose: i menù offerti ai presidenti della Repubblica italiana in visita all'estero, e i buchi della Francia (Eliseo 1950-2020). Per la prima parte il risultato è quasi vuoto; per la seconda c'è stata una miniera: il sito menustory.com.

## In breve
- **167 voci nuove** in `giro4_francia_italiani.json` (167 con i piatti, 165 con i vini, 473 vini in tutto, 160 voci con almeno un'annata). Il file si carica con `json.load`.
- **La scoperta grossa è menustory.com** (collezione privata di carte di menù ufficiali, con trascrizione del testo, piatti e vini con annata). Ha una pagina per ogni presidente francese, da Auriol a Macron. Il terzo giro aveva già preso da lì solo le cene di Stato più evidenti; io ho letto tutte le pagine e aggiunto 158 voci francesi non ancora presenti. `robots.txt` del sito dice "Allow: /", ho scaricato 20 pagine con una richiesta ogni 2 secondi.
- **Menù per ospiti italiani trovati**: 4 pranzi/cene dell'Eliseo per capi di governo italiani (Colombo e Moro 1971, Spadolini 1981, Fanfani 1987, Berlusconi 2010) e **un pranzo a Roma per il presidente francese Coty (11/5/1957) con tre vini italiani con annata** (cena in Italia, fonte estera).
- **Menù per presidenti della Repubblica italiana all'estero: nessuno trovato** (vedi l'elenco sotto). Le corti e le presidenze pubblicano i discorsi, non i menù.

## Numeri per paese (voci nuove)
| paese che ospita | menù | con piatti | con vini | con annate | vini |
|---|---|---|---|---|---|
| Francia | 158 | 158 | 157 | 153 | 442 |
| Germania | 2 | 2 | 2 | 2 | 6 |
| Regno Unito | 2 | 2 | 2 | 2 | 10 |
| Grecia | 1 | 1 | 1 | 1 | 3 |
| Italia (pranzo per Coty, fonte estera) | 1 | 1 | 1 | 1 | 4 |
| Iugoslavia | 1 | 1 | 1 | 0 | 4 |
| Unione Sovietica | 1 | 1 | 1 | 1 | 4 |
| Marocco | 1 | 1 | 0 | 0 | 0 |
| **Totale** | **167** | **167** | **165** | **160** | **473** |

Per decennio (data del menù): 1950: 4, 1960: 19, 1970: 47, 1980: 28, 1990: 24, 2000: 20, 2010: 20, 2020: 5. Quindi gli anni "scarsi" della Francia (1950-60) passano da 15 a circa 34 voci.

Cosa c'è dentro la Francia:
- Pranzi e cene dell'Eliseo, di Versailles (anche "Choose France" 2020-2023), di Rambouillet, Fontainebleau, Chambord e del Quai d'Orsay, dal 1958 al 2023.
- Ospiti: Brandt, Heath, Brežnev (1971), Kiesinger, Schmidt (1977 e 1978), Callaghan, Kohl, Trudeau, Peres, Arafat, Salinas, Hariri, Lee Kuan Yew, Zapatero, Merkel, Schröder, Juncker, Santer, Putin e altri.
- Anche pasti "di Stato" fuori dalla Francia con il presidente francese: Varsavia 1996 (Chirac), Montevideo 1987, Papeete 1990, due voli Air France di Mitterrand e Chirac con vini veri (Ungheria 1990, La Réunion 1996), Rodi 1988 (Consiglio europeo, vini francesi), Guildhall di Londra (1976 e 1984), Casablanca 1988 (cena di Hassan II, senza vini), Würzburg 1980 (vini tedeschi con annata), Parigi 1990 (ambasciata di Germania).

## Visite e cene con ospite italiano controllate
| visita | esito | dove ho guardato |
|---|---|---|
| Pranzo per Colombo e Moro, Eliseo, 29/1/1971 | **trovato**: piatti e 3 vini con annata (Chevalier-Montrachet 1962, Ausone 1957, Mumm Cordon Rouge 1964) | menustory (Pompidou) |
| Pranzo per Spadolini, Eliseo, 19/11/1981 | **trovato**: Sancerre 1978, Beaune Bouchard 1971, Philipponnat 1975 | menustory (Mitterrand) |
| Cena per Fanfani, Eliseo, 20/5/1987 | **trovato**: Chablis 1er cru Montée de Tonnerre 1985, La Lagune 1978, Bollinger RD 1976 | menustory (Mitterrand) |
| Pranzo per Berlusconi, Eliseo, 9/4/2010 | **trovato**: cannelloni al foie gras, saltimbocca; un solo vino, Château Plain-Point 2006 | menustory (Sarkozy) |
| Pranzo a Roma per Coty (visita di Stato in Italia 9-13/5/1957), Palazzo Braschi, 11/5/1957 | **trovato**: menù in italiano; Lacrima d'Arno Melini 1950, Bardolino Bolla 1947, Spumante Martini Riserva Montelera 1950 | menustory (Coty) |
| Napolitano a Parigi, 21/11/2012 | già presente (3 vini); la carta di menustory conferma tutto (vedi completamenti) | menustory (Hollande) |
| Segni a Parigi, 19-21/2/1964 (gala all'Eliseo) | **non trovato**: nessun menù né vino; la visita è documentata (pranzo e gala all'Eliseo) ma non il menù | menustory, Delpher, ricerca web |
| Leone nei Paesi Bassi, 23-26/10/1973 (galadiner al Palazzo reale di Amsterdam) | **non trovato**: letti 6 articoli di giornale olandesi (ANP, NRC, Het Parool e altri): parlano del galadiner ma non scrivono il menù | Delpher |
| Regina Beatrice in Italia, 26-28/3/1985 (cena al Quirinale di Pertini; cena in Italia, fonte estera) | **non trovato** nei 6 articoli letti | Delpher |
| Mattarella a Berlino, 27/9/2024 (Staatsbankett al Castello di Bellevue) | **non trovato**: solo discorso e programma | bundespraesident.de, ricerca web |
| Mattarella a Stoccolma, 13/11/2018 | già presente con 3 piatti; nessun vino in nessuna fonte (royalcentral: salmone, formaggi, mousse al caramello salato) | royalcentral, royalportraitsgallery |
| Mattarella a Madrid, 16/11/2021 | nessun vino pubblicato in nessuna fonte aperta | ricerca web |
| Mattarella a Tokyo, marzo 2025 | era un pranzo di corte in formato ridotto; nessun menù | ricerca web (MOFA) |
| Mattarella a Pechino, 8/11/2024 (banchetto nella Grande Sala del Popolo) | **non trovato**: solo la notizia dell'evento e il discorso | ricerca web (cinese) |
| Ciampi a Buckingham Palace, 15/3/2005 | già presente (fonte di tifosi); la pagina di royal.uk ha solo il discorso, non il menù | royal.uk |
| Cene alla Casa Bianca per ospiti italiani (Segni, Moro, Saragat, Leone, Pertini, Cossiga, Scalfaro, Prodi...) | piatti già noti; **nessun vino** nella pagina di whitehousehistory.org. Nuovo: Prodi 6/5/1998 (non presidente della Repubblica) | whitehousehistory.org |
| Niinistö (Finlandia) a Roma, 23-24/10/2023 (cena al Quirinale, fonte estera) | **non trovato**: la presidenza finlandese pubblica solo il discorso | presidentti.fi |
| Gronchi, Einaudi, Saragat, Pertini, Cossiga, Scalfaro: visite di Stato all'estero | cercati nei titoli di Delpher e con ricerche web: nessuna pagina con il menù | vari |

Non ho trovato una lista completa delle visite di Stato all'estero dei presidenti italiani: Wikipedia italiana non ne ha una e quirinale.it ha solo i "diari" in PDF (archivio.quirinale.it), che danno date e programmi, non i menù.

## Fonti nuove utili
- **menustory.com**, pagine per presidente (testo trascritto con piatti e vini, spesso con annata e produttore):
  - https://www.menustory.com/a_la_table_des_presidents_de_bonaparte-a-notre-president.html (indice)
  - es. Coty: https://www.menustory.com/a_la_table_du_president-rene-coty.html ; Mitterrand: https://www.menustory.com/a_la_table_du_president-francois-mitterrand.html ; Giscard: https://www.menustory.com/a_la_table_du_president-valery-giscard-destaing.html
  - Le pagine dei "menù esteri" (Inghilterra, Belgio, ecc.) hanno quasi solo menù di ville, ambasciate e congressi: nessuna cena di Stato nuova.
- **Delpher** (Koninklijke Bibliotheek, interfaccia SRU) conferma di essere la fonte giusta per i galadiner olandesi; per gli ospiti italiani ha dato i titoli giusti ma non il menù.
- **bundespraesident.de** e il **Bulletin der Bundesregierung** (bundesregierung.de): pubblicano discorsi e programmi dei Staatsbankett, mai i menù.
- **whitehousehistory.org/italian-state-dinners-at-the-white-house**: piatti di 15 cene alla Casa Bianca per italiani (nessun vino).

## Fonti bloccate
- **Gallica (BnF)**: risponde con la pagina di Cloudflare ("Attention Required"); lasciata stare.
- **e-newspaperarchives.ch** (archivio svizzero): Cloudflare con prova da browser, anche per `robots.txt`; lasciato stare.
- **Library of Congress / Chronicling America**: 403.
- **Delpher**: dopo circa 100 richieste in una decina di minuti ha risposto 429 (troppe richieste) e non ha più riaperto in un'ora, anche a ritmo lento: dopo il blocco ho fatto ancora 3 richieste di prova (tutte 429), che possono averlo allungato; ora non ritento più. **Da riprovare un'altra volta, dopo l'avviso del coordinatore sul blocco di circa 50 minuti**, con le ricerche già pronte nel programma `giro4_francia_italiani_delpher_scan.py` (esempio: `quirinaal and galadiner and menu`, `eisenhower and quirinaal and diner`, `kennedy and quirinaal and diner`, `beatrix and quirinaal and diner`). Servono per le cene del Quirinale viste da giornali olandesi.
- **lbj.artifacts.archives.gov**: 403.
- **lemonde.fr**: il motore di ricerca non lo apre.
- **ANNO** (Austria): non interrogabile da programma (già noto).
- Non provati: Retronews, Europeana (un tentativo con la chiave pubblica di prova: 0 risultati utili).

## Completamenti per voci già presenti
- **Napolitano all'Eliseo, 21/11/2012** (già presente con 3 vini): la carta di menustory ha anche i piatti: millefoglie di foie gras con verdure e confettura di pomodoro; filetto di sogliola, duxelles di porcini, crumble di mimolette; stufato di porri con prosciutto di Bayonne; formaggi; dolce "Le soleil d'hiver". Vini confermati: Château Suduiraut 1996, Château Léoville Las Cases 1995, Champagne Bruno Paillard 2002. Tra gli invitati: Monica Bellucci, Carole Bouquet, Claudia Cardinale, Lionel Jospin. Fonte: https://www.menustory.com/a_la_table_du_president-francois-hollande.html
- **Macron: i tre menù segnalati dal terzo giro.** 6/7/2018 Qatar: già presente (4 vini nella carta di menustory contro i 3 dei dati; la differenza è probabilmente il succo di frutta, da controllare a mano). 4/7/2019 Quai d'Orsay: **aggiunto** (cena dei ministri dello sviluppo del G7: Puligny-Montrachet 2012, Haut-Bailly 2006). 31/10/2017 Strasburgo: **aggiunto** (pranzo repubblicano per i "grandi eletti": Pinot Gris Barriques 2015 Ostertag, Pinot Noir Cuvée Tradition 2015 Fritsch).
- **Un fatto nuovo, senza menù**: Steinmeier in visita di Stato in Francia 8-9/10/2026 con banchetto di Stato all'Eliseo (Bulletin der Bundesregierung del 10/10/2026): data non ancora in copertura, menù non pubblicato.
- Per altri 30 pranzi dell'Eliseo già presenti (giro 3) il conteggio dei vini della carta supera di uno quello dei dati: nella maggior parte dei casi è un "jus de fruits" nell'elenco bevande, non un vino; non è un errore dei dati.

## Come sono state costruite le voci menustory (e dove diffidare)
- Il testo delle pagine è stato diviso per data e confrontato con la copertura: ho tenuto solo le date non ancora presenti. Per ogni carta un programma separa i piatti dai vini (i vini sono in coda, con annata) e riconosce tipo, regione e, quando c'è, il produttore tra parentesi. La separazione è stata controllata a campione e a mano per i casi strani (carte con vini mescolati ai piatti, voli Air France, menù stranieri); **resta qualche errore possibile** (un piatto che sembra un vino o il contrario). Per questo l'affidabilità è "media".
- Tipo e regione dei vini sono dedotti dal nome (liste di châteaux e appellazioni): dove non erano riconoscibili il tipo è `non_noto`. Il campo `cantina` è vuoto quando la carta non scrive il produttore.
- Le traduzioni tra parentesi sono **parziali** (solo il primo ingrediente riconosciuto, es. "Selle d'agneau Vert-Pré (sella d'agnello)").
- L'ospitante è il presidente della pagina quando la carta dice solo "Palais de l'Elysée" (lo scrivo nel campo); per le cene del Quai d'Orsay senza ospitante la carta non lo dice.
- Un caso da verificare: la cena offerta da Kosygin a de Gaulle è datata 2/10/1966 dalla pagina, ma il viaggio di de Gaulle in URSS fu dal 20/6 al 1/7/1966; nel JSON ho scritto solo "1966". Un altro: la cena del 8/5/1956 "in onore di Coty" con piatti e vini jugoslavi (dove si svolse non si sa).
- **Tralasciati di proposito** (si possono ricavare dalle pagine): pranzi di caccia presidenziale a Rambouillet e Chambord, pranzi del primo ministro a Matignon, pranzi di Assemblea, Senato, prefetture e città, "déjeuners intimes" di Giscard, e circa 20 pranzi interni dell'Eliseo per categorie (Conseil constitutionnel, magistrati, rettori, parlamentari, militari, squadra di rugby, ecc.). Restano le cene e i pranzi per ospiti stranieri, vertici, ricevimenti con il corpo diplomatico, Parlamento, governo e ufficiali.

## File e programmi
| file | cosa fa |
|---|---|
| `giro4_francia_italiani.json` | le 167 voci |
| `giro4_francia_italiani_build.py` | unisce dati1 (a mano, vuoto) e dati2 e scrive il JSON |
| `giro4_francia_italiani_dati2.py` | le 167 voci (generate dal programma qui sotto) |
| `giro4_francia_italiani_menustory_scarica.py` | scarica le pagine di menustory (1 richiesta ogni 2 s) |
| `giro4_francia_italiani_testo.py`, `_menustory_blocchi.py`, `_menustory_parse.py`, `_menustory_voci.py` | trasformano le pagine in blocchi per data, poi in voci |
| `giro4_francia_italiani_vini_lib.py`, `_gloss.py` | riconoscimento dei vini; traduzione parziale dei piatti |
| `giro4_francia_italiani_delpher_cerca.py`, `_delpher_scan.py`, `_leggi.py` | ricerche e lettura di Delpher |
| `giro4_francia_italiani_dati1.py` | voci a mano (per ora vuoto) |

Pagine scaricate: `grezzi/giro4_francia_italiani/` (html, txt, blocchi.json, menustory_cand.json).

## Ricerche
- Ricerche web (WebSearch): **14** (13 con risultati, 1 rifiutata dal sistema).
- Pagine aperte con WebFetch: 10. Interrogazioni di Delpher, Europeana, Gallica, Library of Congress ed e-newspaperarchives.ch fatte con programmi, non contate come ricerche web.
