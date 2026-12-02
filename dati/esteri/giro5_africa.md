# Giro 5 - Africa subsahariana: rapporto

Ricerche web usate: 28 su circa 30, piu' circa 14 pagine aperte direttamente. File dei dati: `giro5_africa.json`, costruito da `strumenti/giro5_africa_build.py`.

## Paesi con menu trovati

| Paese | Menu | Con piatti | Con vini | Con annate |
|---|---|---|---|---|
| Sudafrica | 4 | 4 | 2 | 0 |

- **Sudafrica 2023-08-22 e 2023-08-23, vertice BRICS (Ramaphosa).** Cena di benvenuto con quattro piatti (gamberoni del KwaZulu-Natal, bhaji, aioli di astice con uphuthu, springbok) e banchetto con agnello del Karoo. Lo chef era Wandile Mabaso, il sommelier Xolani Mancotywa. Vino: solo il fornitore (Veenwouden, vino ufficiale delle cene di Stato del vertice), nessuna etichetta ne' annata. Il banchetto e' parziale.
- **Sudafrica 2004-04-27, insediamento di Mbeki.** Due pranzi (capi di Stato; Union Buildings) con i piatti annunciati dalla vigilia dallo chef Ryan Donald. Affidabilita bassa: anteprima, senza conferma dei piatti serviti, letta tramite riassunto perche' la pagina IOL risponde 403.

Totale: 4 menu, tutti con piatti, 2 con vini (nessun vino con etichetta e annata).

## Paesi cercati SENZA risultato (dove)

- **Sudafrica, altre cene.** Insediamento di Mandela 1994 (solo discorsi), visita della Regina nel 1995 (nessun menu online), cena di Mandela per Clinton a Vergelegen il 27/3/1998 (confermata dalla Clinton Library, nessun menu), G20 Johannesburg novembre 2025 (cena offerta con la sponsorizzazione di Naspers, nessun menu), Ramaphosa per Xi Jinping a Pretoria (solo brindisi), insediamenti 2019 e 2024 (2019: chef Siba Mtongana e bollicine House of BNG, nessun piatto elencato).
- **Ruanda.** Banchetti di Kagame (Nyusi, CHOGM 2022, corpo diplomatico 2026): fotografie e discorsi, nessun piatto (New Times, paulkagame.rw).
- **Ghana.** Banchetto per Kamala Harris (27/3/2023, Jubilee House): GBC scrive solo "piatti della cucina ghanese"; il rapporto della stampa al seguito americana descrive la tenda e gli ospiti, non il cibo. Visita del presidente Steinmeier 2017: nel programma solo il discorso.
- **Nigeria.** Insediamento di Tinubu 2023: esiste un pranzo, nessun menu (l'articolo del Guardian Nigeria e' un elenco di suggerimenti, e risponde 403). Cena di Stato di Abuja per la Regina 2003 e per Xi: nessun risultato.
- **Tanzania.** Cena ufficiale per Obama a Dar es Salaam (1/7/2013): il cartoncino aveva una giraffa, nessun piatto in chiaro (archivio della Casa Bianca di Obama).
- **Senegal.** Cena di Stato per Macron a Dakar (2/2/2018): solo cronaca; menustory.com non ha il menu. Nessun dato per Gabon, Camerun, Madagascar, Mali, Zaire.
- **Angola, Mozambico, Capo Verde.** Ricerca in portoghese ("ementa", "jantar de Estado"): solo i programmi delle visite, mai le portate.
- **Repubblica Centrafricana.** Incoronazione di Bokassa 1977: descritta (240 tonnellate di cibo, caviale), nessun cartoncino ne' elenco di piatti.
- **Visite di re e presidenti europei in Africa.** Germania (Steinmeier in Ghana 2017, Botswana 2018, Etiopia 2019): nei programmi solo i discorsi. Paesi Bassi (Sudafrica 2023, Kenya 2025): nessun menu pubblicato.
- **Non cercati per budget o poca speranza:** Uganda, Zambia, Zimbabwe, Botswana, Namibia, Benin, Togo, Burkina Faso, Niger, Mauritius, Seychelles, Eswatini, Lesotho, Malawi, Sudan, Sud Sudan, Somalia, Gibuti, Eritrea, RD Congo, Congo. Giro 3 aveva gia' provato (senza esito) una ricerca combinata su alcuni di questi.

## Fonti provate e bloccate (non aggirate)

- API di Wikimedia Commons: 429 alla prima richiesta, lasciata stare (programma `giro5_africa_commons.py` pronto, da rilanciare una volta sola piu' tardi).
- IOL (iol.co.za), Guardian Nigeria (guardian.ng): 403. The Star/busrep.co.za: 525. nelsonmandela.org: non raggiungibile. Papers Past: le pagine non restituiscono testo alla lettura. Delpher, Gallica, Chronicling America: non riprovate (bloccate nei giri precedenti).

## Piste per un prossimo giro

1. Testo integrale dell'anteprima IOL del 2004 e dell'articolo The Star su Veenwouden (Wayback Machine, o ricerca a mano nel browser).
2. Clinton Library: schede "White House photos South Africa state dinners" (cena di Vergelegen 1998) e fascicoli del viaggio in Africa 1998; Reagan Library cartella "Traore of Mali 1988 Menu" (cena americana, gia' fuori da questo perimetro).
3. Wayback Machine per le pagine della Presidenza sudafricana sui banchetti 1994-2008 (Pretoria, Tuynhuys).
4. Cartoncini in fotografia su X/Instagram delle presidenze (Ghana, Nigeria, Ruanda): leggibili solo con un browser vero.
5. Le cene di Stato statunitensi per capi africani (Kaunda 1975, Nyerere 1977, Obasanjo 1977, Moi 1980, Rawlings 1999, Mbeki 2000, Kufuor 2008) sono gia' in `usa.json`: non vanno rifatte.
