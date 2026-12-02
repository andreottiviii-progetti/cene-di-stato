def V(vino, cantina=None, annata=None, tipo="altro", pv=None, rv=None):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo, "paese_vino": pv, "regione_vino": rv}

LISTA = [
{"paese": "Nuova Zelanda", "data": "1967-10-10", "ospitante": "Governo neozelandese (primo ministro Keith Holyoake)", "ospite": "Sir Bernard Fergusson, governatore generale, a fine mandato", "occasione": "Pranzo di Stato di commiato dal governatore generale", "luogo": "Parliament House, Wellington",
 "piatti": ["Grapefruit Maraschino", "Pan Fried Whitebait Fritters, Lemon Slice / Crumbed Fillet of Flounder, Tartare Sauce", "Roast Canterbury Lamb, Mint Sauce / Braised York Ham, Pineapple Sauce", "Garden Green Peas / Steamed New Potatoes", "Fresh Strawberries, Whipped Cream / Bellamy's Trifle", "Dessert", "Coffee"],
 "vini": [V("Dry Sack (sherry)", "Williams and Humbert", None, "liquore", "Spagna", "Jerez"),
          V("Champagne Mumm (annata letta 1955, incerta)", "Mumm", 1955, "champagne", "Francia", "Champagne"),
          V("Pyramid (porto)", "Robertson's", None, "liquore", "Portogallo", "Douro")],
 "fonti": ["https://www.flickr.com/photos/archivesnz/10567943663/", "https://digitalnz.org/records/32384974"], "tipo_fonte": "archivio", "affidabilita": "alta",
 "note": "[aperta] Cartoncino del menù conservato negli Archivi Nazionali della Nuova Zelanda (rif. ACGO 8363 IA 31 8/120), foto su Flickr con licenza CC-BY; letto dall'immagine. Brindisi alla Regina e al governatore generale. L'annata dello champagne sembra 1955 ma la scritta è piccola (potrebbe essere 1953). Non è una cena per un ospite straniero: è un pranzo di Stato di commiato. Il solo vino neozelandese non compare: sherry, champagne e porto."},
{"paese": "Taiwan", "data": "2025-06", "ospitante": "Lai Ching-te (presidente di Taiwan)", "ospite": "Bernardo Arévalo (presidente del Guatemala)", "occasione": "Banchetto di Stato", "luogo": "Ufficio presidenziale, Taipei",
 "piatti": ["Yuanyang xiaqiu 鴛鴦蝦球 (palline di gambero 'anatre mandarine', con gamberi del Guatemala; il nome simboleggia l'amicizia tra i due paesi)"],
 "vini": [],
 "fonti": ["https://www.cna.com.tw/news/aipl/202602170100.aspx", "https://english.president.gov.tw/news/7198"], "tipo_fonte": "stampa", "affidabilita": "bassa",
 "note": "[aperta] Agenzia CNA (febbraio 2026): cita un solo piatto del banchetto, non il menù intero; il giorno esatto non è dato (Ufficio presidenziale: 5 giugno 2025, a mezzogiorno). Nessuna bevanda citata. Nel menù tipico si contano 6-7 piatti principali più frutta e dessert, senza pinne di squalo né nidi di rondine."},
{"paese": "Taiwan", "data": "2025-11", "ospitante": "Lai Ching-te (presidente di Taiwan)", "ospite": "Feleti Teo (primo ministro di Tuvalu) e consorte", "occasione": "Banchetto di Stato", "luogo": "Ufficio presidenziale, Taipei",
 "piatti": ["Tonno obeso (大目鮪) scottato con olio 'hu-di' 壺底油 (piatto pensato per l'accordo di cooperazione sulla pesca firmato durante la visita)"],
 "vini": [],
 "fonti": ["https://www.cna.com.tw/news/aipl/202602170100.aspx"], "tipo_fonte": "stampa", "affidabilita": "bassa",
 "note": "[aperta] Agenzia CNA: un solo piatto citato, menù intero non pubblicato lì; traduzione del nome mia. Nessuna bevanda citata."},
]
