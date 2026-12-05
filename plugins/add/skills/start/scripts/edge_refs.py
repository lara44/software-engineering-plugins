"""Flechas que apuntan a una caja que no existe (regla del plugin).

Lo usan los generadores (`c4_drawio.py`, `db_drawio.py`, `aws_drawio.py`) antes de escribir
el .drawio, y `check_drawio.py` al revisar uno hecho o editado a mano.

    dangling(xml_text) -> ["[página] flecha «etiqueta» (edge3): destino «zz» no existe", ...]
"""
import html
import re
import sys
import xml.etree.ElementTree as ET


def _label(value):
    text = re.sub(r"<[^>]+>", " ", html.unescape(value or ""))
    text = " ".join(text.split())
    return text if len(text) <= 40 else text[:39] + "…"


def dangling(xml_text):
    root = ET.fromstring(xml_text)
    diagrams = list(root.iter("diagram")) or [root]
    many = len(diagrams) > 1
    out = []
    for i, d in enumerate(diagrams):
        name = d.get("name") or f"página {i + 1}"
        ids = {el.get("id") for el in d.iter() if el.get("id")}
        for el in d.iter():
            cell = el if el.tag == "mxCell" else el.find("mxCell") if el.tag in ("object", "UserObject") else None
            if cell is None or cell.get("edge") != "1" or (el.tag == "mxCell" and el is not cell):
                continue
            if el.tag == "mxCell" and cell.get("id") is None:
                continue  # va envuelta en <object>; se revisa desde el envoltorio
            eid = el.get("id") or "?"
            text = _label(el.get("label") if el.tag != "mxCell" else cell.get("value"))
            for end, word in (("source", "origen"), ("target", "destino")):
                ref = cell.get(end)
                # Sin origen o destino es válido: draw.io permite flechas sueltas (los mensajes
                # de un diagrama de secuencia lo son). Solo se marca la que apunta a un id ausente.
                if ref is not None and ref not in ids:
                    out.append(f"{'[' + name + '] ' if many else ''}flecha «{text}» ({eid}): {word} «{ref}» no existe")
    return out


def abort_if_dangling(xml_text):
    """Para los generadores: si hay flechas rotas, lo dice y termina sin escribir el .drawio."""
    bad = dangling(xml_text)
    if bad:
        print("ERROR: el spec tiene flechas hacia elementos que no existen; no se escribió el .drawio.")
        for b in bad:
            print("  -", b)
        sys.exit(1)
