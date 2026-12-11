"""Hoja del documento (regla del plugin, 2.19.0): una sola fuente para el revisor de diagramas y los Word.

Lee `architecture/add/page.json` del proyecto, por ejemplo:

    {"size": "A4", "margin_in": 1}
    {"size": "carta", "margin_cm": 2.5}
    {"width_cm": 21, "height_cm": 29.7, "margin_cm": 2.54}

Si falta, usa carta con márgenes de 1 pulgada y lo avisa: el proyecto debe crearlo con su hoja.
`doc_style.js` hace el mismo cálculo; las dos copias deben cambiar juntas.
"""
import json
import os

REL = os.path.join("architecture", "add", "page.json")


def _find():
    """page.json del proyecto aunque el script se corra desde una subcarpeta (por ejemplo, drafts/)."""
    d = os.path.realpath(os.getcwd())
    while True:
        p = os.path.join(d, REL)
        if os.path.exists(p):
            return p
        up = os.path.dirname(d)
        if up == d:
            return REL
        d = up


PATH = _find()
SIZES_CM = {"carta": (21.59, 27.94), "letter": (21.59, 27.94), "a4": (21.0, 29.7)}
FIG_RESERVE_TWIPS = 900  # pie de figura y «Nota.» debajo de la imagen
TWIPS_PER_CM = 1440 / 2.54


def load():
    """Medidas en twips: (ancho, alto, margen) y un aviso (o None)."""
    note = None
    cfg = {}
    if os.path.exists(PATH):
        try:
            with open(PATH, encoding="utf-8") as f:
                cfg = json.load(f)
        except (OSError, ValueError) as e:
            note = f"no pude leer {PATH} ({e}); uso carta con márgenes de 1 pulgada"
    else:
        note = (f"falta {PATH}; uso carta con márgenes de 1 pulgada. Créalo con la hoja del proyecto, "
                'por ejemplo {"size": "A4", "margin_in": 1} (regla del plugin)')
    w_cm, h_cm = SIZES_CM.get(str(cfg.get("size", "carta")).lower(), SIZES_CM["carta"])
    w_cm, h_cm = float(cfg.get("width_cm", w_cm)), float(cfg.get("height_cm", h_cm))
    if "margin_cm" in cfg:
        m_cm = float(cfg["margin_cm"])
    else:
        m_cm = float(cfg.get("margin_in", 1)) * 2.54
    return w_cm * TWIPS_PER_CM, h_cm * TWIPS_PER_CM, m_cm * TWIPS_PER_CM, note


def usable_px(horizontal=False):
    """Ancho y alto útiles de una figura, en px a 96 ppp (1 px = 15 twips), y el aviso de la hoja.

    El alto es el mismo para todas las vistas: hoja menos márgenes menos el pie de figura.
    """
    w, h, m, note = load()
    if horizontal:
        w, h = h, w
    return (w - 2 * m) / 15.0, (h - 2 * m - FIG_RESERVE_TWIPS) / 15.0, note
