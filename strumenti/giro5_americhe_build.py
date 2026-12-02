# -*- coding: utf-8 -*-
"""Giro 5, sigla "americhe": costruisce dati/esteri/giro5_americhe.json e giro5_americhe.md
dalle voci di giro5_americhe_dati.py. Rilanciabile (sovrascrive i due file)."""
import json, os, sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from giro5_americhe_dati import LISTA  # noqa: E402

BASE = r"C:\Users\davide\Desktop\ClaudeTower\cene-di-stato\dati\esteri"
OUT = os.path.join(BASE, "giro5_americhe.json")
OUTMD = os.path.join(BASE, "giro5_americhe.md")
CAMPI = ["paese", "data", "ospitante", "ospite", "occasione", "luogo", "piatti", "vini", "fonti",
         "tipo_fonte", "affidabilita", "note", "appunti"]

out = [{k: x[k] for k in CAMPI} for x in LISTA]
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)

c, cp, cv, ca = Counter(), Counter(), Counter(), Counter()
for x in out:
    c[x["paese"]] += 1
    cp[x["paese"]] += 1 if x["piatti"] else 0
    cv[x["paese"]] += 1 if x["vini"] else 0
    ca[x["paese"]] += 1 if any(w["annata"] for w in x["vini"]) else 0
righe = "\n".join("| %s | %d | %d | %d | %d |" % (p, c[p], cp[p], cv[p], ca[p]) for p in sorted(c))
tot = "| **Totale** | %d | %d | %d | %d |" % (len(out), sum(cp.values()), sum(cv.values()), sum(ca.values()))

