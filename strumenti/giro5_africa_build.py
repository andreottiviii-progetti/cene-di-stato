# -*- coding: utf-8 -*-
"""Giro 5 - Africa subsahariana: costruisce dati/esteri/giro5_africa.json e giro5_africa.md.

Fonte e metodo: ricerche web (28) e lettura diretta di pagine pubbliche (WebFetch), 2/12/2026.
I dati sono scritti a mano nel programma (pochi menu); il programma li controlla e scrive i due file.
Uso: python -I giro5_africa_build.py
"""
import json
import os

QUI = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.normpath(os.path.join(QUI, "..", "dati", "esteri"))

V_BRICS = {
    "vino": "Veenwouden (vino ufficiale dei pranzi e delle cene di Stato del vertice; etichetta non precisata)",
    "cantina": "Veenwouden",
    "annata": None,
    "tipo": "non_noto",
    "paese_vino": "Sudafrica",
    "regione_vino": "Paarl",
}

MENU = [
    {
        "paese": "Sudafrica",
        "data": "2023-08-22",
        "ospitante": "Cyril Ramaphosa, presidente del Sudafrica",
        "ospite": "Capi di Stato e di governo dei paesi BRICS (Brasile, Russia, India, Cina) e delegazioni",
        "occasione": "Cena di benvenuto della vigilia del 15° vertice BRICS",
        "luogo": "Johannesburg (Sandton; sala non indicata dalla fonte)",
        "piatti": [
            "KwaZulu-Natal tiger prawns, prawn aioli, prawn jus, grilled squid (gamberoni tigre del KwaZulu-Natal con aioli e jus di gambero e calamaro alla griglia)",
            "Onion and sweet corn bhaji (bhaji di cipolla e mais dolce)",
            "Lemon and lobster aioli, Uphutu crust, naartjie and lobster jus (aioli di limone e astice, crosta di uphuthu [polenta sbriciolata], mandarino e jus di astice)",
            "'Wilderness of Limpopo': potatoes, wild spinach and springbok venison (\"Natura selvaggia del Limpopo\": patate, spinaci selvatici e carne di springbok)",
        ],
        "vini": [V_BRICS],
        "fonti": [
            "https://businessreport.co.za/news/south-africa/2023-08-29-humble-ingredients-with-world-class-appeal-what-chef-wandile-mabaso-fed-brics-leaders",
            "https://busrep.co.za/the-star/news/veenwouden-wine-steals-the-show-at-the-brics-summit-7d40119f-381b-4c21-a8a5-b61ee02913c7",
        ],
        "tipo_fonte": "stampa",
        "affidabilita": "media",
        "note": "Menu dello chef Wandile Mabaso, con i vini scelti dal sommelier Xolani Mancotywa; la cucina era presentata come un viaggio nel Sudafrica indigeno. Le etichette dei vini non sono indicate: la stampa dice solo che Veenwouden era il vino ufficiale delle occasioni di Stato del vertice.",
        "appunti": "Business Report/IOL (articolo del 29/8/2023 sul menu dei tre giorni) aperto con WebFetch: piatti letti li'. Il giorno e' scritto come 'martedi'': vertice 22-24/8/2023, quindi 22/8. Pagina IOL originale: 403, lasciata stare. Articolo The Star/Business Report su Veenwouden: 525 all'apertura, il dato sul vino viene dal riassunto del motore di ricerca (da riverificare). I vini sono 'compilati dal sommelier' ma nessuna etichetta e' nominata. Non e' certo che le portate elencate siano tutte quelle della serata (frammenti dell'articolo).",
    },
    {
        "paese": "Sudafrica",
        "data": "2023-08-23",
        "ospitante": "Cyril Ramaphosa, presidente del Sudafrica",
        "ospite": "Capi di Stato e di governo dei paesi BRICS, leader africani e del Sud globale, rappresentanti di organismi internazionali",
        "occasione": "Spettacolo culturale e banchetto di Stato del 15° vertice BRICS",
        "luogo": "Gallagher Convention Centre, Midrand (Johannesburg)",
        "piatti": [
            "Karoo lamb (agnello del Karoo)",
        ],
        "vini": [V_BRICS],
        "fonti": [
            "https://www.gov.za/news/speeches/president-cyril-ramaphosa-xv-brics-summit-cultural-performance-and-state-banquet-23",
            "https://businessreport.co.za/news/south-africa/2023-08-29-humble-ingredients-with-world-class-appeal-what-chef-wandile-mabaso-fed-brics-leaders",
            "https://www.sanews.gov.za/south-africa/brics-diversity-its-greatest-strength",
        ],
        "tipo_fonte": "stampa",
        "affidabilita": "media",
        "note": "Banchetto di Stato di Ramaphosa per il vertice BRICS: il piatto forte era l'agnello del Karoo e lo chef Wandile Mabaso ha dedicato una portata a ciascuno dei cinque paesi BRICS (non elencate). Nel discorso di brindisi il presidente ha presentato la serata come un viaggio tra le culture e i cibi del Sudafrica.",
        "appunti": "Il discorso ufficiale (gov.za, 23/8/2023) nomina lo chef Mabaso e il sommelier Mancotywa ma non elenca piatti ne' vini. L'articolo Business Report dice 'banquet dinner at Gallagher Estate' e 'Karoo lamb'; il luogo 'Gallagher Convention Centre' viene dal riassunto di una ricerca su sanews.gov.za (non aperto). Il giorno dopo (24/8) ci fu un 'China banquet' di fusione sudafricano-cinese, senza piatti elencati (liquore cinese Fenjiu, da un articolo del Daily News non aperto). Menu parziale: manca l'elenco completo.",
    },
    {
        "paese": "Sudafrica",
        "data": "2004-04-27",
        "ospitante": "Thabo Mbeki, presidente del Sudafrica",
        "ospite": "Circa 1.500 ospiti tra capi di Stato (circa 40) e capi di governo stranieri e invitati",
        "occasione": "Pranzo per i capi di Stato dopo l'insediamento del secondo mandato di Mbeki",
        "luogo": "Tenda (marquee) nella tenuta di Bryntirion, Pretoria",
        "piatti": [
            "Smoked chicken breast (petto di pollo affumicato)",
            "Chargrilled fillet of beef (filetto di manzo alla brace)",
            "Oxtail (coda di bue)",
            "Morogo (verdura selvatica sudafricana, tipo spinacio)",
            "Chakalaka (contorno piccante di verdure)",
            "Dessert (dolce, non precisato)",
        ],
        "vini": [],
        "fonti": [
            "https://www.iol.co.za/news/south-africa/astronomic-gastronomic-menu-for-big-bash-211327",
            "https://mg.co.za/article/2004-04-26-pretoria-ready-for-mbekis-r90m-bash/",
        ],
        "tipo_fonte": "stampa",
        "affidabilita": "bassa",
        "note": "Menu annunciato alla vigilia dallo chef Ryan Donald per le giornate di insediamento; la stampa non conferma i piatti realmente serviti. Nessun vino indicato.",
        "appunti": "Fonte unica: anteprima IOL di Eleanor Momberg (pagina 403 alla lettura diretta; dettagli letti nel riassunto del motore di ricerca, da riverificare). Mail & Guardian del 26/4/2004 aperto: conferma pranzo alle 14 e date, ma nessun piatto. Data del giorno: 27/4/2004.",
    },
    {
        "paese": "Sudafrica",
        "data": "2004-04-27",
        "ospitante": "Thabo Mbeki, presidente del Sudafrica",
        "ospite": "Circa 3.500 invitati (cittadini e delegazioni) all'insediamento",
        "occasione": "Pranzo di festa dopo l'insediamento del secondo mandato di Mbeki",
        "luogo": "Union Buildings, Pretoria",
        "piatti": [
            "Rooibos-smoked kabeljou (kabeljou, pesce di mare sudafricano, affumicato al rooibos)",
            "Franschhoek salmon trout (trota salmonata di Franschhoek)",
            "Butter-fried Karoo leg of lamb (cosciotto di agnello del Karoo fritto nel burro)",
            "Tripe (trippa)",
            "Smoked ostrich (struzzo affumicato)",
            "Durban roast chicken (pollo arrosto alla maniera di Durban)",
            "Morogo (verdura selvatica sudafricana)",
            "Samp and beans (mais spezzato con fagioli)",
        ],
        "vini": [],
        "fonti": [
            "https://www.iol.co.za/news/south-africa/astronomic-gastronomic-menu-for-big-bash-211327",
        ],
        "tipo_fonte": "stampa",
        "affidabilita": "bassa",
        "note": "Menu annunciato alla vigilia dallo chef Ryan Donald, con piatti della tradizione sudafricana; la stampa non conferma i piatti realmente serviti. Nessun vino indicato.",
        "appunti": "Stessa anteprima IOL dell'altro pranzo del giorno; lettura solo tramite riassunto del motore di ricerca (pagina 403). Da riverificare con il testo integrale (Wayback Machine o Lexis).",
    },
]

