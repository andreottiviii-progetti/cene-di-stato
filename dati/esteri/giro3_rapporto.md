# Terzo giro di ricerca: cene di Stato estere, ricerca larga (2/12/2026)

Sei ricercatori in parallelo, ognuno con al massimo 30 ricerche web (ne sono state usate circa 164 in tutto), più tante pagine e archivi aperti direttamente. Solo lettura: nessun blocco aggirato, nessun file esistente toccato.

## In breve

- **247 menù nuovi** (244 dopo aver tolto 3 doppioni, vedi sotto): 243 con i piatti, 180 con i vini, 130 con almeno un'annata.
- **25 paesi e organismi che prima mancavano**: Kenya, Etiopia, Iran, Kazakistan, Malesia, Brunei, Singapore, Taiwan, Nauru, Paraguay, Belize, Malta, Vaticano, Russia (Cremlino di oggi), Unione Sovietica, Austria-Ungheria; e gli organismi G7, G20, NATO, Unione europea, Comunità politica europea, Commonwealth, Mercosur, Vertice iberoamericano, Organizzazione di Shanghai.
- **La scoperta più grossa è una fonte, non un paese**: il sito menustory.com trascrive i pranzi ufficiali francesi per sovrani e capi di Stato stranieri dal 1896 a oggi, quasi sempre con vini e annate. Da lì vengono 128 menù francesi (113 con annate), compresi Vittorio Emanuele III a Versailles (1903) e Napolitano all'Eliseo (2012).
- **La regola che vale quasi ovunque**: Africa, Medio Oriente, Asia centrale e meridionale, Caraibi non pubblicano menù. Si trovano solo quando li racconta il paese ospite straniero o un giornale locale che fotografa il cartoncino.

## File

| File | Menù | Chi l'ha fatto |
|---|---|---|
| giro3_africa.json | 3 | Africa e Unione Africana |
| giro3_medioriente_asiacentrale.json | 9 | Golfo, Iran, Caucaso, Asia centrale e meridionale |
| giro3_asia_oceania.json | 21 | Sud-est asiatico, Oceania |
| giro3_americhe.json | 25 | America centrale e del Sud, Caraibi |
| giro3_europa_organismi.json | 24 | Europa mancante, ONU, UE, NATO, G7, G20 |
| giro3_fonti_trasversali.json | 165 | aste, musei, collezioni, chef, cantine, menù storici |

Ogni file ha accanto il suo rapporto (.md, stesso nome) con tutti i link, e i programmi .py che lo ricostruiscono. Tutti i JSON si caricano e hanno tutti i campi del formato comune.

**Doppioni da togliere all'unione**: i tre pasti del G20 di Rio (18/11/2024 pranzo e cocktail, 19/11/2024 pranzo) sono sia in giro3_americhe.json sia in giro3_europa_organismi.json. Tenere quelli di americhe (piatti in portoghese). Le altre coppie con stessa data nello stesso file sono pasti diversi dello stesso giorno (pranzo e cena), non doppioni. Nessuna voce ripete il primo o il secondo giro (controllo per paese e data).

## Numeri per paese

Paese = chi offre la cena. Colonne: menù / con piatti / con vini / con annate.

