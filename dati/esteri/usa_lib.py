# -*- coding: utf-8 -*-
"""Funzioni comuni per costruire dati/esteri/usa.json (cene di Stato della Casa Bianca)."""

# tipo: bollicine / bianco / rosato / rosso / dolce / fortificato / non_noto
US = "Stati Uniti"


def W(vino, cantina, annata=None, tipo="non_noto", paese=US, regione=None):
    return {"vino": vino, "cantina": cantina, "annata": annata, "tipo": tipo,
            "paese_vino": paese, "regione_vino": regione}


def D(data, presidente, ospite, occasione, luogo, piatti, vini, fonti, tipo_fonte, affidabilita, note="", **extra):
    d = {"paese": US, "data": data, "presidente_ospitante": presidente, "ospite": ospite,
         "occasione": occasione, "luogo": luogo, "piatti": piatti, "vini": vini,
         "fonti": fonti, "tipo_fonte": tipo_fonte, "affidabilita": affidabilita, "note": note}
    d.update(extra)
    return d
