# -*- coding: utf-8 -*-
"""Cene di Stato dell'amministrazione Carter (1977-1980): dal PDF 'Menus for State Dinners during the
Carter Administration' della Carter Library (copia UNT web archive). Il PDF elenca i vini senza descrizione
(quasi mai l'annata); le righe-vino sono riconosciute dal nome della cantina."""
import os, re
from usa_lib import D
from usa_vini import Wl, P

QUI = os.path.dirname(os.path.abspath(__file__))
TXT = os.path.join(QUI, "grezzi", "usa", "carter_menus_testo.txt")
FONTE = ["https://www.jimmycarterlibrary.gov/documents/menus.pdf",
         "https://webarchive.library.unt.edu/web/20121006183822id_/http://www.jimmycarterlibrary.gov/documents/menus.pdf"]
PRES = "Jimmy Carter"

# blocchi "Dinner:" nell'ordine del PDF -> (data, ospite). Il PDF ha alcune intestazioni spezzate: assegnazione verificata a mano.
BLOCCHI = [
    ("1977-02-14", "Jose Lopez Portillo (presidente, Messico)"),
    ("1977-02-21", "Pierre Trudeau (primo ministro, Canada)"),
    ("1977-03-07", "Yitzhak Rabin (primo ministro, Israele)"),
    ("1977-03-10", "James Callaghan (primo ministro, Regno Unito)"),
    ("1977-03-21", "Takeo Fukuda (primo ministro, Giappone)"),
    ("1977-04-04", "Anwar al-Sadat (presidente, Egitto)"),
    ("1977-04-25", "Re Hussein (Giordania)"),
    ("1977-05-24", "Principe ereditario Fahd (Arabia Saudita)"),
    (None, "Fraser (pranzo, non cena)"),
    ("1977-06-28", "Carlos Andres Perez (presidente, Venezuela)"),
    ("1977-07-13", "Helmut Schmidt (cancelliere, Germania Ovest)"),
    ("1977-07-19", "Menachem Begin (menu mancante)"),
    ("1977-07-26", "Giulio Andreotti (presidente del Consiglio, Italia)"),
    ("1977-08-04", "Julius Nyerere (presidente, Tanzania)"),
    ("1977-09-07", "Capi di Stato latinoamericani (firma dei trattati sul Canale di Panama)"),
    (None, "Pranzo delle mogli"),
    (None, "Barre (blocco senza vini)"),
    ("1977-10-11", "Olusegun Obasanjo (capo di Stato, Nigeria)"),
    (None, "Tindemans (pranzo)"),
    ("1977-11-15", "Mohammad Reza Pahlavi, Shah (Iran)"),
    ("1978-03-07", "Josip Broz Tito (presidente, Jugoslavia)"),
    ("1978-04-12", "Nicolae Ceausescu (presidente, Romania)"),
    (None, "Fukuda 1978 (blocco senza vini)"),
    (None, "Kaunda (blocco senza vini)"),
    ("1978-11-14", "Hassan II (re, Marocco)"),
    ("1979-01-29", "Deng Xiaoping (vice premier, Cina)"),
    ("1979-02-06", "Kriangsak Chomanan (primo ministro, Thailandia)"),
    ("1980-02-20", "Daniel arap Moi (presidente, Kenya)"),
    ("1979-03-26", "Anwar al-Sadat (Egitto) e Menachem Begin (Israele): cena per il trattato di pace"),
    ("1979-05-02", "Masayoshi Ohira (primo ministro, Giappone)"),
    ("1979-09-28", "Jose Lopez Portillo (presidente, Messico)"),
    (None, "Lynch (blocco senza vini)"),
    ("1979-12-17", "Margaret Thatcher (primo ministro, Regno Unito)"),
    ("1980-01-24", "Francesco Cossiga (presidente del Consiglio, Italia)"),
    ("1980-03-05", "Helmut Schmidt (cancelliere, Germania Ovest)"),
    ("1980-04-08", "Anwar al-Sadat (presidente, Egitto)"),
    (None, "Begin 1980 (kosher, senza vini)"),
    (None, "Baudouin (senza vini)"),
    ("1980-06-17", "Re Hussein (Giordania)"),
    (None, "Shagari (senza vini)"),
]
ITALIA = {"1977-07-26", "1980-01-24"}

_wine_generic = re.compile(r"^(Pinot Chardonnay|Almaden Chardonnay Nature)$", re.I)


def _is_wine(l):
    if _wine_generic.match(l):
        return True
    for rx, _n, _r in P:
        if rx.match(l):
            return True
    return False


def _blocchi():
    t = open(TXT, encoding="utf-8").read().split("\n")
    blocks, cur, mode = [], None, False
    for l in t:
        s = l.strip()
        if re.match(r"^(Dinner|Luncheon)[^:]*:$", s):
            cur = []
            blocks.append(cur)
            mode = True
            continue
        if s.lower().startswith(("entertainment", "program")):
            mode = False
            continue
        # una intestazione di nuovo ospite chiude il blocco
        if mode and re.search(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d+(-\d+)?,\s+19\d\d$", s):
            mode = False
            continue
        if mode and s and not re.fullmatch(r"\d+", s):
            cur.append(s)
    return blocks


def costruisci():
    out = []
    bl = _blocchi()
    for (data, ospite), righe in zip(BLOCCHI, bl):
        if data is None:
            continue
        vini = [Wl(r) for r in righe if _is_wine(r)]
        piatti = [r for r in righe if not _is_wine(r) and not r.startswith(("From a memo", "The White House kitchen", "Unfortunately", "Note:", "Kosher"))]
        if not vini:
            continue
        note = ("Menu della cartella 'Menus for State Dinners during the Carter Administration' (Carter Library). "
                "Le annate compaiono solo dove il menu le scrive; la regione e' dedotta dalla cantina (non scritta nel menu).")
        if any(w["cantina"] is None for w in vini):
            note += " Un vino e' scritto nel menu senza il nome della cantina (solo il vitigno)."
        if data in ITALIA:
            note = "CENA PER OSPITI ITALIANI. " + note
        out.append(D(data, PRES, ospite, "Cena di Stato", "Casa Bianca", piatti, vini, FONTE, "archivio", "alta", note))
    return out


LIST = costruisci()
