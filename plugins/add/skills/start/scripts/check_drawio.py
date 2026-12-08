#!/usr/bin/env python3
"""Revisa un diagrama .drawio por choques que se pueden calcular, antes de mirarlo.

Uso:  python3 check_drawio.py <archivo.drawio> [<otro.drawio> ...]

Informa, con el texto de cada elemento:
- cajas encimadas (dos elementos que no se contienen y se cruzan);
- texto que probablemente no cabe en su caja;
- flechas cuyo trazado pasa por encima de una caja que no es su origen ni su destino;
- etiquetas de flecha encimadas sobre una caja o sobre otra etiqueta;
- aire de más: un grupo (caja punteada) mucho más grande que lo que contiene, o grupos
  hermanos separados más de lo necesario;
- cajas del mismo tipo ([Component], [Container]…) con tamaños distintos.

Las medidas de texto y el trazado de las flechas ortogonales son aproximados: un aviso
es "a revisar en el PNG", no un error seguro. Lo que este script no ve (estética,
alineación, lectura) se revisa mirando el PNG una vez. Solo usa la biblioteca estándar.
"""
import html
import math
import re
import sys
import xml.etree.ElementTree as ET

import edge_refs  # regla del plugin: flechas hacia elementos que existen


def style_of(cell):
    out = {}
    for part in (cell.get("style") or "").split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            out[k] = v
        elif part:
            out[part] = "1"
    return out


def plain(value):
    v = re.sub(r"<br\s*/?>|</div>|</p>", "\n", value or "", flags=re.I)
    v = re.sub(r"<[^>]+>", "", v)
    return html.unescape(v).strip()


def short(text, n=40):
    t = " ".join(text.split())
    return (t[: n - 1] + "…") if len(t) > n else t or "(sin texto)"


def pages(path):
    """[(nombre de la página, celdas)] de cada página del archivo."""
    root = ET.parse(path).getroot()
    out = []
    for i, d in enumerate(root.iter("diagram")):
        model = d.find(".//mxGraphModel")
        if model is None:
            raise ValueError("no es un .drawio sin comprimir (falta mxGraphModel)")
        out.append((d.get("name") or f"página {i + 1}", {c.get("id"): c for c in model.iter("mxCell")}))
    if not out:
        raise ValueError("no se encontró ninguna página")
    return out


def geometry(cells):
    """Rectángulos absolutos de los vértices."""
    rel = {}
    for cid, c in cells.items():
        if c.get("vertex") != "1" or "statusMark=1" in (c.get("style") or ""):
            continue  # las marcas de estado se superponen al borde a propósito
        g = c.find("mxGeometry")
        if g is None or g.get("relative") == "1":
            continue
        rel[cid] = (float(g.get("x", 0)), float(g.get("y", 0)),
                    float(g.get("width", 0)), float(g.get("height", 0)))
    absolute = {}

    def resolve(cid, depth=0):
        if cid in absolute:
            return absolute[cid]
        x, y, w, h = rel[cid]
        parent = cells[cid].get("parent")
        if parent in rel and depth < 50:
            px, py, _, _ = resolve(parent, depth + 1)
            x, y = x + px, y + py
        absolute[cid] = (x, y, w, h)
        return absolute[cid]

    for cid in rel:
        resolve(cid)
    return absolute


def ancestors(cells, cid):
    out, cur = set(), cells.get(cid)
    while cur is not None and cur.get("parent") in cells:
        p = cur.get("parent")
        if p in out:
            break
        out.add(p)
        cur = cells.get(p)
    return out


def inter(a, b, pad=0.0):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    w = min(ax + aw, bx + bw) - max(ax, bx) - pad
    h = min(ay + ah, by + bh) - max(ay, by) - pad
    return max(w, 0) * max(h, 0)


