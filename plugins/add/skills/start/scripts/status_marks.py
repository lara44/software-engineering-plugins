"""Marcas de estado de los elementos en un sistema existente (regla del plugin).

Lo usan c4_drawio.py, db_drawio.py y aws_drawio.py después de armar el diagrama.
Cada elemento del spec puede llevar "status": existing | new | changed | removed.
- existing (o sin status): sin marca.
- new y changed: una etiqueta pequeña en la esquina superior derecha.
- removed: la caja con borde gris punteado y atenuada, más su etiqueta.
Si hay al menos una marca, se agrega una leyenda debajo del contenido.
Las celdas agregadas llevan statusMark=1 en el estilo, para que check_drawio las ignore.
Solo biblioteca estándar.
"""
import html
import xml.etree.ElementTree as ET

LABELS = {"new": ("NEW", "#2E7D32"), "changed": ("CHANGED", "#E65100"), "removed": ("REMOVED", "#757575")}
VALID = {"existing", "new", "changed", "removed"}
FS = 9
BADGE_H = 16


def badge_w(text):
    return int(len(text) * FS * 0.68) + 12


def badge_style(color):
    return (f"rounded=1;arcSize=30;html=1;whiteSpace=wrap;fillColor={color};strokeColor={color};"
            f"fontColor=#FFFFFF;fontSize={FS};fontStyle=1;fontFamily=Helvetica;align=center;"
            "verticalAlign=middle;statusMark=1;")


def _abs_rects(cells):
    rel = {}
    for c in cells:
        g = c.find("mxGeometry")
        if c.get("vertex") != "1" or g is None or g.get("relative") == "1":
            continue
        rel[c.get("id")] = (c.get("parent"), float(g.get("x", 0)), float(g.get("y", 0)),
                            float(g.get("width", 0)), float(g.get("height", 0)))
    out = {}

    def res(cid, depth=0):
        if cid in out:
            return out[cid]
        p, x, y, w, h = rel[cid]
        if p in rel and depth < 50:
            px, py, _, _ = res(p, depth + 1)
            x, y = x + px, y + py
        out[cid] = (x, y, w, h)
        return out[cid]

    for cid in rel:
        res(cid)
    return out


def _vertex(root, cid, value, style, x, y, w, h):
    c = ET.SubElement(root, "mxCell", id=cid, value=value, style=style, vertex="1", parent="1")
    ET.SubElement(c, "mxGeometry", x=str(round(x)), y=str(round(y)), width=str(round(w)),
                  height=str(round(h)), **{"as": "geometry"})


def apply(xml_text, spec):
    """Devuelve el .drawio con las marcas de estado; si nadie lleva status, lo devuelve igual."""
    marked = []
    for e in spec.get("elements", []):
        st = e.get("status", "existing")
        if st not in VALID:
            raise ValueError(f'status inválido en «{e.get("id")}»: {st} (existing, new, changed, removed)')
        if st != "existing":
            marked.append((e["id"], st))
    if not marked:
        return xml_text
    doc = ET.fromstring(xml_text)
    model = doc.find(".//mxGraphModel")
    root = model.find("root")
    cells = list(root.iter("mxCell"))
    by_id = {c.get("id"): c for c in cells}
    rects = _abs_rects(cells)
    used = set()
    for cid, st in marked:
        if cid not in rects:
            raise ValueError(f"status en «{cid}», pero ese elemento no está en el diagrama")
        x, y, w, h = rects[cid]
        text, color = LABELS[st]
        used.add(st)
        if st == "removed":
            # Borde punteado gris y atenuado en la caja y en sus partes.
            for c in cells:
                if c.get("vertex") == "1" and (c.get("id") == cid or c.get("parent") == cid
                                                or (c.get("id") or "").startswith(cid + "_")):
                    s = c.get("style") or ""
                    c.set("style", s + ("" if s.endswith(";") or not s else ";")
                          + "dashed=1;dashPattern=4 4;strokeColor=#9E9E9E;opacity=60;textOpacity=60;")
        bw = badge_w(text)
        _vertex(root, f"status_{cid}", text, badge_style(color), x + w - bw - 6, y - BADGE_H / 2, bw, BADGE_H)
    # Leyenda debajo de todo el contenido, alineada a la izquierda.
    content = [r for k, r in rects.items() if not k.startswith("status_")]
    left = min(r[0] for r in content)
    bottom = max(r[1] + r[3] for r in content) + 30
    _vertex(root, "status_legend_title", "Legend: no tag = existing",
            f"text;html=1;fontSize=10;fontFamily=Helvetica;fontColor=#333333;align=left;verticalAlign=middle;statusMark=1;",
            left, bottom, 170, BADGE_H)
    x = left + 180
    for st in ("new", "changed", "removed"):
        if st in used:
            text, color = LABELS[st]
            bw = badge_w(text)
            _vertex(root, f"status_legend_{st}", text, badge_style(color), x, bottom, bw, BADGE_H)
            x += bw + 12
    need = bottom + BADGE_H + 30
    if float(model.get("pageHeight", 0)) < need:
        model.set("pageHeight", str(int(need)))
    return ET.tostring(doc, encoding="unicode")
