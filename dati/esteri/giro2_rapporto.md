# Secondo giro di ricerca: cene di Stato estere (2/12/2026)

Cinque agenti, ognuno con una parte di paesi o di buchi. Tutti e quattro quelli di ricerca hanno finito le ricerche web a disposizione (35-40 a testa). Nessun blocco aggirato: le pagine che rispondevano 403 o 429 sono state lasciate stare.

## In breve
- **92 menù nuovi**: 88 con i piatti, 54 con i vini, 153 vini in tutto.
- **46 voci deboli del primo giro ricontrollate**: 6 confermate, 7 corrette, 10 completate con vini o piatti, nessuna smentita del tutto, 23 non verificabili.
- La sorpresa migliore: **20 banchetti olandesi 1954-1969** con piatti e vini, trovati in Delpher (l'archivio dei giornali olandesi digitalizzati, consultato con la sua interfaccia pubblica per programmi).
- **Un menù del Quirinale che non avevamo**: Saragat per Nixon, 27/2/1969, con Pomino Frescobaldi, Barbaresco Gaja e uno spumante (da un giornale olandese dell'epoca; data dedotta dal viaggio).
- **Cene per Mattarella all'estero**: nessun menù trovato (Berlino, Amsterdam, Oslo, Laeken, Lussemburgo, Tokyo, Parigi, Irlanda, Canada, Cile). Per Seul 2023 si sa solo che c'era un vino italiano senza nome.

## File
| file | cosa contiene | voci |
|---|---|---|
| giro2_est.json | Europa dell'Est, Caucaso, Turchia | 21 |
| giro2_mediterraneo.json | Mediterraneo, Medio Oriente, Africa, Portogallo, Grecia, Austria, Vaticano | 14 |
| giro2_asia_america.json | Asia, Oceania e America Latina | 13 |
| giro2_storici.json | buchi del primo giro: Regno Unito, Francia, Belgio, archivi storici, Stati Uniti 1984-96 | 44 |
| giro2_conferme.json | esito delle verifiche sulle voci deboli del primo giro (non sono menù nuovi) | 46 |

Stesso formato dei file del primo giro. Il controllo si rifà con `giro2_valida.py`. Ogni agente ha lasciato il programma che rigenera il suo file (`giro2_est_build.py`, `giro2_med_build.py`, `giro2_aa_scrivi.py`, `giro2_sto_build.py`).

## Menù nuovi per paese
| paese | menù | con piatti | con vini | vini |
|---|---|---|---|---|
| Paesi Bassi | 20 | 20 | 20 | 59 |
| Stati Uniti | 11 | 10 | 8 | 18 |
| Repubblica Ceca | 6 | 6 | 3 | 4 |
| Grecia | 6 | 6 | 2 | 6 |
| Regno Unito | 4 | 4 | 2 | 9 |
| Belgio | 3 | 3 | 3 | 9 |
| Francia | 3 | 2 | 3 | 8 |
| Estonia | 3 | 3 | 1 | 4 |
| Nuova Zelanda | 3 | 2 | 2 | 5 |
| Israele | 3 | 3 | 0 | 0 |
| Vietnam | 3 | 3 | 0 | 0 |
| Croazia | 2 | 2 | 2 | 12 |
| Ungheria | 2 | 2 | 1 | 1 |
| Turchia | 2 | 2 | 0 | 0 |
| Azerbaigian | 2 | 2 | 0 | 0 |
| Romania | 2 | 2 | 0 | 0 |
| Arabia Saudita | 2 | 2 | 0 | 0 |
| Filippine | 2 | 2 | 0 | 0 |
| Indonesia | 2 | 2 | 0 | 0 |
| Polonia | 1 | 1 | 1 | 3 |
| Slovenia | 1 | 1 | 1 | 3 |
| Portogallo | 1 | 1 | 1 | 4 |
| Cile | 1 | 1 | 1 | 1 |
| Germania | 1 | 1 | 1 | 3 |
| Italia (Quirinale 1969) | 1 | 1 | 1 | 3 |
| Svezia | 1 | 0 | 1 | 1 |
| Egitto | 1 | 1 | 0 | 0 |
| Emirati Arabi Uniti | 1 | 1 | 0 | 0 |
| Thailandia | 1 | 1 | 0 | 0 |
| Perù | 1 | 1 | 0 | 0 |
| **Totale** | **92** | **88** | **54** | **153** |

Nessun menù per Sudafrica, Marocco, Qatar, Malta, Cipro, Austria, Vaticano, Lettonia, Lituania, Georgia, Armenia, Kazakistan, Singapore, Colombia, Uruguay.

## Casi da raccontare
- **Polonia, 10/3/2026**: pranzo di Stato per il re di Svezia con tre vini polacchi con annata (Srebrna Góra, Merlot Wieliczka, The Big Fellow). Due articoli concordi.
- **Croazia, 30/6/2013**: cena per l'ingresso nell'Unione Europea con 9 vini croati, quasi tutti con annata. Alcune cantine sono dedotte dal nome.
- **Grecia, Macron 2026**: rosato Costa Lazaridi, Assyrtiko di Papargyriou, Vin Santo di Santorini; menù dello chef Bekas.
- **Portogallo, Lula 2023**: due Douro, un Madeira e un Porto Noval, con il baccalà.
- **Nuova Zelanda**: Xi 2014 con Saint Clair, Kumeu River e GreyStone; la Regina nel 2002 con Ata Rangi Pinot Noir 1999.
- **Repubblica Ceca**: menù d'archivio del Castello di Praga, da Beneš 1947 a Gorbaciov 1987.
- **Stati Uniti, Clinton**: cena per Rabin e Hussein (1994) con vini kosher; poi Kohl, Hassan II, Grecia (1995-96). Havel 1991 con Bush padre.
- **Paesi senza alcol a tavola**: Arabia Saudita (Trump 2017: succo di datteri, ma risotto al parmigiano e caponata nel menù), Indonesia (Macron 2025: brindisi con sidro di mele analcolico), Turchia (vertice NATO 2026), India (verifiche del primo giro).

## Conferme e smentite (voci del primo giro)
Le voci complete sono in `giro2_conferme.json`, con file e posizione della voce originale.

**Confermate o completate**
- Xi a Londra 2015: tutte e cinque le etichette confermate (Haut-Brion 1989, Ridgeview 2009, Meursault Santenots 2007 d'Angerville, Vin de Constance 2008, Warre's 1977).
- Banchetti britannici: vini trovati per Peña Nieto 2015, Santos 2016, Yoon 2023, Naruhito 2024 (4 vini su 5) e Qatar 2024 (1 vino su 5).
- Macron a Windsor 2025: quattro vini, con il Corton-Charlemagne 2022 confermato da due fonti.
- Carlo III a Versailles 2023: Mouton 2004, Pol Roger Churchill 2013, Bâtard-Montrachet 2018 (il produttore, Olivier Leflaive, lo dà solo una fonte).
- Obama a Tokyo 2014: data 24 aprile confermata, menù completo.
- Cene USA per gli ospiti italiani (da Segni a Scalfaro): piatti confermati, vini non trovati.

**Corrette**
- Hangzhou 2016: Changyu Cabernet **2011** e Chardonnay **2012**. I Great Wall erano di un altro pasto.
- Trump a Pechino 2017: vini Great Wall (rosso 2009, bianco 2011); la cernia era in olio al peperoncino, non al vapore.
- Mattarella a Seul: cena **l'8 novembre** 2023, non il 7.
- Lula in Giappone: data **25 marzo 2025**.
- Norvegia 2026: trota di montagna, non salmerino.

**Da togliere o declassare**
- Vertice NATO all'Aia 2025: il Château Pavie 2005 non compare in nessuna fonte aperta. Va tolto.
- Xi a Parigi 2019: la lista Pétrus 2002 / Pol Roger 2000 / Montrachet 2011 viene da un articolo del 2024 e forse è di un'altra cena. Affidabilità bassa; resta solo Château Margaux 1996, che si sa dalla cantina.
- Elisabetta II a Parigi 2004: vini non verificabili.

**La Poja 2005 (Ciampi a Buckingham Palace)**: non confermata da un giornale. L'unica fonte resta un sito di fan del 18/3/2005, senza citazione: Bollinger Grande Année 1996, La Ina Fino, Puligny-Montrachet Clavaillon 1998 di Leflaive, La Poja 1999 di Allegrini, Fonseca 1970. Il banchetto c'è stato di sicuro (discorsi su royal.uk e al Quirinale). Affidabilità: media.

## Buchi rimasti
- **Cene per Mattarella all'estero**: nessun menù; le corti pubblicano solo discorsi e programmi.
- **Regno Unito 2000-2010**: un solo menù (Bush 2003, senza vini); i giornali parlano di "menù segreto".
- **Stati Uniti**: mancano le grandi cene di Reagan (Gorbaciov, Thatcher, Mitterrand) e Clinton 1993. NYT e Washington Post sono chiusi ai programmi. Il cartoncino della cena per Andreotti del 1990 sta su catalog.archives.gov, ma il robots.txt del sito non permette di scaricarlo: si può vedere solo a mano nel browser.
- **Pagine ufficiali bloccate che avrebbero i menù**: Governatore Generale della Nuova Zelanda (gg.govt.nz), ministero degli Esteri giapponese, Casa reale norvegese (429), alcuni giornali croati, polacchi e marocchini.
- **Pista nuova non seguita**: presidentti.fi (Finlandia) pubblica i menù dei banchetti di Stato.
- **ANNO** (Austria) non si interroga con un programma; **Gallica** è bloccata; **Europeana** e **Retronews** non provate.
- Alcune voci non sono banchetti di Stato veri e propri (vertici, pranzi di lavoro, insediamenti): lo dice il campo "occasione" o la nota, così si possono filtrare quando si uniscono i dati.