def contains(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return ax <= bx + 1 and ay <= by + 1 and ax + aw >= bx + bw - 1 and ay + ah >= by + bh - 1


def text_fits(cell, rect):
    st = style_of(cell)
    text = plain(cell.get("value"))
    if not text or st.get("text") == "1" and "whiteSpace" not in st:
        return True
    # iconos y figuras con la etiqueta afuera (debajo o al lado): el texto no va dentro
    if (st.get("verticalLabelPosition") in ("bottom", "top") or st.get("labelPosition") in ("left", "right")
            or st.get("shape", "").startswith(("mxgraph.", "image", "umlActor")) or "image" in st):
        return True
    fs = float(st.get("fontSize", 12))
    _, _, w, h = rect
    if w <= 0 or h <= 0:
        return True
    char_w, line_h = fs * 0.55, fs * 1.25
    usable_w = max(w - 8, 1)
    lines = 0
    for ln in text.split("\n"):
        width = len(ln) * char_w
        lines += max(1, math.ceil(width / usable_w)) if st.get("whiteSpace") == "wrap" else 1
        if st.get("whiteSpace") != "wrap" and width > usable_w * 1.15:
            return False
    return lines * line_h <= h * 1.1 + 2


def edge_points(cells, rects, e):
    src, tgt = e.get("source"), e.get("target")
    g = e.find("mxGeometry")
    pts = []
    if g is not None:
        arr = g.find("Array")
        if arr is not None:
            pts = [(float(p.get("x", 0)), float(p.get("y", 0))) for p in arr.findall("mxPoint")]
    st = style_of(e)

    def anchor(cid, fx, fy):
        x, y, w, h = rects[cid]
        if fx is not None and fy is not None:
            return (x + w * float(fx), y + h * float(fy))
        return (x + w / 2, y + h / 2)

    if src not in rects or tgt not in rects:
        return None
    a = anchor(src, st.get("exitX"), st.get("exitY"))
    b = anchor(tgt, st.get("entryX"), st.get("entryY"))
    seq = [a] + pts + [b]
    if st.get("edgeStyle") == "orthogonalEdgeStyle":
        ortho = [seq[0]]
        for p in seq[1:]:
            q = ortho[-1]
            if abs(p[0] - q[0]) > 0.5 and abs(p[1] - q[1]) > 0.5:
                ortho.append((p[0], q[1]))
            ortho.append(p)
        seq = ortho
    return seq


def seg_hits(p, q, r, shrink=3):
    x, y, w, h = r
    x, y, w, h = x + shrink, y + shrink, w - 2 * shrink, h - 2 * shrink
    if w <= 0 or h <= 0:
        return False
    (x1, y1), (x2, y2) = p, q
    if abs(y1 - y2) < 0.5:
        return y < y1 < y + h and min(x1, x2) < x + w and max(x1, x2) > x
    if abs(x1 - x2) < 0.5:
        return x < x1 < x + w and min(y1, y2) < y + h and max(y1, y2) > y
    for t in [i / 20 for i in range(1, 20)]:
        px, py = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        if x < px < x + w and y < py < y + h:
            return True
    return False


def midpoint(seq, frac=0.5):
    lens = [math.dist(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]
    half, acc = sum(lens) * frac, 0
    for i, ln in enumerate(lens):
        if acc + ln >= half and ln > 0:
            t = (half - acc) / ln
            return (seq[i][0] + (seq[i + 1][0] - seq[i][0]) * t, seq[i][1] + (seq[i + 1][1] - seq[i][1]) * t)
        acc += ln
    return seq[0]


MAX_SIDE, MAX_TOP, MAX_BOTTOM = 40, 60, 35      # rangos de la skill c4 (máximos)
MAX_GAP_V, MAX_GAP_H = 130, 60                  # entre grupos; con flecha etiquetada, ancho de la etiqueta
SLACK = 2.0                                     # se avisa solo si se pasa de SLACK × máximo
SLACK_SIDE = 2.5                                # a los lados, algo más de margen (grupos alineados)


def is_group(cell):
    st = style_of(cell)
    return st.get("dashed") == "1" and st.get("fillColor", "none") == "none"


def box_tag(cells, cid):
    """[Component], [Container]… de una caja, leído de su título o de su texto."""
    texts = [plain(cells[cid].get("value"))] + [plain(c.get("value")) for c in cells.values() if c.get("parent") == cid]
    for t in texts:
        m = re.search(r"\[(Component|Container|Module|Software System)[^\]]*\]", t)
        if m:
            return m.group(1)
    return None


def spacing(cells, rects, label):
    out = []
    groups = [g for g in rects if is_group(cells[g]) and rects[g][2] > 0]
    leaves = [b for b in rects if not is_group(cells[b]) and cells[b].get("parent") == "1" and rects[b][2] > 0]
    content = {}
    for g in groups:
        inner = [b for b in leaves + groups if b != g and contains(rects[g], rects[b])]
        direct = [b for b in inner if not any(o != b and o in inner and contains(rects[o], rects[b]) for o in inner)]
        if direct:
            xs = [rects[b][0] for b in direct]; ys = [rects[b][1] for b in direct]
            xe = [rects[b][0] + rects[b][2] for b in direct]; ye = [rects[b][1] + rects[b][3] for b in direct]
            content[g] = (min(xs), min(ys), max(xe), max(ye))
    # grupos que se alinean con vecinos de la misma fila: se mide contra el que más necesita
    def margins(g):
        x, y, w, h = rects[g]
        cx0, cy0, cx1, cy1 = content[g]
        return cx0 - x, x + w - cx1, cy0 - y, y + h - cy1
    for g in content:
        left, right, top, bottom = margins(g)
        side = max(left, right)
        x, y, w, h = rects[g]
        # alineado con vecinos de la misma fila o columna (mismo ancho): vale lo que necesite el más justo
        aligned = [o for o in content if o != g and abs(rects[o][2] - w) < 5
                   and (abs(rects[o][1] - y) < 5 or abs(rects[o][0] - x) < 5)]
        tight_neighbor = any(max(margins(o)[0], margins(o)[1]) <= MAX_SIDE * SLACK_SIDE for o in aligned)
        if side > MAX_SIDE * SLACK_SIDE and not tight_neighbor:
            out.append(f"Aire de más: el grupo «{label[g]}» deja {int(side)} px al lado de su contenido (rango 30–40)")
        if bottom > MAX_BOTTOM * SLACK:
            out.append(f"Aire de más: el grupo «{label[g]}» deja {int(bottom)} px debajo de su contenido (rango 25–35)")
        if top > MAX_TOP * SLACK + 30:
            out.append(f"Aire de más: el grupo «{label[g]}» deja {int(top)} px arriba de su contenido (rango 50–60)")
    # huecos entre grupos hermanos (dentro del mismo contenedor)
    def parent_of(g):
        cands = [o for o in groups if o != g and contains(rects[o], rects[g])]
        return min(cands, key=lambda o: rects[o][2] * rects[o][3]) if cands else None
    for i, a in enumerate(groups):
        for b in groups[i + 1:]:
            if parent_of(a) != parent_of(b) or contains(rects[a], rects[b]) or contains(rects[b], rects[a]):
                continue
            ax, ay, aw, ah = rects[a]; bx, by, bw, bh = rects[b]
            overlap_x = min(ax + aw, bx + bw) - max(ax, bx)
            overlap_y = min(ay + ah, by + bh) - max(ay, by)

            def between(c):  # otro elemento hermano en medio: entonces no son vecinos
                cx, cy, cw, ch = rects[c]
                if overlap_x > 0 and overlap_y <= 0:
                    lo, hi = sorted([(ay + ah, by), (by + bh, ay)])[0] if ay < by else (by + bh, ay)
                    lo, hi = (ay + ah, by) if ay < by else (by + bh, ay)
                    return cy >= lo - 1 and cy + ch <= hi + 1 and min(cx + cw, ax + aw, bx + bw) - max(cx, ax, bx) > 0
                lo, hi = (ax + aw, bx) if ax < bx else (bx + bw, ax)
                return cx >= lo - 1 and cx + cw <= hi + 1 and min(cy + ch, ay + ah, by + bh) - max(cy, ay, by) > 0
            if any(between(c) for c in groups + leaves if c not in (a, b) and parent_of(c) == parent_of(a)
                   and not any(contains(rects[g2], rects[c]) for g2 in groups if g2 not in (a, b) and parent_of(g2) == parent_of(a) and g2 != c)):
                continue
            if overlap_x > 0 and overlap_y <= 0:      # uno debajo del otro
                gap = max(by - (ay + ah), ay - (by + bh))
                if gap > MAX_GAP_V * 1.3:
                    out.append(f"Aire de más: {int(gap)} px entre «{label[a]}» y «{label[b]}» (rango 80–110)")
            elif overlap_y > 0 and overlap_x <= 0:    # lado a lado
                gap = max(bx - (ax + aw), ax - (bx + bw))
                need = MAX_GAP_H
                for e in cells.values():
                    if e.get("edge") == "1" and plain(e.get("value")):
                        s_, t_ = e.get("source"), e.get("target")
                        if s_ in rects and t_ in rects and (
                                (contains(rects[a], rects[s_]) and contains(rects[b], rects[t_])) or
                                (contains(rects[b], rects[s_]) and contains(rects[a], rects[t_]))):
                            lines = plain(e.get("value")).split("\n")
                            need = max(need, max(len(l) for l in lines) * 6.5 + 80)
                if gap > need * 1.5:
                    out.append(f"Aire de más: {int(gap)} px entre «{label[a]}» y «{label[b]}», lado a lado (bastan unos {int(need)})")
    # cajas del mismo tipo con tamaños distintos (no en los diagramas de secuencia:
    # allí seq_drawio.py ajusta cada cabecera a su nombre a propósito)
    is_seq = sum(1 for e in cells.values() if e.get("edge") == "1"
                 and "dashPattern=6 6" in (e.get("style") or "") and "endArrow=none" in (e.get("style") or "")) >= 2
    by_tag = {}
    for b in ([] if is_seq else leaves):
        st = style_of(cells[b])
        if "cylinder" in st.get("shape", "") or st.get("shape", "").startswith("mxgraph."):
            continue
        tag = box_tag(cells, b)
        if tag:
            by_tag.setdefault(tag, {}).setdefault((int(rects[b][2]), int(rects[b][3])), []).append(label[b])
    for tag, sizes in by_tag.items():
        if len(sizes) > 1:
            desc = "; ".join(f"{w}×{h} ({len(n)})" for (w, h), n in sorted(sizes.items(), key=lambda kv: -len(kv[1])))
            out.append(f"Cajas [{tag}] de distinto tamaño: {desc}. En una vista, las del mismo tipo miden lo mismo")
    return out


def check(path):
    problems = []
    many = len(pages(path)) > 1
    for name, cells in pages(path):
        found = check_page(cells)
        problems += [f"[{name}] {p}" if many else p for p in found]
    with open(path, encoding="utf-8") as f:
        problems += ["Flecha hacia un elemento que no existe: " + d for d in edge_refs.dangling(f.read())]
    problems += data_model_tabs(pages(path))
    return problems


def data_model_tabs(pgs):
    """Modelo de datos en dos pestañas (regla del plugin, 2.18): la 2 («Data model (code)») debe tener
    las mismas entidades, relaciones y número de atributos que la 1, todos con nombre, y sin dos
    atributos con el mismo nombre en una entidad."""
    if len(pgs) < 2 or pgs[1][0] != "Data model (code)":
        return []
    out = []
    (n1, c1), (n2, c2) = pgs[0], pgs[1]
    boxes = lambda cells: {i for i, c in cells.items() if c.get("vertex") == "1" and i not in ("0", "1")}
    edges = lambda cells: sorted((c.get("source"), c.get("target")) for c in cells.values() if c.get("edge") == "1")
    for i in sorted(boxes(c1) ^ boxes(c2)):
        out.append(f"Las dos pestañas del modelo de datos no coinciden: «{i}» está solo en «{n1 if i in c1 else n2}»")
    if edges(c1) != edges(c2):
        out.append("Las dos pestañas del modelo de datos no tienen las mismas relaciones")
    for i, c in c2.items():
        if not i.endswith("_attrs") or i not in c1:
            continue
        rows2 = [r for r in re.split(r"<br\s*/?>", html.unescape(c.get("value") or "")) if r.strip()]
        rows1 = [r for r in re.split(r"<br\s*/?>", html.unescape(c1[i].get("value") or "")) if r.strip()]
        owner = i[:-len("_attrs")]
        if len(rows1) != len(rows2):
            out.append(f"«{owner}» tiene {len(rows1)} atributos en «{n1}» y {len(rows2)} en «{n2}»")
        names = [re.sub(r"<[^>]+>", "", r).lstrip("+ ").split(":")[0].split("=")[0].strip() for r in rows2]
        if any(not n for n in names):
            out.append(f"«{owner}» tiene un atributo sin nombre en «{n2}»")
        dup = sorted({n for n in names if n and names.count(n) > 1})
        if dup:
            out.append(f"«{owner}» repite {', '.join(dup)} en «{n2}»")
    return out


def check_page(cells):
    rects = geometry(cells)
    label = {cid: short(plain(c.get("value"))) for cid, c in cells.items()}
    problems = []
    boxes = []
    for cid, r in rects.items():
        st = style_of(cells[cid])
        if r[2] <= 0 or r[3] <= 0 or st.get("text") == "1" and not plain(cells[cid].get("value")):
            continue
        boxes.append(cid)
    # contenedores: cajas que contienen a otra (límites, grupos); dentro de ellos es normal que haya etiquetas
    containers = {a for a in boxes if any(b != a and contains(rects[a], rects[b]) for b in boxes)}
    # cajas encimadas
    for i, a in enumerate(boxes):
        anc_a = ancestors(cells, a)
        for b in boxes[i + 1:]:
            if b in anc_a or a in ancestors(cells, b):
                continue
            ra, rb = rects[a], rects[b]
            if contains(ra, rb) or contains(rb, ra):
                continue
            if a == b + "_tab" or b == a + "_tab":
                continue  # la pestaña de un esquema o contexto cruza su marco a propósito
            if inter(ra, rb, pad=1) > 4:
                problems.append(f"Cajas encimadas: «{label[a]}» y «{label[b]}»")
    # texto que no cabe
    for cid in boxes:
        if not text_fits(cells[cid], rects[cid]):
            problems.append(f"Texto que puede no caber: «{label[cid]}» ({int(rects[cid][2])}×{int(rects[cid][3])})")
    # flechas y etiquetas
    edge_labels = []
    for eid, e in cells.items():
        if e.get("edge") != "1":
            continue
        seq = edge_points(cells, rects, e)
        if not seq:
            continue
        src, tgt = e.get("source"), e.get("target")
        skip = {src, tgt} | ancestors(cells, src) | ancestors(cells, tgt)
        name = label[eid] if plain(e.get("value")) else f"{label.get(src, src)} → {label.get(tgt, tgt)}"
        hit = set()
        for cid in boxes:
            if cid in skip or style_of(cells[cid]).get("text") == "1":
                continue
            if contains(rects[cid], rects[src]) or contains(rects[cid], rects[tgt]):
                continue
            if any(seg_hits(seq[i], seq[i + 1], rects[cid]) for i in range(len(seq) - 1)):
                hit.add(label[cid])
        for h in sorted(hit):
            problems.append(f"Flecha que puede atravesar una caja: «{name}» pasa por «{h}»")
        text = plain(e.get("value"))
        g = e.find("mxGeometry")
        has_points = g is not None and g.find("Array") is not None
        straight = len(seq) == 2 and (abs(seq[0][0] - seq[1][0]) < 1 or abs(seq[0][1] - seq[1][1]) < 1)
        if text and (has_points or straight):  # sin puntos fijos, la ruta real la decide draw.io
            fs = float(style_of(e).get("fontSize", 11))
            # posición de la etiqueta: x relativo (-1 a 1) a lo largo de la flecha, más su desplazamiento
            rel_x = float(g.get("x", 0)) if g is not None and g.get("relative") == "1" else 0.0
            mx, my = midpoint(seq, (rel_x + 1) / 2)
            off = g.find("mxPoint[@as='offset']") if g is not None else None
            if off is not None:
                mx, my = mx + float(off.get("x", 0)), my + float(off.get("y", 0))
            lines = text.split("\n")
            w = max(len(l) for l in lines) * fs * 0.55
            h = len(lines) * fs * 1.25
            lab = (mx - w / 2, my - h / 2, w, h)
            for cid in boxes:
                if cid in skip or cid in containers or contains(rects[cid], lab):
                    continue
                if contains(rects[cid], rects[src]) or contains(rects[cid], rects[tgt]):
                    continue
                if inter(lab, rects[cid]) > 6:
                    problems.append(f"Etiqueta de flecha encimada: «{short(text)}» sobre «{label[cid]}»")
            for other_text, other in edge_labels:
                if inter(lab, other) > 6:
                    problems.append(f"Etiquetas de flecha encimadas: «{short(text)}» y «{short(other_text)}»")
            edge_labels.append((text, lab))
    problems += spacing(cells, rects, label)
    return problems


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    total = 0
    for path in sys.argv[1:]:
        try:
            probs = check(path)
        except Exception as exc:  # un archivo dañado no detiene a los demás
            print(f"{path}: no se pudo revisar ({exc})")
            continue
        total += len(probs)
        if probs:
            print(f"{path}: {len(probs)} aviso(s), a revisar en el PNG")
            for p in dict.fromkeys(probs):
                print(f"  - {p}")
        else:
            print(f"{path}: sin choques detectados")
    return 0


if __name__ == "__main__":
    sys.exit(main())
