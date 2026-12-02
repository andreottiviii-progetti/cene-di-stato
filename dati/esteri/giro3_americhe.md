# Giro 3, sigla "americhe": America centrale, Sud America, Caraibi

Dati: `giro3_americhe.json` (25 menù), costruito da `giro3_americhe_build.py` (rilanciabile). Ricerche web usate: 29 su 30.

## Numeri per paese (menù totali / con piatti / con vini / con annate)
| Paese (campo "paese") | Menù | Piatti | Vini | Annate |
|---|---|---|---|---|
| Argentina | 4 | 4 | 3 (solo cantina Catena Zapata, nessuna etichetta con annata) | 0 |
| Mercosur (Mendoza 2012) | 1 | 1 | 1 (Blend Presidencial Escorihuela) | 0 |
| Brasile | 3 (di cui 2 storici NYPL 1906-1908) | 3 | 1 (1908) | 0 |
| G20 (Rio 2024) | 3 | 3 | 2 (succhi e alcolici non nominati) | 0 |
| Cile | 3 (1906, 2022, 2026) | 3 | 2 | 1 (Sauternes 1900, Margaux 1895) |
| Cuba | 3 (1906 x2, Obama 2016) | 3 | 3 | 2 (Haut-Brion 1878, Yquem 1884, Chambertin 1890, Milmanda 2012, Vega Sicilia Único 2007) |
| Messico | 1 (AMLO 2018, senza alcol) | 1 | 0 | 0 |
| Paraguay | 1 (Peña 2023) | 1 | 0 | 0 |
| Spagna (cene con latinoamericani) | 2 (Petro 2023; Macri a El Pardo 2017) | 2 | 1 | 0 |
| Cumbre Iberoamericana (Madrid 2026) | 1 | 1 | 0 | 0 |
| Belize (2022) | 1 | 1 | 0 | 0 |
| Commonwealth/CHOGM Antigua 2026 | 1 | 1 | 1 | 0 |
| Stati Uniti (delegazioni centroamericane 1907) | 1 | 1 | 1 | 0 |