| Paese o organismo | Menù | Piatti | Vini | Annate |
|---|---|---|---|---|
| Francia | 128 | 128 | 123 | 113 |
| Russia (Cremlino, dal 1992) | 10 | 10 | 7 | 1 |
| Unione Sovietica | 9 | 9 | 0 | 0 |
| G20 (3 sono doppioni) | 8 | 8 | 5 | 0 |
| Regno Unito | 8 | 8 | 2 | 1 |
| G7 | 6 | 5 | 6 | 3 |
| Australia | 5 | 5 | 4 | 4 |
| Argentina | 4 | 4 | 3 | 0 |
| Taiwan | 4 | 4 | 2 | 0 |
| NATO | 4 | 3 | 2 | 1 |
| Kenya | 3 | 3 | 3 | 0 |
| Brasile | 3 | 3 | 1 | 0 |
| Cile | 3 | 3 | 2 | 1 |
| Cuba | 3 | 3 | 3 | 2 |
| Spagna | 3 | 3 | 2 | 0 |
| Austria-Ungheria | 3 | 3 | 1 | 0 |
| Stati Uniti (storici) | 2 | 2 | 2 | 1 |
| Malesia, Brunei, Singapore, Giappone, Egitto, Germania | 2 ciascuno | 2 | 0 | 0 |
| Thailandia, Corea del Sud | 2 ciascuno | 2 | 2 | 0 |
| Nuova Zelanda | 2 | 2 | 1 | 1 |
| Comunità politica europea | 2 | 2 | 1 | 1 |
| Iran (Persepoli 1971) | 1 | 1 | 1 | 1 |
| Monaco, Mercosur, Commonwealth | 1 ciascuno | 1 | 1 | 0 |
| Malta, Belgio | 1 ciascuno | 0 | 1 | 0 |
| Kazakistan, SCO, Paraguay, Messico, Belize, Vertice iberoamericano, UE, Nauru, Polonia, Paesi Bassi, Portogallo, Etiopia, Grecia, Vaticano, Svezia | 1 ciascuno | 1 | 0 | 0 |
| **Totale** | **247** | **243** | **180** | **130** |

Nei paesi islamici "con vini" è spesso vuoto perché si servono succhi, tè o bevande analcoliche: dove le fonti le nominano sono scritte come bevande "altro", utili al confronto.

## Menù da segnalare

