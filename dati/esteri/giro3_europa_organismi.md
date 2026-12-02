# Giro 3 - Europa mancante e organismi (2/12/2026)

Dati in `giro3_europa_organismi.json` (24 menù). Costruito da `giro3_europa_organismi_build.py` + `giro3_europa_organismi_dati1/2/3.py` (si possono aggiungere voci e rilanciare). Ricerche web usate: 30 su 30.

## Numeri

| Organismo / paese | Menù | Con piatti | Con vini | Con annate |
|---|---|---|---|---|
| G7 (Puglia 2024 x3, Biarritz 2019, Cornovaglia 2021 x2) | 6 | 5 | 6 | 3 (Ferrari 2015/2016/2012, Ca' del Bosco 2015, Vermentino 2023) |
| G20 (Nuova Delhi 2023, Bali 2022, Rio 2024 x3) | 5 | 5 | 3 (solo te e succhi o alcol non nominato) | 0 |
| NATO (Madrid 2022 x3, L'Aia 2025) | 4 | 3 | 2 | 1 (Viña Ardanza 2015) |
| Comunità politica europea (Chisinau 2023, Granada 2023) | 2 | 2 | 1 | 1 (Riesling ice wine 2018, bassa) |
| Unione Europea (Consiglio europeo feb. 2020) | 1 | 1 | 0 | 0 |
| Russia (Cremlino: 2012, 2023 x2, 2023 Kim, 2025) | 5 | 5 | 5 | 1 (Aligoté 2009 e Abrau-Durso 2008, stessa voce 2012) |
| Malta (2015) | 1 | 0 | 1 | 0 |
| **Totale** | **24** | **21** | **18** | **6** |

Da notare: G20 Bali e Delhi sono cene SENZA vino noto (fonti non citano alcol); Rio ha pranzi analcolici e alcol solo al cocktail serale. Sono dati utili per il confronto "cibo alla pari col vino".

## Fonti nuove trovate (con cosa contengono)

- **Forbes Italia** (G7 Puglia 2024): elenco vini quasi completo con 4 annate. https://forbes.it/2024/06/13/dal-vino-di-bruno-vespa-al-franciacorta-di-bellavista-il-made-in-italy-nei-bicchieri-dei-leader-mondiali-al-g7 (aperta). Beverfood ha i piatti di Bottura per i due pranzi: https://www.beverfood.com/g7-italia-borgo-egnazia-menu-chef-bottura-vini-simbolo-stivale-abbinamento-wd/ (aperta). Drinks Business, Gambero Rosso e AGI danno 403.
- **Hello Rayo / Heat Radio** (G7 Cornovaglia 2021): menù della cena all'Eden Project e del barbecue, con le bevande (senza abbinamento ai pasti). https://www.hellorayo.co.uk/heat/uk/news/g7-menu-cornish (aperta).
- **Konbini / Menustory** (G7 Biarritz 2019): piatti; Menustory (https://menustory.com/emmanuel-macron_menus.html) contiene anche tre pranzi/cene di Macron con vini e annate (6/7/2018 Qatar: Puligny-Montrachet Les Levrons 2013, Cheval Blanc 2007, Champagne Gratien Cuvée Paradis; 4/7/2019 Quai d'Orsay: Puligny-Montrachet 2012, Haut-Bailly 2006; 31/10/2017 Strasburgo: Ostertag Pinot Gris 2015, Fritsch Pinot Noir 2015). Questi NON sono nel mio file: da passare a chi cura la Francia.
- **Directo al Paladar, El Independiente, Economist & Jurist** (NATO Madrid 2022): piatti di Roncero (Palazzo Reale) e Andrés; vini solo per il pasto del Santa Cruz (José Pariente, Viña Ardanza Reserva 2015, Juvé y Camps). Le fonti si contraddicono su luoghi e piatti di José Andrés.
- **Altapress (da RIA/Lenta), CNBC (da Reuters), RBC, AiF** (Cremlino): menù con vino della tenuta Divnomorskoe; vedi anche ru.themoscowtimes.com (opinione sul significato dei piatti per Xi 2023). Il Cremlino non pubblica i menù: tutto passa da giornalisti e dalla foto del menu del canale Telegram "Pul Pervogo".
- **Diario do Pará** (G20 Rio 2024): tutti i pasti del vertice, con la precisazione che l'alcol era solo al cocktail serale. https://diariodopara.com.br/noticias/brasil/com-janja-no-comando-cardapios-do-g20-incluem-pirarucu-e-tucupi
- **The Tribune** (G20 Delhi 2023) e **Viva.co.id** (G20 Bali 2022): menù completi, nessun vino.
- **kongehuset.dk** (cena della Comunità politica europea di Copenaghen, 1/10/2025, con La Cigaralle 2023, Château de Cayx 2020, Piper-Heidsieck Demi-Sec): GIÀ nel file Danimarca, non duplicato.
- **ANNO (Biblioteca nazionale austriaca)**: la ricerca testuale funziona senza browser tramite l'interfaccia pubblica `https://anno.onb.ac.at/anno-suche/rest/search/simple?query=...` (e `.../snippet?documentId=...&query=...`) e trova per esempio frasi esatte come "Menu des Galadiners" (Innsbrucker Nachrichten 11/9/1872; Bukowinaer Nachrichten 17/8/1889 su una cena ufficiale a Berlino per Francesco Giuseppe; Neues Wiener Journal 15/4/1901 'Potage Pierre le Grand'; Wiener Zeitung 28/9/1896 'Menu des Hofdiners zu 113 Gedecken'). Ma i brani sono di 150 caratteri e la pagina intera è dietro un controllo anti-bot (Cloudflare): non l'ho aggirato. Programma di ricerca: `giro3_europa_organismi_anno.py`.
- **e-newspaperarchives.ch** (Svizzera): risponde con una sfida Cloudflare ("Just a moment"); non interrogabile da programma. Non aggirata.
- Delpher non usato: Paesi Bassi non nella mia area (altri file lo usano già).

## Paesi e organismi cercati SENZA risultato (menù o vini)

- **ONU** (pranzo del Segretario generale all'Assemblea generale): 2 ricerche. Solo foto d'archivio (dam.media.un.org) senza menù. Nessun menù pubblicato trovato.
- **Vertici G7 Elmau 2022** (2 ricerche + 4 pagine): il governo tedesco dichiarò che i menù non sarebbero stati pubblicati prima della cena; menù vegetariano/vegano, carne e pesce solo "contorni"; nessun piatto né vino trovato. **G7 Kananaskis 2025**: solo "vino dell'Okanagan, dell'Ontario e della Columbia Britannica" e "manzo dell'Alberta, frutti di mare acadiani" (Hill Times, sito di prova): troppo vago per una voce. **G7 Evian 2026**: nessun menù pubblico (2 sole righe sul programma).
- **NATO L'Aia 2025**: cena reale a Huis ten Bosch (Oranjezaal, 66 ospiti, 3 portate): voce creata con soli dettagli di contesto, nessun piatto né vino. **NATO Vilnius 2023**: cena alla Presidenza il 11/7/2023, nessun menù. Varsavia/Bruxelles non cercati.
- **Unione europea**: nessun elenco dei vini dei Consigli europei; trovati solo 2 menù di piatti (feb. 2020; aprile 2019 'suprême di fagiano' non aperto). EPC Tirana 2025 e Budapest 2024: nessun menù trovato. Granada ottobre 2023: solo "karim" (chef Paco Morales, costo 140.000 euro).
- **Austria, Svizzera, Islanda, Lituania, Liechtenstein**: nessun menù di banchetto di Stato pubblicato dalle presidenze; ricerche in tedesco, islandese, lituano. La Svizzera ha però la **lista della cantina del Consiglio federale** (1.200 bottiglie sotto Von Wattenwyl-Haus, solo vini svizzeri; lista resa pubblica dopo sentenza del Tribunale federale): è un elenco di bottiglie, non un menù (https://www.srf.ch/news/dialog/edle-tropfen-so-sieht-es-im-weinkeller-des-bundesrats-aus); da riprendere se serve. Il sito della presidenza islandese (forseti.is) pubblica solo i discorsi dei banchetti (PDF), non i menù.
- **Non cercati per esaurimento ricerche (30/30)**: San Marino, Andorra, Vaticano, Cipro, Balcani (Serbia, Montenegro, Albania, Macedonia del Nord, Bosnia, Kosovo), Ucraina, Bielorussia, Slovacchia, Bulgaria, Lettonia. Moldavia solo EPC 2023. Malta: un solo comunicato di cantina.

## Buchi da riprendere

1. G7 Puglia 2024: i piatti della cena inaugurale al Castello Svevo (chef Vincenzo Elia) e l'elenco completo dei vini serviti li' (possibile sovrapposizione con il Quirinale, ospitante Mattarella). Abbinamenti vino-piatto dei due pranzi di Bottura.
2. G7 Hiroshima/Puglia/Cornovaglia: foto dei cartoncini originali, se esistono.
3. G20 Osaka 2019 e Johannesburg 2025: nessun menù (ma Ramaphosa ringrazia Naspers per pranzo e cena del 22/11/2025).
4. NATO Madrid: chiarire se il pasto di Santa Cruz era pranzo o cena; fonte ufficiale del Palazzo Reale / La Moncloa.
5. Austria (ANNO): per aprire i brani pieni servirebbe l'interfaccia del sito con controllo anti-bot (non fatto).
6. Il sito `menustory.com` ha altri menù di Macron e di presidenti francesi con annate (Francia, non mia area).
7. Cremlino: ricerca in russo di menù per Modi (2024), Trump (Anchorage, solo non-Cremlino), Lula, Erdogan; per ogni visita di Stato RIA/Lenta pubblicano il menù.