## Fonti nuove trovate
- **NYPL "What's on the menu?"** (https://www.nypl.org/research/support/whats-on-the-menu). Il vecchio sito menus.nypl.org ora rimanda lì e la ricerca per URL non funziona. Ho scaricato il dataset aperto (pubblico dominio, 36 MB, https://s3.amazonaws.com/menusdata.nypl.org/gzips/2021_08_01_07_01_17_data.tgz, link preso dalla pagina di ClickHouse) in una cartella locale di lavoro e ho cercato con un programma tra i 17.547 menù. Sono quasi tutti ristoranti e feste civili americane; ho trovato circa 9 menù ufficiali/diplomatici in America Latina, 6 usati (i piatti e i vini vengono dalle tabelle Dish/MenuItem). Non usati: n. 25050 (cena a Chapultepec 1907 di una commissione ferroviaria), n. 22963 (pranzo a bordo a Veracruz 1906), n. 13031 (cena della legazione USA a Petrópolis 1900, senza vini). Il dataset ha anche decine di cene della legazione USA in Europa/Siam: fuori dalla mia area.
- **Diario Financiero (df.cl, rubrica Coffee Break)**: menù dettagliati degli eventi di La Moneda e Cerro Castillo. Utile per il Cile.
- **Infogastronomica / Agrofy / Infocampo / La Gaceta (Argentina)**: danno le cantine (Catena Zapata) dei banchetti di Macri. La più ricca è Infogastronomica (nomina "Angélica Zapata").
- **Quién (Messico)** per il pranzo AMLO 2018; **Ultima Hora (Paraguay)**; **Diário do Pará** per il G20 di Rio.
- **Torres.es**: comunicato della cantina sulla cena Obama-Castro (Milmanda 2012 e Vega Sicilia Único 2007).
- **Vozpopuli**: menù del Celler de Can Roca per Petro a Palazzo Reale (2023) e della cena della Cumbre Iberoamericana di Madrid (4/11/2026).

## Da correggere o completare nei file già presenti
- **Cile 2016 (Xi Jinping, giro2_asia_america.json)**: vLex dice che i vini erano di **Akana Wines** (cantina sino-cilena); la frase è tagliata, nessuna etichetta né annata. Piatti: gamberi marinati all'aji verde con salmone marinato; filetto di grongo dorato con salsa di locos.
- **Brasile 2024-03-28 (Macron)**: ho trovato su A Tarde (https://atarde.com.br/politica/e-a-bahia-almoco-de-lula-e-macron-teve-moqueca-vatapa-e-acaraje-1264158) i piatti completi (mini acarajé, bonbon di gamberi, coxinha di faraona, gamberi laccati, moqueca di uova, robalo, rosbif, galinhada, ravioli di tapioca, mousse di cacao) e "7 tipi di bevande alcoliche" senza nomi. Non l'ho riscritto per evitare doppioni: controllare se il menù già presente ha tutti questi piatti.

## Cercato SENZA risultato (dove)
- **Colombia**: Casa de Nariño (cene Santos, Duque, Petro): nessun menù pubblicato. L'unico trovato è la cena di Petro a Madrid (nel file sotto Spagna). Cercato anche la visita di Peña Nieto a Santos: nessun menù.
- **Uruguay**: due ricerche (Torre Ejecutiva, cene di Stato con Tannat, Orsi): niente. Trovata solo una cena di Stato per Mujica a Berlino (Palazzo Bellevue, 2011) sul sito Presidencia (https://www.gub.uy/presidencia/comunicacion/fotos/cena-honor-presidente-mujica-palacio-bellevue), che è foto senza menù. Fuori dalla mia area.
- **Venezuela, Bolivia, Ecuador, Perù (nuovo), Panama, Costa Rica, Guatemala, Honduras, El Salvador, Nicaragua, Repubblica Dominicana, Haiti, Giamaica, Trinidad e Tobago, Barbados, Bahamas**: ricerche di gruppo (una per le cene di Stato centroamericane, una per Perù) senza risultati. Giamaica: cena dei duchi di Cambridge a King's House il 23/3/2022 confermata, ma senza menù. Bahamas: solo notizie di cucina privata dei duchi.
- **Canada/Rideau Hall**: cena di Stato per i reali di Svezia, 18/11/2025 (ospitante il capo della Corte Suprema Wagner per la malattia della governatrice Simon): gg.ca dice che il menù non è pubblicato (contatto media@gg.ca). La cena del 2017 a Stoccolma (otto vini canadesi, sette portate) è già nei dati; il Vancouver Sun via PressReader dà 403. Pagine gg.ca del 2006-2009 (via archivio LAC) dicono che la cantina di Rideau Hall è tutta canadese (VQA, Niagara e Okanagan): politica, non menù.
- **Cile con Obama (21/3/2011, La Moneda)**: cena confermata (300 invitati, Los Jaivas, brindisi con vino cileno) ma nessun menù. Boric a Cerro Castillo e Kast: trovati (sopra).
- **Messico**: cena Sheinbaum per i capi di Stato prima dell'insediamento (30/9/2024, Museo della Città di Messico): Excelsior (403/senza menù); visita di Felipe VI del 25/6/2026: incontro, nessuna cena trovata.
- **Brasile, vini**: nessun vino citato nei pranzi/cene dell'Itamaraty (Boric, Macron, Xi); la stampa nomina solo i piatti.
- **Cena di gala per Macri a Palazzo Reale (22/2/2017)** e **cena di Stato Santos-Regina (Regno Unito, già presente)**: menù non trovato.
- **Fonti storiche**: Chronicling America / Library of Congress (www.loc.gov) risponde con sfida Cloudflare e 403 anche da WebFetch: non aggirato, nessun giornale USA letto. Hemeroteca BNE: non provata (ricerca interna con JavaScript, senza URL stabile). JFK Library: cercato Messico 1962 e Colombia/Venezuela 1961, solo cartelle senza testo del menù. Royal Collection / Itamaraty storico (visita della Regina in Brasile 1968): niente menù. Archivio presidenziale cileno (archivospresidenciales.archivonacional.cl): ci sono comunicati PDF, ma il server rifiuta la connessione (errore SSL): da riprovare, può contenere cene di Stato di Lagos e Bachelet.

## Dubbi e avvertenze
- Spagna 2017-02 (Macri a El Pardo): il vino è citato senza nome; ho scritto "argentino" per dedurre l'origine dalla serata argentina. **Non detto dalla fonte**: affidabilità bassa.
- Molte date sono dedotte dall'articolo: Spagna/Petro 3/5/2023, Paraguay agosto 2023, G20 pranzo (18 o 19/11?), Mercosur 28/6/2012. Tutte annotate in "note".
- NYPL: i piatti sono nell'ordine della pagina e talvolta mescolati ai vini; ho separato a mano. Menù in francese come era d'uso fino al 1914.
- Le voci "Cuba 1906-05-31" (colonia spagnola) e "Stati Uniti 1907-12-21" (delegazioni centroamericane) non sono cene di Stato strette: lasciate per i vini con annata o per l'area, il coordinatore può scartarle.

## Buchi da riprendere
- Hemeroteca Digital BNE (visite di presidenti latinoamericani in Spagna 1900-1960): da provare a mano con ricerca interna.
- Archivio presidenziale cileno (Comunicados): riprovare più avanti.
- Cena di Stato di Macri per Obama a Buenos Aires: aggiungere eventuali annate dalla carta dei vini ufficiale (Presidencia de la Nación).
- Gala APEC Lima 2024: già nei dati; "La Repubblica" (larepublica.co, "la comida para Biden y Xi Jinping en el cierre del APEC") non letto.
