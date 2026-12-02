# -*- coding: utf-8 -*-
"""Riconoscimento di cantina, annata, tipo e regione a partire dall'etichetta cosi' come scritta
nei menu storici (es. 'Chappellet Chardonnay "Napa Valley" 2003').
La regione e' DEDOTTA dalla cantina (non e' scritta nel menu) e il campo 'regione_vino' la riporta
con il suffisso '(dedotta)' quando non era nel testo."""
import re
from usa_lib import W, US

# (regex dell'inizio etichetta, nome canonico cantina, regione, paese)
P = [
    # --- California ---
    (r"Paul Mass?on", "Paul Masson", "California (Santa Cruz Mountains)"),
    (r"Charles Krug", "Charles Krug", "California (Napa Valley)"),
    (r"Louis M[ai]rtini|Louise Martini", "Louis M. Martini", "California (Napa Valley)"),
    (r"Beaulieu|B\.V\.", "Beaulieu Vineyard", "California (Napa Valley)"),
    (r"Schramsb[eu]rg", "Schramsberg", "California (Napa Valley)"),
    (r"Almaden", "Almaden", "California"),
    (r"Wente Bro(?:s\.?|thers)", "Wente Bros.", "California (Livermore Valley)"),
    (r"Simi", "Simi", "California (Sonoma)"),
    (r"Korbel", "Korbel", "California (Russian River Valley)"),
    (r"Dry Creek", "Dry Creek Vineyard", "California (Sonoma)"),
    (r"Sebastiani|Sabastiani|Sebastini", "Sebastiani", "California (Sonoma)"),
    (r"Mirassou", "Mirassou", "California"),
    (r"Robert Mondavi|Robert Mond", "Robert Mondavi", "California (Napa Valley)"),
    (r"Chandon", "Domaine Chandon", "California (Napa Valley)"),
    (r"Hann?s Kornell?|Hans Kornell", "Hanns Kornell", "California (Napa Valley)"),
    (r"Inglenook", "Inglenook", "California (Napa Valley)"),
    (r"Freemark Abbey|Sreemark Abbe", "Freemark Abbey", "California (Napa Valley)"),
    (r"Newton", "Newton", "California (Napa Valley)"),
    (r"Swanson", "Swanson", "California (Napa Valley)"),
    (r"Mumm Cuvee Napa(?: Valley)?|Mumm Napa(?: Valley)?|Mumm", "Mumm Napa", "California (Napa Valley)"),
    (r"Marimar Torres|Miramar Torres", "Marimar Torres", "California (Sonoma)"),
    (r"Artesa", "Artesa", "California (Carneros)"),
    (r"Gloria Ferrer", "Gloria Ferrer", "California (Carneros)"),
    (r"Long Vineyards?", "Long Vineyards", "California (Napa Valley)"),
    (r"Chimney Rock", "Chimney Rock", "California (Napa Valley)"),
    (r"S\. Anderson", "S. Anderson", "California (Napa Valley)"),
    (r"Justin", "Justin", "California (Paso Robles)"),
    (r"Pride Mountain", "Pride Mountain Vineyards", "California (Napa Valley / Sonoma)"),
    (r"Etude", "Etude", "California (Napa Valley)"),
    (r"Wild Horse", "Wild Horse", "California (Central Coast)"),
    (r"Domaine Carneros", "Domaine Carneros", "California (Carneros)"),
    (r"Talley", "Talley", "California (Arroyo Grande Valley)"),
    (r"Jordan", "Jordan", "California (Sonoma)"),
    (r"St\.? Clement", "St. Clement", "California (Napa Valley)"),
    (r"Ridge", "Ridge Vineyards", "California"),
    (r"Iron Horse", "Iron Horse", "California (Sonoma)"),
    (r"Chalone", "Chalone", "California (Monterey)"),
    (r"Rabbit Ridge", "Rabbit Ridge", "California (Sonoma)"),
    (r"Shafer", "Shafer", "California (Napa Valley)"),
    (r"Roederer", "Roederer Estate", "California (Anderson Valley)"),
    (r"Cuvaison", "Cuvaison", "California (Carneros)"),
    (r"Pecota|Robert Pecota", "Robert Pecota", "California (Napa Valley)"),
    (r"Sanford", "Sanford", "California (Santa Barbara)"),
    (r"Talbott", "Talbott", "California (Monterey)"),
    (r"Chappellet", "Chappellet", "California (Napa Valley)"),
    (r"Hartford Court", "Hartford Court", "California (Russian River Valley)"),
    (r"Mer Soleil", "Mer Soleil", "California (Monterey)"),
    (r"Peter Michael", "Peter Michael", "California (Sonoma)"),
    (r"Greg Norman", "Greg Norman Estates", "California (Santa Barbara)"),
    (r"Beringer", "Beringer", "California (Napa Valley)"),
    (r"Clos Pegase", "Clos Pegase", "California (Napa Valley)"),
    (r"Dominus", "Dominus", "California (Napa Valley)"),
    (r"HDV", "Hyde de Villaine (HDV)", "California (Carneros)"),
    (r"Stags Leap Wine Cellars", "Stag's Leap Wine Cellars", "California (Napa Valley)"),
    (r"Bonny Doon", "Bonny Doon", "California (Santa Cruz)"),
    (r"Soter", "Soter", "Oregon (Willamette Valley)"),
    (r"Honig", "Honig", "California (Napa Valley)"),
    (r"Spring Mountain", "Spring Mountain Vineyard", "California (Napa Valley)"),
    (r"(?:New York )?Taylor", "Taylor", "New York (Finger Lakes)"),
    (r"Great Western", "Great Western", "New York (Finger Lakes)"),
    (r"Gold Seal", "Gold Seal", "New York (Finger Lakes)"),
    (r"Macari", "Macari", "New York (Long Island)"),
    (r"Paumanok", "Paumanok", "New York (Long Island)"),
    (r"(?:Chateau )?Ste\.? Mich?elle|Saint Michelle|St\.? Michele|Ste\.? Michelle", "Chateau Ste. Michelle", "Washington"),
    # --- Oregon / Virginia ---
    (r"Beaux Freres", "Beaux Freres", "Oregon (Willamette Valley)"),
    (r"Rex Hill", "Rex Hill", "Oregon (Willamette Valley)"),
    (r"Ponzi", "Ponzi", "Oregon (Willamette Valley)"),
    (r"Argyle", "Argyle", "Oregon (Willamette Valley)"),
    (r"Horton", "Horton", "Virginia"),
    (r"Sterling", "Sterling Vineyards", "California (Napa Valley)"),
    (r"Buena Vista", "Buena Vista", "California (Sonoma)"),
    (r"Tabor Hill", "Tabor Hill", "Michigan"),
    (r"BV Beaufort|BV", "Beaulieu Vineyard", "California (Napa Valley)"),
    (r"Paul Mason Rare Sherry|Paul Masson Rare Sherry", "Paul Masson", "California"),
]
P = [(re.compile(r"^(?:" + a + r")(?=[\s.]|$)\.?\s*", re.I), b, c) for a, b, c in P]

