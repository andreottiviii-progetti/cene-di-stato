# Area francese: menu e vini delle cene di Stato (Francia, Belgio, Lussemburgo, Monaco)

Ricerca del 2/12/2026 sulle fonti secondarie (stampa, riviste del vino, siti delle cantine, collezioni e aste). I dati sono in `area_francese.json` (22 voci), costruito da `strumenti/esteri_fr_costruisci.py`.

**Limite della ricerca.** Il tetto di ricerche web della sessione (200 per turno, condiviso con altri agenti) si e' esaurito a meta' lavoro. Dopo restavano solo le letture di singole pagine. Molti siti (Slate, Decanter, Drinks Business, SCMP, siti d'asta, Gallica, archivio del Quirinale) rispondono 403 o danno il testo tagliato ai programmi: non ho aggirato i blocchi. Nel json ogni voce dice se la pagina e' stata aperta ([aperta]) o se ho solo il riassunto del motore di ricerca ([sintesi]).

## Numeri

| Paese | Menu trovati | Con piatti | Con vini | Con annate |
|---|---|---|---|---|
| Francia | 17 | 11 | 12 | 10 |
| Belgio | 2 | 1 | 0 | 0 |
| Lussemburgo | 2 | 1 | 1 | 1 |
| Monaco | 1 | 0 | 0 | 0 |
| **Totale** | **22** | **13** | **13** | **11** |

30 righe di vino, 26 con annata. **Vini italiani: zero.** Cene con ospite italiano: 4 (tutte con Mattarella: Eliseo 2021, Lussemburgo 2025, Laeken 2025, Monaco 2026) e per nessuna esiste un menu pubblico.

## Cosa ho trovato per paese

**Francia.** L'Eliseo non pubblica i vini, ma le liste escono dalla stampa di settore e soprattutto dalle cantine che comunicano di essere state servite. Voci con annate:
- Versailles 20/9/2023 (Carlo III): Mouton Rothschild 2004 (doppie magnum), Pol Roger Sir Winston Churchill 2013, Bâtard-Montrachet 2018. Piu' fonti concordi (Yahoo UK, Mashed/Daily Mail, NZ Herald).
- Eliseo 8/6/2024 (Biden): Veuve Clicquot, Garrus 2022, Bâtard-Montrachet 2018, Château Margaux 2006, La Grande Dame 2015. Una sola fonte (negozio di vini): da verificare.
- Eliseo 25/3/2019 (Xi Jinping): Château Margaux 1996 (comunicato della cantina). La lista Pol Roger 2000 / Pétrus 2002 / Montrachet Drouhin 2011 e' di una cena privata del giorno prima a Beaulieu-sur-Mer, secondo Decanter (altre fonti la mettono alla cena di Stato).
- Eliseo 7/12/2024 (riapertura di Notre-Dame): Lafite 2001. Eliseo 15/7/2005 (Lula): Rieussec 1989. Pranzo de Gaulle-Adenauer 21/1/1963: Lafite 1953. Tutti dal sito della cantina Lafite.
- Eliseo 2004 (Elisabetta II, Entente cordiale): Dom Pérignon 1995, Mouton 1988, Yquem 1990 (Decanter); Drinks Business parla invece di un Margaux 1961.
- Kennedy 1961 (Eliseo o Versailles): Riesling 1955, Cheval Blanc 1953, Corton Grancey 1953, Lanson 1952 (Slate, dalla vendita Millon).
- Cena del 14 luglio: Champagne Drappier Grande Sendrée 2012 (solo il produttore).
- Senza annate: Elisabetta II 2014 (Sauternes e primi cru di Bordeaux), Trump 2017 (champagne). Solo piatti: Obama 2014, Xi 2024 (pranzo sui Pirenei), Modi 2023, Trump a Versailles 2026.

**Belgio.** Nessun vino. Per il banchetto di Laeken del 19/11/2018 (Macron) la VRT da' tutto il menu (gamberetti di Zeebrugge, cervo, speculoos) ma nessun vino. Per Mattarella (20/10/2025), Paesi Bassi (giugno 2023) e Giappone (23/6/2026) non c'e' nemmeno il menu. Un articolo di Le Fooding (13/11/2026), basato sui ricordi degli invitati a cene piu' piccole, parla di "una bolla belga" all'aperitivo e di "vini francesi convenzionali" a tavola, senza nomi.

**Lussemburgo.** Il risultato migliore dell'intera area minore: la cena di gala del 3/10/2025 per l'intronizzazione di Guillaume V (130 convitati, tra cui Macron e Steinmeier). Paperjam riporta menu completo e vini: Riesling Grevenmacher Groärd 2020 (Bernard-Massard), Château Quintus 2016 (Clarence Dillon, proprieta' del principe Robert di Lussemburgo), Riesling vendanges tardives 2016 (Clos des Rochers). Corte e governo pubblicano solo i discorsi e le foto delle altre cene (Cechia 2024, Italia 2025, Eliseo 2018).

**Monaco.** Nessun menu o vino per le cene del Palazzo, compresa quella per Mattarella del 2/10/2026 (Sala del Trono, circa 80 convitati). Esistono solo cene "presidenziali" ricreate dai ristoranti della SBM (de Gaulle 1960, Chirac 1997) e gala privati: non sono i menu originali.

## Fonti migliori
1. **Paperjam** (Lussemburgo): l'unica stampa locale che pubblica vini e annate di una cena di gala. [aperta]
2. **Sito di Château Lafite** ("The taste of history"): tre cene dell'Eliseo con annata, ma e' pubblicita' della cantina. [aperta]
3. **Yahoo UK, Mashed, NZ Herald** per Versailles 2023: lista concorde. [aperte]
4. **Decanter e The Drinks Business**: le liste piu' ricche per Chirac 2004, Xi 2019, 14 luglio. Pagine che non si aprono (testo tagliato o 403): servono letture a mano.
5. **Slate.fr** (menu della collezione Marguin venduta da Millon il 31/5/2024): vini di Kennedy 1961 e altri. 403 al mio accesso: va letto a mano.

## Buchi e cose da ricontrollare
- **Aste.** La collezione Marguin (oltre 4.000 menu, 450 lotti, Millon, 31/5/2024) e' la miniera piu' grande: i cataloghi (Millon, Drouot, Interencheres, Gazette Drouot) rispondevano 403 o 410, quindi i menu con vini di quei lotti non li ho potuti leggere. Da fare a mano o chiedendo il catalogo.
- **Gallica / BnF.** I menu del ministero degli Esteri (collezione Braun, 1905-1927) sono descritti nel portale CCFr, che non si apre senza JavaScript, e il servizio di interrogazione di Gallica rispondeva 403. Non ho letto nessun menu da li'.
- **Archivio del Quirinale** (diari di Ciampi sulle visite in Lussemburgo, 2003): PDF 403.
- **Belgio, Monaco:** non ho trovato nessuna fonte di vini. Provare La Libre, Le Soir, HLN, Het Nieuwsblad, Monaco-Matin, Nice-Matin con ricerche mirate sulle date (non finite per esaurimento del tetto di ricerche). Per Mattarella a Laeken e a Monaco conviene una ricerca in italiano su "menu cena di gala" dopo qualche giorno.
- **Riviste del vino francesi** (RVF, Terre de Vins, Vitisphere, Le Figaro Vin): non raggiunte. Il Figaro originale sulle liste dell'Eliseo non e' stato letto.
- **Pagine delle cene all'estero con ospite francese** (per esempio Windsor, Macron 8/7/2025: Haut-Brion 1996, Corton-Charlemagne 2022 di Etienne Sauzet; Windsor, Steinmeier 3/12/2025) fuori perimetro: non incluse nel json.
- **Cene italiane con ospite francese/lussemburghese/monegasco/belga**: fuori perimetro (ospitante estero); winenews.it ha per esempio le liste del G7 di Brindisi 2024 e del Quirinale per Carlo III (9/4/2025, Ferrari Riserva Lunelli 2016), utili per il lato italiano.
- **Collegamenti deboli**: Comptoir des Millésimes (leggende di vini bevuti all'Eliseo, da Kennedy a Chirac) e' tono da aneddoto, non l'ho schedato.

## Conclusione
Il committente aveva ragione: ci sono fonti secondarie con vini e annate, soprattutto per la Francia (10 serate con annate, più 1 in Lussemburgo), ma sono pagine delle cantine e della stampa di settore, spesso dietro blocchi. Per i vini italiani nei menu francesi, belgi, lussemburghesi e monegaschi non ho trovato nulla.