MD = """# Giro 5, sigla "americhe": America centrale, Sud America e Caraibi (paesi non ancora presenti)

Dati: `giro5_americhe.json` (%d menù), costruito da `strumenti/giro5_americhe_build.py` con le voci in `strumenti/giro5_americhe_dati.py` (rilanciabile). Ricerche web usate: circa 29 su 30; molte pagine aperte direttamente.

## Numeri per paese (menù totali / con piatti / con vini / con annate)
| Paese (campo "paese") | Menù | Piatti | Vini | Annate |
|---|---|---|---|---|
%s
%s

Nota: tra i "vini" ci sono anche voci generiche ("vino non specificato", punch al rum). Nessuna annata trovata: i menù recenti non nominano le etichette e quelli dell'Ottocento (NYPL) non riportano annate.

## Paesi trovati
- **Costa Rica (3)**: pranzo di Solís per il passaggio dei poteri 2014 (con il principe delle Asturie), cocktail di Chaves 2022, cena di Stato per Bukele 2024 (solo il tipo di vino).
- **Ecuador (1)**: pranzo di Moreno per le delegazioni al cambio di comando, maggio 2017 (chef Carlos Gallardo).
- **Repubblica Dominicana (2)**: pranzo per l'insediamento di Abinader, 16/8/2020 (menù completo da un preventivo pubblicato; tra gli ospiti Pompeo e il presidente di Haiti), e cena d'albergo per il presidente Heureaux, 1889 (NYPL).
- **Trinidad e Tobago (1)**: cena del Vertice delle Americhe, 18/4/2009 (CBS News).
- **Giamaica (2)**: ricevimento per la Regina a King's House e suoi pasti, febbraio 2002 (Jamaica Observer).
- **Bahamas (2)**: banchetto della Legislatura per Flagler, 1898, e cena dei cittadini per il governatore Shea, 1890 (NYPL, con vini).
- **Panama (1)**: banchetto per de Lesseps, 1886 (NYPL, vini con nomi di cantina; associazione privata, non Stato).
- **Venezuela (1)**: banchetto del commissario venezuelano a New York, 1892 (NYPL).

## Fonti nuove o diverse da quelle dei giri 3 e 4
- **Teletica, Diario Extra, CRHoy, Semanario Universidad, Observador (Costa Rica)**: stampa locale con i menù dei passaggi di poteri.
- **Expreso (Ecuador)**: menù dello chef per i capi di Stato del 2017.
- **Diario Libre (Rep. Dominicana)**: preventivo del catering dell'insediamento 2020 con tutti i piatti.
- **CBS News "Food fit for a president"**: rassegna dei pasti ufficiali di Obama, con la cena del Vertice di Trinidad.
- **Jamaica Observer (archivio 2002)**: la cucina della visita reale.
- **NYPL**: nuova scansione del dataset già in locale (`strumenti/giro5_americhe_nypl.py`: 134 candidati con parole chiave dei paesi del perimetro, quasi tutti menù d'albergo e di piroscafi); usati i 5 con carattere di banchetto (`giro5_americhe_nypl_voci.py` estrae i piatti).

## Cercato SENZA risultato (dove)
- **Colombia**: Casa de Nariño (insediamento Petro 2022: solo feste e preventivi); cena di benvenuto della Cumbre de las Américas a Cartagena (12-14/4/2012, Castello di San Felipe): "menù tenuto in segreto" (Panamá América, Cancillería). Cena di Stato a Buckingham Palace per Santos (1/11/2016): già nei dati; da completare con piatti (sogliola di Dover con gamberetti allo zafferano, fagiano arrosto con crauti, porto e tartufo, entremets di mango e frutto della passione, da NowToLove) e vini (Gusbourne Blanc de Blancs 2007, Dog Point Chardonnay 2011, Château Pichon-Longueville Baron 1990, da Decanter via ricerca web, testo non aperto).
- **Uruguay**: insediamento Orsi 1/3/2025 (gub.uy: solo foto), cene di Stato: niente.
- **Bolivia**: insediamento di Rodrigo Paz 8/11/2025: nessun menù.
- **Panama**: insediamento Mulino 1/7/2024; Cumbre de las Américas 2015 (banchetto a Panamá Viejo, chef Charlie Collins, menù non rivelato per sicurezza): niente.
- **Guatemala, Honduras, El Salvador, Nicaragua, Haiti**: Cumbre Iberoamericana di Antigua Guatemala 2018, cena del re Felipe VI a El Pardo (19/4/2021 con Abinader e Giammattei: solo conferma, nessun menù), insediamento Bukele: nessun menù.
- **Repubblica Dominicana**: insediamento 2024 e Cumbre Iberoamericana di Santo Domingo 2023: pranzo e ricevimenti confermati, menù non trovato.
- **Venezuela, Guyana, Barbados, Grenada, Santa Lucia, San Vincenzo, Dominica, Saint Kitts e Nevis**: niente. Antigua e Barbuda: solo la cena CHOGM 2026, già nei dati sotto "Commonwealth (CHOGM)". Re Carlo III in visita di Stato in Guyana (29-30/10/2026): ricevimento a State House con rum speciale, nessun menù pubblicato; Bahamas (27-29/10/2026): nessun menù.
- **Giamaica**: visita dei duchi di Cambridge 2022 e cena di Stato della Regina del 1966: nessun menù; resta solo il 2002.
- **Costa Rica 7/5/2026** (cena di Chaves al Teatro Nacional con Felipe VI, Kast, Arévalo, Abinader e 89 delegazioni): confermata, ma nessun giornale dà piatti né vini, quindi non inserita.

## Fonti provate e bloccate
- **Wikimedia Commons (API)**: risponde 429 (troppe richieste dal nostro indirizzo) già alla prima richiesta; non riprovato (`strumenti/giro5_americhe_commons.py`, pronto da rilanciare più tardi, una sola volta).
- presidencia.gob.do (403), obama.artifacts.archives.gov (403), Decanter (testo troncato), Hello! (parziale).
- Non provati per fine delle ricerche: Hemeroteca BNE, Chronicling America (blocco Cloudflare già noto), Delpher (in blocco 429 dal giro 4).

## Dubbi e avvertenze
- **Ecuador 2017**: data solo "2017-05"; piatti ricostruiti da un riassunto in inglese della pagina, non dal testo spagnolo integrale ("pintada" da verificare).
- **Costa Rica 2024 (Bukele)**: senza piatti, solo tipo di vino (52 bottiglie di Pinot bianco, a carico della banca BCIE); data 11 o 12 novembre secondo le fonti.
- **Trinidad 2009**: l'ospitante è dedotto (la fonte non lo nomina).
- **Repubblica Dominicana 2020**: una prima ricerca lo datava 2024; la pagina aperta dice 16/8/2020 (primo mandato), data adottata.
- Le voci NYPL dell'Ottocento (Bahamas, Panama, Venezuela, Santo Domingo) sono banchetti civici o privati, non cene di Stato: il coordinatore può scartarle o tenerle come storia dei vini per l'area.
""" % (len(out), righe, tot)
with open(OUTMD, "w", encoding="utf-8") as f:
    f.write(MD)
print(len(out), "voci; paesi:", dict(c))