CAMPI = ["paese", "data", "ospitante", "ospite", "occasione", "luogo", "piatti", "vini",
         "fonti", "tipo_fonte", "affidabilita", "note", "appunti"]
CAMPI_VINO = ["vino", "cantina", "annata", "tipo", "paese_vino", "regione_vino"]


def controlla(menu):
    for m in menu:
        for c in CAMPI:
            assert c in m, (m["data"], c)
        assert m["tipo_fonte"] in ("ufficiale", "stampa", "archivio", "asta")
        assert m["affidabilita"] in ("alta", "media", "bassa")
        for v in m["vini"]:
            for c in CAMPI_VINO:
                assert c in v, (m["data"], c)
            assert v["tipo"] in ("bollicine", "bianco", "rosato", "rosso", "dolce", "fortificato", "non_noto")


def scrivi_md(menu):
    per_paese = {}
    for m in menu:
        per_paese.setdefault(m["paese"], []).append(m)
    r = []
    r.append("# Giro 5 - Africa subsahariana: rapporto\n")
    r.append("Ricerche web usate: 28 su circa 30, piu' circa 14 pagine aperte direttamente. File dei dati: `giro5_africa.json`, costruito da `strumenti/giro5_africa_build.py`.\n")
    r.append("## Paesi con menu trovati\n")
    r.append("| Paese | Menu | Con piatti | Con vini | Con annate |")
    r.append("|---|---|---|---|---|")
    for p, ms in per_paese.items():
        r.append("| %s | %d | %d | %d | %d |" % (
            p, len(ms), sum(1 for m in ms if m["piatti"]), sum(1 for m in ms if m["vini"]),
            sum(1 for m in ms if any(v["annata"] for v in m["vini"]))))
    r.append("")
    r.append("- **Sudafrica 2023-08-22 e 2023-08-23, vertice BRICS (Ramaphosa).** Cena di benvenuto con quattro piatti (gamberoni del KwaZulu-Natal, bhaji, aioli di astice con uphuthu, springbok) e banchetto con agnello del Karoo. Lo chef era Wandile Mabaso, il sommelier Xolani Mancotywa. Vino: solo il fornitore (Veenwouden, vino ufficiale delle cene di Stato del vertice), nessuna etichetta ne' annata. Il banchetto e' parziale.")
    r.append("- **Sudafrica 2004-04-27, insediamento di Mbeki.** Due pranzi (capi di Stato; Union Buildings) con i piatti annunciati dalla vigilia dallo chef Ryan Donald. Affidabilita bassa: anteprima, senza conferma dei piatti serviti, letta tramite riassunto perche' la pagina IOL risponde 403.")
    r.append("")
    r.append("Totale: %d menu, tutti con piatti, %d con vini (nessun vino con etichetta e annata)." % (
        len(menu), sum(1 for m in menu if m["vini"])))
    r.append("")
    r.append("## Paesi cercati SENZA risultato (dove)\n")
    r.append("- **Sudafrica, altre cene.** Insediamento di Mandela 1994 (solo discorsi), visita della Regina nel 1995 (nessun menu online), cena di Mandela per Clinton a Vergelegen il 27/3/1998 (confermata dalla Clinton Library, nessun menu), G20 Johannesburg novembre 2025 (cena offerta con la sponsorizzazione di Naspers, nessun menu), Ramaphosa per Xi Jinping a Pretoria (solo brindisi), insediamenti 2019 e 2024 (2019: chef Siba Mtongana e bollicine House of BNG, nessun piatto elencato).")
    r.append("- **Ruanda.** Banchetti di Kagame (Nyusi, CHOGM 2022, corpo diplomatico 2026): fotografie e discorsi, nessun piatto (New Times, paulkagame.rw).")
    r.append("- **Ghana.** Banchetto per Kamala Harris (27/3/2023, Jubilee House): GBC scrive solo \"piatti della cucina ghanese\"; il rapporto della stampa al seguito americana descrive la tenda e gli ospiti, non il cibo. Visita del presidente Steinmeier 2017: nel programma solo il discorso.")
    r.append("- **Nigeria.** Insediamento di Tinubu 2023: esiste un pranzo, nessun menu (l'articolo del Guardian Nigeria e' un elenco di suggerimenti, e risponde 403). Cena di Stato di Abuja per la Regina 2003 e per Xi: nessun risultato.")
    r.append("- **Tanzania.** Cena ufficiale per Obama a Dar es Salaam (1/7/2013): il cartoncino aveva una giraffa, nessun piatto in chiaro (archivio della Casa Bianca di Obama).")
    r.append("- **Senegal.** Cena di Stato per Macron a Dakar (2/2/2018): solo cronaca; menustory.com non ha il menu. Nessun dato per Gabon, Camerun, Madagascar, Mali, Zaire.")
    r.append("- **Angola, Mozambico, Capo Verde.** Ricerca in portoghese (\"ementa\", \"jantar de Estado\"): solo i programmi delle visite, mai le portate.")
    r.append("- **Repubblica Centrafricana.** Incoronazione di Bokassa 1977: descritta (240 tonnellate di cibo, caviale), nessun cartoncino ne' elenco di piatti.")
    r.append("- **Visite di re e presidenti europei in Africa.** Germania (Steinmeier in Ghana 2017, Botswana 2018, Etiopia 2019): nei programmi solo i discorsi. Paesi Bassi (Sudafrica 2023, Kenya 2025): nessun menu pubblicato.")
    r.append("- **Non cercati per budget o poca speranza:** Uganda, Zambia, Zimbabwe, Botswana, Namibia, Benin, Togo, Burkina Faso, Niger, Mauritius, Seychelles, Eswatini, Lesotho, Malawi, Sudan, Sud Sudan, Somalia, Gibuti, Eritrea, RD Congo, Congo. Giro 3 aveva gia' provato (senza esito) una ricerca combinata su alcuni di questi.")
    r.append("")
    r.append("## Fonti provate e bloccate (non aggirate)\n")
    r.append("- API di Wikimedia Commons: 429 alla prima richiesta, lasciata stare (programma `giro5_africa_commons.py` pronto, da rilanciare una volta sola piu' tardi).")
    r.append("- IOL (iol.co.za), Guardian Nigeria (guardian.ng): 403. The Star/busrep.co.za: 525. nelsonmandela.org: non raggiungibile. Papers Past: le pagine non restituiscono testo alla lettura. Delpher, Gallica, Chronicling America: non riprovate (bloccate nei giri precedenti).")
    r.append("")
    r.append("## Piste per un prossimo giro\n")
    r.append("1. Testo integrale dell'anteprima IOL del 2004 e dell'articolo The Star su Veenwouden (Wayback Machine, o ricerca a mano nel browser).")
    r.append("2. Clinton Library: schede \"White House photos South Africa state dinners\" (cena di Vergelegen 1998) e fascicoli del viaggio in Africa 1998; Reagan Library cartella \"Traore of Mali 1988 Menu\" (cena americana, gia' fuori da questo perimetro).")
    r.append("3. Wayback Machine per le pagine della Presidenza sudafricana sui banchetti 1994-2008 (Pretoria, Tuynhuys).")
    r.append("4. Cartoncini in fotografia su X/Instagram delle presidenze (Ghana, Nigeria, Ruanda): leggibili solo con un browser vero.")
    r.append("5. Le cene di Stato statunitensi per capi africani (Kaunda 1975, Nyerere 1977, Obasanjo 1977, Moi 1980, Rawlings 1999, Mbeki 2000, Kufuor 2008) sono gia' in `usa.json`: non vanno rifatte.")
    r.append("")
    return "\n".join(r)


def main():
    controlla(MENU)
    with open(os.path.join(DEST, "giro5_africa.json"), "w", encoding="utf-8") as f:
        json.dump(MENU, f, ensure_ascii=False, indent=1)
    with open(os.path.join(DEST, "giro5_africa.md"), "w", encoding="utf-8") as f:
        f.write(scrivi_md(MENU))
    print("scritti %d menu in %s" % (len(MENU), DEST))


if __name__ == "__main__":
    main()
