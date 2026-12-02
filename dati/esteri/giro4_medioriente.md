# Giro 4 - Medio Oriente (sigla: medioriente)

Raccolta di 11 menù nel file `giro4_medioriente.json`. Ricerche web usate: 30 su 30. Programmi: `giro4_medioriente_dati1.py`, `giro4_medioriente_dati2.py` e `giro4_medioriente_build.py` (rilanciando il build il JSON si rigenera). Nessuna pagina scaricata in `grezzi/` (ho letto le pagine solo con WebFetch). Il JSON si carica con `json.load` senza errori.

## Cosa c'è

Nota: il paese è quello di chi ospita. Molte cene dei paesi della mia area non si trovano nel paese stesso (la stampa locale non pubblica i menù): le voci nuove stanno quindi in Israele, Cipro e in alcuni paesi ospitanti.

| Paese (di chi ospita) | Data | Ospite | Piatti | Vini/bevande | Annate |
|---|---|---|---|---|---|
| Israele | 19/11/2020 | Pompeo (segretario di Stato USA), pasto alla cantina Psagot | 4 gruppi di piatti | 3 vini Psagot (Chardonnay, Cabernet Franc, "Prat") | 0 |
| Israele | 22/5/2017 | Trump, cena privata kosher dai Netanyahu (chef Moshe Segev) | 5 | nessuno nominato | 0 |
| Israele | 21/3/2013 | Obama, cena di Stato da Peres (menu annunciato) | 3 | 1 (Flam Blanc) | 1 (2012) |
| Israele | 22/6/2008 | Sarkozy, visita di Stato (chef Avi Torgeman) | 3 | nessuno nominato | 0 |
| Stati Uniti | 13/6/2012 | Shimon Peres, Medaglia della Libertà (cena kosher) | 3 | 2 (Hagafen Roussanne e Pinot Noir) | 2 (2010, 2008) |
| Stati Uniti | 18/11/2025 | Mohammed bin Salman (principe ereditario saudita) | 4 | nessuno nominato | 0 |
| Cipro | 4/3/2025 | Re Willem-Alexander e regina Máxima (Paesi Bassi), visita di Stato | 4 | nessuno nominato | 0 |
| Cipro | 24/4/2026 | Leader UE al vertice informale di Nicosia (lo stesso giorno anche Egitto, Libano, Giordania, Siria, Golfo) | 5 | 2 vini solo come ingredienti (Xynisteri, Commandaria) | 0 |
| Turchia | 1934 | Principe di Svezia in visita, cena di Atatürk | 3 | 2 (Perle d'Ankara bianco, Rubis de Çankaya rosso) | 0 |
| Francia | 1867 | Sultano Abdulaziz, Esposizione di Parigi (bassa affidabilità) | 3 | vino per gli altri ospiti, non per il sultano | 0 |
| Regno Unito | luglio 1867 | Sultano Abdulaziz (bassa affidabilità) | 0 | solo acqua | 0 |

Totale: 11 menù; 8 con piatti elencati; 2 con vini veri (Hagafen 2010 e 2008 a Washington; Psagot senza annata); 1 con annata israeliana (Flam 2012).

## Le 3 scoperte migliori

1. **Atatürk, 1934**: la cena per il principe di Svezia aveva crema di asparagi, un dessert chiamato "Parfait Glacé Stockholm" e due vini turchi con nomi francesi, "Perle d'Ankara" (bianco) e "Rubis de Çankaya" (rosso). Fonte debole (intervista a un esperto), ma è l'unico menù turco storico trovato.
2. **Washington, 13/6/2012**: cena kosher per il presidente Peres con due vini californiani kosher Hagafen con annata (Roussanne Lodi 2010, Pinot Noir Napa 2008): menù e vini completi.
3. **Pompeo da Psagot, 2020**: menù stampato della cantina con un vino per ogni portata (attenzione: cantina in Cisgiordania, tema politico sensibile).

## Fonti nuove utili

- **Israel National News** (https://www.israelnationalnews.com/news/291597): riporta il menù stampato della cantina Psagot per Pompeo.
- **Walla** (https://finance.walla.co.il/item/1300899): quotidiano israeliano del 2008 con il menù completo e il nome dello chef per Sarkozy. Walla e Maariv/Times of Israel (https://www.timesofisrael.com/chefs-clash-over-obamas-menu/) sono buone per i menù di Beit HaNassi.
- **Jerusalem Post, rubrica "Grapevine"** (https://www.jpost.com/opinion/article-724059, https://www.jpost.com/opinion/article-742776, https://www.jpost.com/israel-news/article-753607): descrive le cene di Stato di Herzog con piatti e chef (vini non nominati). Le tre già lette sono presenti nei dati (Lettonia 2022, Kenya e Zambia 2023); la rubrica ha altri numeri da scorrere.
- **San Diego Jewish World** (https://www.sdjewishworld.com/?p=29043 e ?p=28952): vini Hagafen a cene presidenziali americane (Peres 2012, Seder alla Casa Bianca 2009-2010, Peres; Netanyahu 2009).
- **Hurriyet Daily News** (https://hurriyetdailynews.com/ataturk-used-gastro-diplomacy-despite-limited-means-in-ankara-147999): gastrodiplomazia di Atatürk.
- **Blauw Bloed / nieuws.nl** (https://blauwbloed.eo.nl/royaltynieuws/staatsbanket-cyprus): pubblicano il menù annunciato di ogni banchetto di Stato olandese (utile per altre visite).
- **cbn.com.cy** (https://www.cbn.com.cy/article/128301): menù del pranzo del vertice UE a Nicosia 2026.

## Completamenti per voci esistenti (non nel JSON)

- **Turchia, NATO Ankara luglio 2026 (due voci con 0 vini nei dati)**: la cena di gala alla Külliye (Beştepe) il 7/7/2026 è stata preparata dallo chef due stelle Michelin Fatih Tutak (Ekonomim parla di tre chef Michelin). Piatti riportati dalla stampa turca: pide cotto nel forno a pietra con burro di Trabzon e miele Hizan karakovan; costata di manzo con burro bruciato di Trabzon, melanzane arrosto e pilaf firik con funghi; altri articoli citano mantı di Kayseri e branzino di Denizli; dolce Sütlü Nuriye. Il Külliye è "senza alcol" (stampa turca). Fonti: https://halktv.com.tr/turkiye/nato-liderlerinin-saraydaki-luks-yemek-menusu-ortaya-cikti-1041110h, https://www.ahaber.com.tr/gundem/2026/07/07/kulliyede-nato-liderlerine-lezzet-soleni-turk-mutfagi-dunya-sahnesinde-iste-davetteki-o-ozel-menu, https://www.haberturk.com/36-nato-liderler-zirvesi-nin-gala-yemegi-fatih-tutak-tarafindan-hazirlandi-3897097 (non aperte da me: solo titoli di ricerca, [sintesi]).
- **Israele, 28/11/2022 Lettonia, 9/5/2023 Kenya, agosto 2023 Zambia**: dettagli letti su Jerusalem Post. Lettonia (Levits): panino al lievito madre e pretzel di Gerusalemme; tapenade di olive con pomodoro grattugiato e timo; zuppa di zucca arrosto; ossobuco di vitello (opzione vegetariana); panna cotta al latte di mandorla con cioccolato speziato; chef Haim Sabag (Maasia Catering). Kenya (Ruto): branzino scottato come portata principale (non il menù intero). Zambia (Hichilema): tortellini ai funghi in crema di mais e brodo di miso; ossobuco d'agnello con crema di mais, pistacchio e agrumi (alternativa: torta di foglie di vite con riso, erbe e radici; ratatouille con pomodorini e tahina); dolce al cioccolato; catering Mattiya. Nessun vino citato. Se nelle voci esistenti mancano questi piatti, si possono integrare.
- **Regno Unito, 3/12/2024 (Qatar)**: già annotato nel giro 3 (aragosta della Cornovaglia con uova di quaglia, fagiano di Windsor avvolto in cavolo verza, sorbetto di prugne di Balmoral, analcolico "Royal Mirage"); non ripetuto qui.
- **Spagna, Oman 4/11/2025**: nei dati non c'è. Solo una previsione (Hola, [sintesi] di anteprima): verdure di stagione con olio extravergine, pesce bianco con zafferano, dolce con datteri/pistacchi/miele; bevande senza alcol. Non è il menù vero: da non inserire finché non si trova quello reale.

## Cercato senza risultato (e dove)

- **Giordania**: Jordan Times, kingabdullah.jo e rhc.jo (cene date dal re a Norvegia, USA, Italia, Iraq: nessun menù); cene per il re Abdullah in Spagna, Belgio, Olanda (Noordeinde 2018), Francia (Eliseo 2024): nessun menù. Il matrimonio del principe ereditario (2023): menù non reso pubblico.
- **Oman**: banchetto di Stato di Amsterdam 15/4/2025 (royal-house.nl, nieuws.nl: solo il discorso, nessun menù), Madrid 4/11/2025 (solo anteprima), Windsor 2026 già nei dati.
- **Kuwait, Bahrein, Emirati, Qatar, Arabia Saudita**: nessun menù trovato (Trump a Doha 14/5/2025 al palazzo di Lusail: solo il discorso su govinfo/Peninsula; Trump negli Emirati: nessun menù). L'unico caso nuovo per l'Arabia Saudita è la cena americana del 18/11/2025 per il principe ereditario (in "Stati Uniti").
- **Iran dello Scià**: Golestan 1961 (cena di Stato per la Regina; royalwatcherblog: nessun menù), Nixon a Teheran 30/5/1972 (solo il brindisi), De Gaulle a Golestan, Ford Library e Nixon Foundation (menù della cena del 1969 a Washington citato ma non riprodotto). Ricerca in persiano: nessun menù oltre a Persepoli. royal-menus.com ha solo lo Scià del 1902 (già presente).
- **Turchia**: Çankaya/Beştepe in turco: solo la cena NATO 2026 (già presente); nessun menù di Dolmabahçe (il sito del ministero dell'Istruzione ha foto di Edoardo VIII 1936 e del re Abdullah di Giordania 1937, nessun menù); Erdoğan a Berlino 28/9/2018 (banchetto di Stato al Castello di Bellevue: nessun menù pubblicato).
- **Iraq monarchico**: Faisal II, ricevimento al Guildhall di Londra 17/7/1956: un menù da collezione è in vendita sul forum gmic.co.uk, ma la pagina dà 403 (non aggirato) e il testo dei piatti non c'è nei riassunti di ricerca.
- **Libano**: nessuna ricerca specifica fruttuosa (nessuna fonte sul palazzo Baabda).
- **Cantine israeliane** (Castel, Yarden/Golan Heights, Tzora, Flam, Margalit): nessuna fonte che dica "servito a una cena di Stato" a parte Flam Blanc 2012 per Obama (OK Kosher). Hagafen (California) è la cantina kosher che serve alla Casa Bianca.
- **Corti europee** (Casa Reale spagnola, Eliseo, Belgio, Lussemburgo, kongehuset.no): nessun menù per ospiti della mia area oltre a quelli trovati.
- **Visita di Rivlin a Madrid, 6/11/2017** (Hola): data e luogo noti (Palazzo Reale, 400 mq), nessun menù. **Steinmeier a Gerusalemme, 1/7/2021** (INN): invitati chef Tom Franz e Uri Buri, nessun menù.

## Fonti bloccate (non aggirate)

- forward.com (403), tabletmag.com (403), themedialine.org (403), sabq.org (403: menù di un pranzo per il principe ereditario saudita in Corea), gmic.co.uk (403).

## Buchi da riprendere

1. Biglietto/menù ufficiale e vini della cena MBS alla Casa Bianca del 18/11/2025 (comunicato della Prima Dama).
2. Pranzo per il principe ereditario saudita in Corea (Sabq, bloccato): data e menù, anche in coreano.
3. Banchetti di Herzog: altre puntate di "Grapevine" (Jerusalem Post) con ospiti come Steinmeier 2021 (Rivlin), Macron, Biden.
4. Cena di Stato Obama-Peres del 21/3/2013: verificare il menù realmente servito (vi è solo quello annunciato).
5. Atatürk 1934: trovare la fonte primaria (biblioteca Atatürk Araştırma Merkezi) e la data esatta.
6. Il Cairo Review "Dining with Darius" (Laudan): saggio su Persepoli, non letto.
