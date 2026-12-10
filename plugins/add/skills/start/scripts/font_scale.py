"""Sube la letra de un diagrama sin mover nada (regla del plugin, 2.19.0).

Con "font_scale" en el spec (por ejemplo 1.35), cada texto del .drawio (cajas, grupos, notas,
íconos y flechas) se multiplica por ese factor, también los tramos con tamaño propio dentro del
HTML. Las posiciones y los tamaños de las cajas no cambian: así la vista se sigue regenerando
desde su spec, sin editar el .drawio a mano. Después siempre corre check_drawio.py, porque un
texto más grande puede dejar de caber en su caja.
"""
import re
import xml.etree.ElementTree as ET

DEFAULT_PX = 11.0  # tamaño de draw.io cuando el estilo no lo dice
SIZE_RE = re.compile(r"(font-size:\s*)(\d+(?:\.\d+)?)(px)")


def _num(x):
    return f"{x:.1f}".rstrip("0").rstrip(".")


def apply(xml, spec):
    k = float(spec.get("font_scale") or 1)
    if abs(k - 1) < 1e-9:
        return xml
    root = ET.fromstring(xml)
    for cell in root.iter("mxCell"):
        value = cell.get("value") or ""
        if not re.sub(r"<[^>]+>", "", value).strip():
            continue  # sin texto: nada que agrandar
        style = cell.get("style") or ""
        m = re.search(r"(?:^|;)fontSize=(\d+(?:\.\d+)?)", style)
        if m:
            style = re.sub(r"((?:^|;)fontSize=)(\d+(?:\.\d+)?)", lambda g: g.group(1) + _num(float(g.group(2)) * k), style)
        else:
            style = style + ("" if style.endswith(";") or not style else ";") + f"fontSize={_num(DEFAULT_PX * k)};"
        cell.set("style", style)
        cell.set("value", SIZE_RE.sub(lambda g: g.group(1) + _num(float(g.group(2)) * k) + g.group(3), value))
    return ET.tostring(root, encoding="unicode")