- **Versailles, 21/7/1938, Giorgio VI**: 14 vini con annata (Mouton 1918, Latour 1904, Yquem 1921).
- **Persepoli, 14/10/1971, festa dello Scià**: Lafite 1945 (confermato dal sito di Lafite), Musigny 1945, Dom Pérignon rosé 1959. Il menù intero viene però da una copia di Wikipedia: affidabilità media.
- **Australia 2014** (documento ufficiale ottenuto con richiesta di accesso agli atti, FOI 2014-215): i cartoncini delle cene per Rutte, Merkel, Xi e Modi, con cantine e annate australiane. Affidabilità alta.
- **G7 Puglia 2024**: vini italiani con annata (Ferrari 2012, 2015, 2016, Ca' del Bosco 2015, Vermentino 2023). Attenzione: la cena di Brindisi può sovrapporsi a una voce del Quirinale.
- **Kenya 2026**, banchetto per il vertice Africa-Francia: menù completo con tè keniani abbinati alle portate.
- **Cuba 1906**: Haut-Brion 1878, Yquem 1884, Chambertin 1890 (dal catalogo aperto della New York Public Library). Non è una vera cena di Stato (banchetto della colonia spagnola): da decidere se tenerla.

## Fonti nuove trovate

| Fonte | Cosa dà | Resa |
|---|---|---|
| menustory.com | pasti ufficiali francesi 1896-oggi con vini e annate | altissima; molte pagine ancora da aprire |
| royal-menus.com | circa 70 menù di corte 1845-1935 | media, quasi mai vini |
| New East Digital Archive | menù del Cremlino sovietico 1966-1988 | solo piatti |
| NYPL "What's on the menu?" (dataset aperto, pubblico dominio) | menù storici, anche ufficiali | 6 menù latinoamericani 1906-1908 |
| pmc.gov.au, documento FOI 2014-215 | cartoncini ufficiali australiani 2014 | alta |
| Archivi Nazionali della Nuova Zelanda su Flickr | cartoncino 1967 | 1 menù |
| Wikimedia Commons | cartoncini fotografati (Nauru 2019, Taiwan-Niger 1994) | bassa ma sicura |
| tengrinews.kz | menù di Akorda (Kazakistan) e vertice SCO 2024 | buona per l'Asia centrale |
| Forbes Italia, Beverfood, Hello Rayo, Konbini | menù dei G7 | buona |
| Altapress, RBC, AiF, TASS | banchetti del Cremlino | buona, vini senza annata |
| Infogastronomica, La Gaceta, Diario Financiero, Torres | cantine dei banchetti in Argentina, Cile, Cuba | buona |
| Citizen Digital, Diaspora Messenger | banchetti a State House, Nairobi | buona |

**Archivi provati ma bloccati da sistemi anti-programmi (non aggirati)**: Trove (Australia), Papers Past (Nuova Zelanda), Chronicling America / Library of Congress, ANNO (Austria: la ricerca risponde, la pagina intera no), e-newspaperarchives.ch, gg.govt.nz, aph.gov.au (stime del Senato australiano con decine di menù di Canberra), Royal Collection Trust, Millon, Gazette Drouot, DigitaltMuseum, Mount Vernon. Sono le piste più promettenti da aprire a mano nel browser: i link precisi sono nei .md dei singoli file.

## Paesi cercati senza risultato

- **Africa**: Sudafrica (solo discorsi dei brindisi), Marocco, Ghana, Nigeria, Maurizio, Etiopia di oggi (cena dell'Unione Africana 2026), Senegal, Costa d'Avorio, Camerun, Gabon, Angola. Non cercati per mancanza di ricerche: Tunisia, Algeria, Libia, Tanzania, Uganda, Ruanda, Mozambico, Zambia, Zimbabwe, Botswana, Namibia, Seychelles, Congo.
- **Medio Oriente e Asia**: Giordania, Kuwait, Bahrein, Libano, Iraq, Siria, Georgia, Armenia, Uzbekistan, Tagikistan, Kirghizistan, Turkmenistan, Pakistan, Bangladesh, Sri Lanka, Nepal, Bhutan, Maldive, Afghanistan, Cambogia, Laos, Myanmar, Mongolia, Timor Est.
- **Oceania**: Figi, Papua Nuova Guinea, Samoa, Tonga.
- **Americhe**: Colombia, Uruguay, Venezuela, Bolivia, Ecuador, Perù, America centrale, Caraibi (Giamaica e Bahamas solo notizie), Canada 2025.
- **Europa e organismi**: ONU (solo foto), G7 Elmau 2022, Kananaskis 2025, Evian 2026, Austria, Svizzera (solo la lista della cantina del Consiglio federale), Islanda, Lituania, Liechtenstein. **Non cercati per mancanza di ricerche**: San Marino, Andorra, Cipro, Balcani (Serbia, Montenegro, Albania, Macedonia del Nord, Bosnia, Kosovo), Ucraina, Moldavia (salvo il vertice di Chisinau), Bielorussia, Slovacchia, Bulgaria, Lettonia.
- **Cantine che dicono "servito al banchetto di Stato"**: ricche solo per USA e Regno Unito (già coperti); nulla per Georgia, Armenia, Moldavia, Bulgaria, Croazia, Sudafrica, Australia, Cile, Austria, Svizzera.

## Limiti da sapere

- Le voci francesi di menustory dopo il 1938 sono lette da un riassunto della pagina, non dall'immagine del cartoncino; il tipo di vino (rosso, bianco...) è dedotto dal nome; la cantina è quasi sempre vuota.
- 4 voci hanno solo il riassunto di una ricerca ([sintesi]) e 25 hanno affidabilità bassa: vanno ricontrollate prima di usarle nel sito.
- Spunti per voci già presenti (non toccate): Regno Unito-Sudafrica 22/11/2022 e Regno Unito-Nigeria marzo 2026 hanno vini e piatti in più; Qatar a Buckingham Palace 2024 si può arricchire; Brasile-Macron 28/3/2024 ha l'elenco completo dei piatti su A Tarde; tre pasti di Macron con annate su menustory.

## Dove scavare dopo (in ordine di resa)

1. Le pagine di menustory non ancora aperte (Faure, Poincaré, Millerand, Doumer, anni 1940-47, pagine "Menus étrangers" per paese).
2. Archivi bloccati da aprire a mano: stime del Senato australiano, Papers Past, Trove, Royal Collection Trust.
3. Balcani, Ucraina, microstati e Africa del Nord: non cercati per esaurimento delle ricerche.