_YEAR = re.compile(r"\s*\(?\b((?:19|20)\d\d)\)?\s*$")
_PAREN_REG = re.compile(r"\s*\((California|Oregon|Washington|New York|Virginia)\)\s*", re.I)


def tipo_da_etichetta(s):
    t = s.lower()
    if re.search(r"sherry|\bport\b|madeira", t):
        return "fortificato"
    if re.search(r"champagne|au naturel|\bbrut\b|blanc de blancs?|blancs de blancs?|blanc de noirs?|cuvee|cuv[ée]e|sparkling|extra dry|naturel|natural|nature\b|demi-sec|cr[eé]mant|\bdvx\b|white house cuv|l.ermitage|millennium|wedding|le r[eê]ve|\bj\b|iron horse.*(classic|russian)|korbel|korbel", t) and not re.search(r"pinot chardonnay|gamay", t):
        return "bollicine"
    if re.search(r"ros[eé]\b|rose of|rose cab|cabernet rose", t):
        return "rosato"
    if re.search(r"late harvest|botrytis|vin glaciere|ice wine|muscat|moscato|cluster select|\"late\"|nightingale|sauternes", t):
        return "dolce"
    if re.search(r"chardonnay|riesling|chenin|semillon|sauvignon blanc|sauvignon\b(?! ?cab)|pinot blanc|pinot gris|pinot grigio|vermentino|viognier|fum[eé]|arneis|albari|moselle|trebbiano", t) and not re.search(r"cabernet|pinot noir|merlot", t):
        return "bianco"
    if re.search(r"cabernet|pinot noir|merlot|zinfandel|syrah|gamay|sangiovese|nebbiolo|red blend|rendezvous|dominus|monte bello|beaujolais|grenache|les pavots|burgundy|isosceles|elevage|petite sirah|lemberger", t):
        return "rosso"
    if re.search(r"blanc\b", t):
        return "bianco"
    return "non_noto"


def Wl(label, annata=None, cantina=None, regione=None, tipo=None, paese=US):
    """Costruisce un vino da una etichetta come scritta. Se la cantina e' nel dizionario la separa."""
    lab = label.strip()
    reg_testo = None
    m2 = _PAREN_REG.search(lab)
    if m2:
        reg_testo = m2.group(1)
        lab = _PAREN_REG.sub(" ", lab).strip()
    m = _YEAR.search(lab)
    if m and annata is None:
        annata = int(m.group(1))
        lab = lab[: m.start()].strip()
    vino = lab
    cant = cantina
    reg = regione
    if cant is None:
        for rx, nome, r in P:
            mm = rx.match(lab)
            if mm:
                cant = nome
                vino = lab[mm.end():].strip() or lab
                if reg is None:
                    reg = r + " (dedotta)" if not reg_testo else reg_testo
                break
    if reg is None and reg_testo:
        reg = reg_testo
    t = tipo or tipo_da_etichetta(label)
    return W(vino, cant, annata, t, paese, reg)
