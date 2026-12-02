# Giro 5 - Europa (paesi nuovi), 2/12/2026

Dati in `giro5_europa.json` (7 menù). Costruito da `strumenti/giro5_europa_build.py` (si possono aggiungere voci e rilanciare). Strumenti di ricerca: `giro5_europa_anno.py`, `giro5_europa_anno_snip.py`, `giro5_europa_anno_img.py` (ANNO), `giro5_europa_commons.py` (Wikimedia Commons, bloccato da 429 con il programma). Ricerche web usate: 18 su circa 30; il resto è ricerca testuale su ANNO (archivio pubblico) e pagine aperte direttamente.

## Risultato
7 menù nuovi: 7 con piatti, 1 con vini (3 vini, senza annate), 0 con annate. Nessun doppione con i giri 1-4 (controllato su `esteri_tutti.json`).

| Paese (chi ospita) | Menù | Con piatti | Con vini | Con annate |
|---|---|---|---|---|
| Austria (repubblica) | 4 | 4 | 2 (3 vini + 2 bevande analcoliche) | 0 |
| Bulgaria (storici, royal-menus.com) | 2 | 2 | 0 | 0 |
| Slovacchia | 1 | 1 | 0 | 0 |
| **Totale** | **7** | **7** | **2** | **0** |

## La scoperta del giro: ANNO (Biblioteca nazionale austriaca)
La ricerca testuale di ANNO ha un indirizzo pubblico non vietato da robots.txt (`/anno-suche/rest/search/simple`) che restituisce documenti e frammenti con l'immagine della pagina; la pagina si scarica a fasce e si legge a occhio. Copre i giornali austriaci fino a metà anni '50 (alcuni oltre). Menù trovati:
- **15/5/1955, firma del Trattato di Stato**: colazione dal presidente Körner alla Hofburg (menù + vini Dürnsteiner Katzensprung, Retzer Rotwein, Hochriegl brut) e banchetto di Schönbrunn del governo Raab (due versioni del menù, 13 e 14 maggio). Fonti: Wiener Kurier 14/5/1955 pag. 2, Die Weltpresse 13/5/1955 pag. 11.
- **29/11/1954, Haile Selassie alla Hofburg**: dejeuner di 8 voci, scelto dalla Cancelleria presidenziale (Neuer Kurier 27/11/1954 pag. 3).
- **26/6/1955, Nehru alla Hofburg**: colazione per 23 persone, solo succo d'uva non fermentato e succhi (Innsbrucker Nachrichten 27/6/1955 pag. 1).

## Altre fonti nuove
- **royal-menus.com**, collezione "Tsars of Bulgaria": cena di Ferdinando per Guglielmo II a Tsarska Bistritsa (12/10/1917) e colazione di Boris III per la Liberazione (3/3/1935, menù in bulgaro). Gli indirizzi non coincidono con i titoli (vedi appunti nel JSON). Il sito ha anche collezioni Habsburg (prima del 1918, fuori perimetro), Regno d'Italia, Grecia, Romania, ecc.
- **noviny.sk / TASR**: pranzo di Capodanno del presidente Pellegrini con gli ex presidenti (13/1/2026), menù completo senza vini.

## Da riprendere (non nel JSON)
1. ANNO, giornali del 16-17 maggio 1955 (Wiener Kurier, Arbeiter-Zeitung del 15/5): menù e vini realmente serviti a Schönbrunn.
2. Pasti della visita di Haile Selassie (Hotel Ambassador, Galasoiree al Redoutensaal) e Diner di Raab per Nehru al Ministerratssaal (28/6/1955, Oberösterreichische Nachrichten pag. 1).
3. ANNO ha giornali fino a metà anni '50: altre visite di Stato a Vienna 1955-60 (cercare "Frühstück" / "Dejeuner" + Hofburg + nome dell'ospite).
4. Wiener Zeitung 28/6/1955 e Die neue Zeit 28/6/1955 (visita di Nehru) non lette.

## Paesi cercati SENZA risultato (e dove)
- **Svizzera**: ricerche in tedesco e francese su banchetti di Stato; admin.ch/eda.admin.ch, Blick, SRF. Il Consiglio federale dichiara di non pubblicare il menù (Blick sul gala per Macron del 14/11/2023: il presidente della Confederazione approva il menù, "i vini saranno svizzeri", niente piatti né cantine). Gala per la presidente del Kosovo (21/5/2025): nessun menù. e-newspaperarchives.ch risponde 403 (non aggirato).
- **Austria dopo il 1960**: ricerche in tedesco (hofburg.com, ORF, Falstaff): nessun menù di Staatsbankett pubblicato; la visita di Steinmeier a Vienna (2025) cita solo il banchetto serale.
- **Bulgaria (presidenza)**: ricerche in bulgaro (president.bg, BTA): solo appalti per i pasti ufficiali, nessun menù; president.bg non raggiungibile da WebFetch.
- **Lituania**: ricerche in lituano (LRT, presidenza). Cena di Stato per Pavel (12/3/2026), cena dei leader NATO a Vilnius (11/7/2023, ristorante Monai, chef Samavičius, circa 80 invitati, solo tè e caffè in porcellana speciale) e ricevimento di insediamento (12/7/2019): nessun piatto né vino. Trovati piatti solo per un rinfresco del centenario di Adamkus (3/11/2026, Municipio di Vilnius, catering Skonio slėnis): non è un banchetto di Stato, lasciato fuori.
- **Lettonia**: ricerche in lettone (president.lv, lvportals, LSM): discorsi per le cene di Stato (Lituania 15/7/2026, Australia 29/7/2026, Polonia) ma nessun menù.
- **Albania**: ricerca in albanese (balkanweb, shqiptarja): nessun menù.
- **Montenegro**: ricerca in montenegrino/serbo (nova.rs, danas.rs, mina.news): nessun menù.
- **Ucraina**: ricerca in ucraino: nessun menù di pranzo di Stato (solo cene USA).
- **San Marino**: ricerca in italiano (Reggenza, esteri.sm, Quirinale diari): protocolli e discorsi, nessun menù.
- **Liechtenstein**: ricerca in tedesco (Hofkellerei, regierung.li, finews): solo pagine sulla cantina del principe.
- **Wikimedia Commons**: ricerche "Staatsbankett Menü" e "menu state dinner": solo menù della Casa Bianca (Carter 1977).
- **Non cercati** (ricerche esaurite o troppo improbabili): Andorra, Macedonia del Nord, Bosnia ed Erzegovina, Kosovo (oltre al gala svizzero), Moldavia, Bielorussia.

## Fonti bloccate o non utilizzabili
e-newspaperarchives.ch (403); Wikimedia Commons con programma (429 subito, usato poi WebFetch una volta); president.bg (errore di rete).
