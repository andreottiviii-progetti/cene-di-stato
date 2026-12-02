# -*- coding: utf-8 -*-
# Giro 4 medioriente - lotto 2 (Turchia storica, Israele 2008, sultano ottomano 1867)
V = lambda vino, cantina=None, annata=None, tipo="altro", paese=None, regione=None: {
    "vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
    "paese_vino": paese, "regione_vino": regione}

DATI = [
{
 "paese": "Turchia",
 "data": "1934",
 "ospitante": "Mustafa Kemal Ataturk, presidente della Repubblica (e' implicito nell'articolo: era lui a controllare tutto il menu)",
 "ospite": "Principe Carlo (Gustavo) di Svezia, in visita in Turchia nel 1934 (la foto d'archivio del ministero dell'Istruzione turco data al 3/10/1934 la visita del principe ereditario svedese Gustavo Adolfo a Ankara)",
 "occasione": "Pranzo/cena ufficiale in visita ufficiale (esempio di 'gastrodiplomazia' di Ataturk)",
 "luogo": "Non indicato; l'articolo parla delle cene ufficiali di Cankaya e dell'Ankara Palas",
 "piatti": [
  "Specialita' turche (non elencate)",
  "Crema di asparagi (servita per il gusto occidentale; Ataturk aveva promosso la coltura degli asparagi vicino a Yalova come 'verdura dei re')",
  "Dolce in onore dell'ospite: Parfait Glace' Stockholm (non e' un gelato svedese, ma un gesto verso l'ospite)",
 ],
 "vini": [
  V("Perle d'Ankara (bianco)", None, None, "bianco", "Turchia", "Ankara"),
  V("Rubis de Cankaya (rosso, in turco 'Yakut')", None, None, "rosso", "Turchia", "Ankara"),
 ],
 "fonti": [
  "https://hurriyetdailynews.com/ataturk-used-gastro-diplomacy-despite-limited-means-in-ankara-147999",
  "https://www.meb.gov.tr/belirligunler/Ataturk/Foto/011/Menu/Menu.htm",
 ],
 "tipo_fonte": "stampa",
 "affidabilita": "bassa",
 "note": "Fonte unica: intervista di Hurriyet Daily News a un esperto citato solo come 'Tan', senza giorno, luogo ne' fonte primaria. Il nome del principe e' scritto 'Karl Gustave'; l'identificazione con la visita del 3/10/1934 e' mia (deduzione dalla foto d'archivio del ministero), da verificare. Le etichette 'Perle d'Ankara' e 'Rubis de Cankaya' sono vini della fattoria statale di Ataturk (da verificare). Pagina ministero: solo foto, nessun menu. [aperta]",
},
{
 "paese": "Israele",
 "data": "2008-06-22",
 "ospitante": "Shimon Peres, presidente di Israele (secondo l'articolo; il titolo parla della casa del primo ministro)",
 "ospite": "Nicolas Sarkozy, presidente della Francia, e Carla Bruni (visita di Stato, con sette ministri francesi)",
 "occasione": "Cena ufficiale kosher per la visita di Stato di Sarkozy in Israele",
 "luogo": "Gerusalemme (titolo: residenza del primo ministro; il testo non lo ribadisce)",
 "piatti": [
  "Antipasto: sashimi di tonno rosso con sorbetto di pomodoro e dragoncello, insalata di asparagi in vinaigrette, nocciole e lime",
  "Piatto principale: ossobuco d'agnello brasato in vino rosso e rosmarino su purè di radici bianche, pomodori affumicati, okra e scalogni brasati; alternativa: filetto di spigola al forno con porri confit, spinaci e acetosa",
  "Dessert: gelato di latte di cocco in brodo freddo di frutto della passione e frutta tropicale, con sigaro croccante ripieno di confit al miele speziato",
 ],
 "vini": [],
 "fonti": ["https://finance.walla.co.il/item/1300899"],
 "tipo_fonte": "stampa",
 "affidabilita": "media",
 "note": "Menu dal quotidiano finanziario Walla (22/6/2008): catering Mazal Taleh (azienda kosher gemella di Food Art), chef Avi Torgeman. Nessun vino o bevanda nominati; il luogo e l'ospitante non sono coerenti tra titolo e testo. Sarkozy in Israele: visita 22-24 giugno 2008 (data = quella dell'articolo). [aperta]",
},
{
 "paese": "Francia",
 "data": "1867",
 "ospitante": "Napoleone III e imperatrice Eugenia (Esposizione universale di Parigi)",
 "ospite": "Sultano Abdulaziz (Impero ottomano), con altri sovrani presenti a Parigi",
 "occasione": "Banchetto durante l'Esposizione universale del 1867, raccontato come esempio di gastrodiplomazia ottomana",
 "luogo": "Parigi",
 "piatti": [
  "Ostriche, salmone, sogliola, pollo al tartufo, selvaggina, filetto di vitello, asparagi, carciofi",
  "Formaggi vari, frutta, gelato e dolci",
  "A un'altra cena, i cuochi francesi prepararono per il gusto ottomano carne con melanzane arrostite e besciamella: piacque tanto al sultano che la ricetta divenne 'hunkar begendi' (leggenda gastronomica)",
 ],
 "vini": [
  V("Vino e champagne per gli altri ospiti (non per il sultano, a cui non fu servito vino ne' carne di maiale)", None, None, "altro", "Francia", None),
 ],
 "fonti": ["https://www.haberturk.com/ozel-icerikler/muhsin-kizilkaya-2291/3899456-sultan-abdulaziz-den-nato-zirvesi-ne-gastro-diplomasi"],
 "tipo_fonte": "stampa",
 "affidabilita": "bassa",
 "note": "Articolo di opinione (Haberturk) che cita lo storico Sehsuvaroglu ('Sultan Aziz'): senza date ne' elenco preciso degli ospiti. L'elenco di sovrani presenti (Alessandro II, Guglielmo I, Francesco Giuseppe) sembra fondere piu' cene (la famosa cena dei Tre Imperatori fu al Cafe Anglais il 7/6/1867 e il sultano arrivo' a Parigi dopo): attendibilita' bassa; la leggenda dell'hunkar begendi e' un racconto popolare. Il pasto va datato e verificato su fonti dell'epoca (Gallica). [aperta]",
},
{
 "paese": "Regno Unito",
 "data": "1867-07",
 "ospitante": "Regina Vittoria",
 "ospite": "Sultano Abdulaziz (Impero ottomano), visita nel Regno Unito",
 "occasione": "Banchetto per il sultano durante il viaggio in Europa del 1867 (raccontato in un articolo di storia della gastrodiplomazia)",
 "luogo": "Regno Unito (luogo non indicato)",
 "piatti": [],
 "vini": [
  V("Acqua (sulla tavola del sultano e nei brindisi in suo onore c'era solo acqua)", None, None, "analcolico", None, None),
 ],
 "fonti": ["https://www.haberturk.com/ozel-icerikler/muhsin-kizilkaya-2291/3899456-sultan-abdulaziz-den-nato-zirvesi-ne-gastro-diplomasi"],
 "tipo_fonte": "stampa",
 "affidabilita": "bassa",
 "note": "Solo un dettaglio sulle bevande (acqua) e sulla macellazione della carne controllata da cuochi portati da Bolu: nessun piatto elencato. Mese luglio 1867 dedotto dalla visita storica del sultano (12-23 luglio), non dall'articolo. [aperta]",
},
]
