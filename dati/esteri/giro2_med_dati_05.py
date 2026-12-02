def _c(data, ospite, occ, piatti, fonti, aff, note, ospitante="Isaac Herzog (Presidente di Israele)", luogo="Residenza del Presidente (Beit HaNassi), Gerusalemme"):
    return {"paese":"Israele","data":data,"ospitante":ospitante,"ospite":ospite,"occasione":occ,"luogo":luogo,"piatti":piatti,"vini":[],"fonti":fonti,"tipo_fonte":"stampa","affidabilita":aff,"note":note}

CENE = [
_c("2022-11-28","Egils Levits (Presidente della Lettonia), visita di Stato","Cena di Stato in onore del presidente lettone",
 ["Panino a lievito madre e pretzel di Gerusalemme con pomodoro grattugiato e tapenade di olive al timo","Zuppa di zucca arrostita","Osso buco di vitello (opzione vegetariana)","Panna cotta al latte di mandorla con scaglie di cioccolato speziato"],
 ["https://jpost.com/opinion/article-724059"],"media",
 "[aperta] Jerusalem Post, rubrica Grapevine del 30/11/2022: la cena era di lunedi' (data dedotta: 28/11/2022). Chef Haim Sabag (Maasia Catering). L'articolo non nomina alcun vino: la cena era cucinata in una cucina temporanea nel patio. Cucina probabilmente kasher."),
_c("2023-05-09","William Ruto (Presidente del Kenya), visita di Stato","Cena di Stato in onore del presidente keniota",
 ["Piatto principale: branzino scottato (di solito il menu prevede medaglioni di manzo; qui nessuna carne)"],
 ["https://www.jpost.com/opinion/article-742776","https://www.kenyans.co.ke/news/89270-protocol-changes-ruto-rachel-went-through-jerusalem-high-profile-dinner"],"media",
 "[aperta] Jerusalem Post (aperta); la pagina di Kenyans.co.ke non e' stata aperta. Data dedotta dall'articolo del 13/05/2023 ('martedi' di questa settimana'). Solo il piatto principale e' noto; nessun vino nominato."),
_c("2023-08","Hakainde Hichilema (Presidente dello Zambia), visita di Stato","Cena di Stato in onore del presidente dello Zambia",
 ["Tortellini ai funghi in crema di mais e brodo di miso","Ossobuco di agnello con crema di mais, pistacchi e agrumi (opzione vegetariana: torta di foglie di vite con riso, erbe e verdure, ratatouille, pomodorini e tahina)","Tartufo cremoso al cioccolato"],
 ["https://www.jpost.com/israel-news/article-753607"],"media",
 "[aperta] Jerusalem Post, articolo del 4/8/2023; giorno esatto non indicato. Catering Mattiya. Nessun vino nominato. Una rubrica del giornale scrive che col presidente Herzog il menu cambia ogni volta."),
]

CENE.append({"paese":"Emirati Arabi Uniti","data":"2023-07-15","ospitante":"Mohamed bin Zayed Al Nahyan (Presidente degli Emirati Arabi Uniti)","ospite":"Narendra Modi (Primo ministro dell'India), visita ufficiale","occasione":"Banchetto ufficiale in onore del premier indiano, interamente vegetariano","luogo":"Palazzo presidenziale Qasr Al Watan, Abu Dhabi",
"piatti":["Antipasto: insalata di harees (grano) e datteri con verdure locali biologiche","Secondo: verdure grigliate con salsa masala","Principale: lenticchie nere e harees con cavolfiore e carote al tandoori","Dessert: frutta di stagione"],
"vini":[],"fonti":["https://www.slurrp.com/amp/article/uae-president-honours-pm-modis-visit-with-full-vegetarian-banquet-meal-details-inside-1689426332562"],"tipo_fonte":"stampa","affidabilita":"media",
"note":"[aperta] Slurrp (articolo del 15/7/2023; la data esatta del banchetto e' dedotta dalla visita). Menu senza latticini e uova per rispetto dell'ospite. Bevande non citate; negli Emirati i banchetti ufficiali di norma non servono alcol, ma la fonte non lo dice."})
