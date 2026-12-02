# -*- coding: utf-8 -*-
"""OCR dei PDF scansionati salvati in grezzi/usa (menu delle biblioteche presidenziali).
Per ogni .pdf senza testo scrive <nome>.ocr.txt (Tesseract, inglese). Riprendibile: salta i file gia' fatti.
Uso: python -I -X utf8 dati/esteri/ocr_usa.py [filtro_nome]"""
import os, sys, glob
import fitz, pytesseract
from PIL import Image
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grezzi", "usa")
flt = sys.argv[1] if len(sys.argv) > 1 else ""
for pdf in sorted(glob.glob(os.path.join(D, "*.pdf"))):
    if flt not in pdf:
        continue
    out = pdf[:-4] + ".ocr.txt"
    txt = pdf[:-4] + ".txt"
    if os.path.exists(out):
        continue
    if os.path.exists(txt) and len(open(txt, encoding="utf-8").read().strip()) > 400:
        continue  # ha gia' testo
    try:
        doc = fitz.open(pdf)
    except Exception as e:
        print("ERR", pdf, e); continue
    parts = []
    for i, pg in enumerate(doc):
        if i > 6:
            break
        pix = pg.get_pixmap(dpi=220)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        parts.append(pytesseract.image_to_string(im, lang="eng", config="--psm 6"))
    open(out, "w", encoding="utf-8").write("\n\n".join(parts))
    print("OCR", os.path.basename(pdf)[-40:], len(parts))
