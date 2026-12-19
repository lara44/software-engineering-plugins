#!/usr/bin/env python3
"""Revisa un diagrama .drawio por choques que se pueden calcular, antes de mirarlo.

Uso:  python3 check_drawio.py <archivo.drawio> [<otro.drawio> ...]

Informa, con el texto de cada elemento:
- cajas encimadas (dos elementos que no se contienen y se cruzan);
- texto que probablemente no cabe en su caja;
- flechas cuyo trazado pasa por encima de una caja que no es su origen ni su destino;
- etiquetas de flecha encimadas sobre una caja o sobre otra etiqueta, y etiquetas que van fuera
  de su ícono (por ejemplo, en AWS) encimadas entre sí o sobre un elemento;
- flechas que comparten pasillo (tramos encimados sobre la misma línea);
- aire de más: un grupo (caja punteada) mucho más grande que lo que contiene, o grupos
  hermanos separados más de lo necesario;
- cajas del mismo tipo ([Component], [Container]…) con tamaños distintos;
- ERROR si el .drawio tiene elementos, textos o estilos que su spec no produce (regla del plugin, 2.20.2):
  se regenera desde el spec junto a él y se compara; la geometría no cuenta;
- ERROR si la letra impresa baja de 5 pt (o de la excepción aceptada en el spec, "min_pt_aceptado"),
  con la hoja de architecture/add/page.json, el lado que manda y el pie de figura; y aviso si la
  vista tiene varias páginas (reglas del plugin: una vista, una página; letra legible).

Termina con código 1 si hay algún ERROR.

Con --diff <anterior.drawio> <nuevo.drawio> compara dos versiones de una vista (regla del plugin,
2.19.0): por elemento (las cajas por su id; las flechas por su origen y destino), el texto anterior,
el nuevo y lo que desaparece: IDs (UC, QA, CON, CRN, AS, PA, ADR), protocolos y palabras. También los
elementos que aparecen o desaparecen. Cambiar de forma se permite; perder información requiere la
aprobación del arquitecto.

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
from project_path import inside  # regla del plugin: solo dentro del proyecto
import json
import os
import subprocess
from pathlib import Path
import page_config  # regla del plugin: la hoja sale de architecture/add/page.json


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
    return text_overflow(cell, rect) is None


def text_overflow(cell, rect):
    """None si el texto cabe; si no, cuánto sobra: ("alto"|"ancho", px aproximados)."""
    st = style_of(cell)
    text = plain(cell.get("value"))
    if not text or st.get("text") == "1" and "whiteSpace" not in st:
        return None
    # iconos y figuras con la etiqueta afuera (debajo o al lado): el texto no va dentro
    if (st.get("verticalLabelPosition") in ("bottom", "top") or st.get("labelPosition") in ("left", "right")
            or st.get("shape", "").startswith(("mxgraph.", "image", "umlActor")) or "image" in st):
        return None
    fs = float(st.get("fontSize", 12))
    _, _, w, h = rect
    if w <= 0 or h <= 0:
        return None
    char_w, line_h = fs * 0.55, fs * 1.25
    usable_w = max(w - 8, 1)
    lines = 0
    for ln in text.split("\n"):
        width = len(ln) * char_w
        lines += max(1, math.ceil(width / usable_w)) if st.get("whiteSpace") == "wrap" else 1
        if st.get("whiteSpace") != "wrap" and width > usable_w * 1.15:
            return ("ancho", width - usable_w)
    need = lines * line_h
    return None if need <= h * 1.1 + 2 else ("alto", need - h)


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


# Regla del plugin (2.19.0): una vista, una página, legible impresa. La hoja sale de
# architecture/add/page.json (page_config.py, el mismo cálculo que los Word). El PNG sale a
# escala 2 (escala 1 si pasa de 2.000 px de ancho, ver diagrams.md), y el Word lo reduce para
# que quepa en el ancho y en el alto útiles; manda el lado que más lo reduce.
MIN_PT = 5.0  # regla del plugin (2.20.0): antes 7 pt


SIZED_TAG_RE = re.compile(r"<(font|span)\b([^>]*)>(.*?)</\1>", re.S)


def without_sized(value):
    """El texto sin lo que va dentro de un <font> o <span> con su propio font-size."""
    def keep(m):
        if "font-size" in m.group(2):
            return ""
        return "<%s%s>%s</%s>" % (m.group(1), m.group(2), without_sized(m.group(3)), m.group(1))
    return SIZED_TAG_RE.sub(keep, value)


def font_px(cell):
    """Letra más chica de la celda: la del estilo (11 si no la dice) para el texto suelto y la de
    cada tramo con font-size propio. Si todo el texto va dentro de tramos con su tamaño, el del
    estilo no cuenta."""
    value = html.unescape(cell.get("value") or "")
    spans = [float(x) for x in re.findall(r"font-size:\s*(\d+(?:\.\d+)?)px", value)]
    # quita el texto que va dentro de un <font> o <span> con su propio font-size
    loose = without_sized(value)
    sizes = list(spans)
    if plain(loose) or not spans:
        sizes.append(float(style_of(cell).get("fontSize", 11)))
    return min(sizes)


def spec_of(path):
    """El spec junto al .drawio (x.drawio → x.spec.json), o {}."""
    spec = os.path.splitext(path)[0] + ".spec.json"
    try:
        with open(spec, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def printed_pt(cells):
    """(letra más chica en pt al imprimir, lado que manda, ancho, alto del dibujo), o None."""
    rects = geometry(cells)
    texts = [font_px(c) for c in cells.values() if plain(c.get("value"))]
    if not rects or not texts:
        return None
    x0 = min(r[0] for r in rects.values()); x1 = max(r[0] + r[2] for r in rects.values())
    y0 = min(r[1] for r in rects.values()); y1 = max(r[1] + r[3] for r in rects.values())
    w, h = max(x1 - x0, 1.0), max(y1 - y0, 1.0)
    uw, uh, _ = page_config.usable_px(False)  # regla del plugin (2.20.0): siempre la hoja vertical
    export = 2.0 if w <= 2000 else 1.0
    by_w, by_h = uw / w, uh / h
    scale = min(by_w, by_h, export)
    side = "ancho" if by_w <= by_h else "alto"
    return min(texts) * scale * 0.75, side, w, h


def size_notes(path, pgs):
    out = []
    spec = spec_of(path)
    accepted = spec.get("min_pt_aceptado")
    views = [pg for pg in pgs if pg[0] != "Data model (code)"]  # la pestaña 2 del modelo es la misma vista
    if len(views) > 1:
        out.append(f"La vista tiene {len(views)} páginas: cada vista va en una sola página; partirla "
                   "lo decide el arquitecto (regla del plugin)")
    _, _, note = page_config.usable_px(False)
    if note:
        out.append(note[0].upper() + note[1:])
    for name, cells in views:
        r = printed_pt(cells)
        if not r:
            continue
        pt, side, w, h = r
        pre = f"[{name}] " if len(views) > 1 else ""
        floor = min(float(accepted), MIN_PT) if accepted is not None else MIN_PT  # una excepción solo baja el mínimo
        pt = round(pt, 1)  # se compara con la cifra que se informa
        if pt < floor:
            why = (f"bajo la excepción aceptada de {floor:g} pt" if accepted is not None and floor < MIN_PT
                   else f"bajo {MIN_PT:g} pt")
            out.append(f"ERROR: {pre}letra impresa de {pt:.1f} pt ({why}) en hoja vertical; manda el {side} "
                       f"({w:.0f} × {h:.0f} px). Sin encoger ni quitar aire: sacar notas como «Nota.», acortar "
                       "tecnología o descripción (nunca el nombre) o subir \"font_scale\"; si no alcanza, "
                       "informar cuánto se llega y que el arquitecto decida (regla del plugin)")
        elif pt < MIN_PT:
            ref = spec.get("excepcion", "sin referencia a la bitácora")
            out.append(f"{pre}Excepción aceptada: letra de {pt:.1f} pt (mínimo aceptado {floor:g} pt; {ref})")
    return out


GENERATORS = ("c4/scripts/c4_drawio.py", "c4/scripts/seq_drawio.py", "c4/scripts/usecase_drawio.py",
              "aws/scripts/aws_drawio.py", "data/scripts/db_drawio.py")
SKILLS = Path(__file__).resolve().parents[2]


def cell_map(path):
    """{id: (texto, estilo)} de todas las páginas, sin la geometría."""
    out = {}
    for name, cells in pages(path):
        for cid, c in cells.items():
            if cid in ("0", "1"):
                continue
            out[f"{name}/{cid}"] = (c.get("value") or "", c.get("style") or "")
    return out


def regenerated(path):
    """El .drawio que sale de su spec con el generador que corresponde, o None si no tiene spec. Se prueban
    los generadores del plugin y se queda el que más se parece (el spec no dice cuál es)."""
    stem = os.path.splitext(path)[0]
    if not os.path.isfile(stem + ".spec.json"):
        return None
    folder, base = os.path.dirname(path) or ".", os.path.basename(stem)
    tmp = base + ".hand-check.drawio"
    best = None
    for g in GENERATORS:
        gen = SKILLS / g
        if not gen.is_file():
            continue
        try:
            subprocess.run([sys.executable, str(gen), base + ".spec.json", tmp], cwd=folder,
                           capture_output=True, timeout=120, check=False)
            got = cell_map(os.path.join(folder, tmp))
        except (OSError, ValueError, ET.ParseError, subprocess.SubprocessError):
            continue
        finally:
            if os.path.exists(os.path.join(folder, tmp)):
                os.remove(os.path.join(folder, tmp))
        score = len(set(got) ^ set(cell_map(path)))
        if best is None or score < best[0]:
            best = (score, got)
    return best[1] if best else None


def hand_edits(path):
    """El .drawio no se edita a mano: se cambia el spec y se regenera (regla del plugin; revisión en código
    desde la 2.20.2). ERROR si tiene elementos, textos o estilos que su spec no produce; la geometría (mover
    una caja) no se revisa."""
    gen = regenerated(path)
    if gen is None:
        return []
    now = cell_map(path)
    extra = [cid.split("/", 1)[1] for cid in now if cid not in gen]
    missing = [cid.split("/", 1)[1] for cid in gen if cid not in now]
    text = [cid.split("/", 1)[1] for cid in now if cid in gen and plain(now[cid][0]) != plain(gen[cid][0])]
    style = [cid.split("/", 1)[1] for cid in now if cid in gen and now[cid][1] != gen[cid][1]]
    out = []
    for what, ids in (("elementos que el spec no tiene", extra), ("elementos del spec que faltan", missing),
                      ("textos distintos a los del spec", text), ("estilos distintos a los del spec", style)):
        if ids:
            out.append(f"ERROR: {what} ({', '.join(ids[:6])}): el diagrama se cambia en su spec y se regenera, "
                       "nunca a mano ni con otro script; si se generó con otra versión del plugin, basta con "
                       "regenerarlo")
    return out


def check(path):
    problems = hand_edits(path)
    many = len(pages(path)) > 1
    for name, cells in pages(path):
        found = check_page(cells)
        problems += [f"[{name}] {p}" if many else p for p in found]
    with open(path, encoding="utf-8") as f:
        problems += ["Flecha hacia un elemento que no existe: " + d for d in edge_refs.dangling(f.read())]
    problems += data_model_tabs(pages(path))
    problems += size_notes(path, pages(path))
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
    # sin texto, el elemento se nombra por su id (regla del plugin, 2.19.0)
    label = {cid: short(plain(c.get("value"))) if plain(c.get("value")) else cid for cid, c in cells.items()}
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
        over = text_overflow(cells[cid], rects[cid])
        if over:
            problems.append(f"Texto que puede no caber: «{label[cid]}» ({int(rects[cid][2])}×{int(rects[cid][3])}; "
                            f"sobran unos {over[1]:.0f} px de {over[0]})")
    # estilo bien formado (regla del plugin, 2.19.0): lo que rompe el dibujo es ERROR
    problems += style_problems(cells, label)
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
    problems += outside_labels(cells, rects, label, boxes, containers, edge_labels)
    problems += corridors(cells, rects, label)
    problems += spacing(cells, rects, label)
    return problems


CELL_PROPS_RE = re.compile(r"font-size:\s*[\d.]+px(?=[A-Za-z])|\b(?:fontSize|fontColor|strokeColor|fillColor|labelPosition|verticalAlign)=")


def style_problems(cells, label):
    """ERROR si el HTML de una etiqueta trae propiedades de celda pegadas (por ejemplo
    «font-size:10.3pxfontSize=12.6») o etiquetas <font> sin cerrar; aviso si una caja sin texto
    lleva fontSize (no rompe nada, pero es basura de una edición a mano)."""
    out = []
    for cid, c in cells.items():
        value = html.unescape(c.get("value") or "")
        if value:
            if CELL_PROPS_RE.search(value):
                out.append(f"ERROR: estilo mal formado en «{label.get(cid, cid)}»: propiedades de celda dentro del HTML "
                           "de la etiqueta; regenerar desde el spec (con \"font_scale\" si hace falta) en vez de editar a mano")
            if len(re.findall(r"<font\b", value, re.I)) != len(re.findall(r"</font>", value, re.I)):
                out.append(f"ERROR: estilo mal formado en «{label.get(cid, cid)}»: etiqueta <font> sin cerrar")
        elif c.get("vertex") == "1" and re.search(r"(?:^|;)fontSize=", c.get("style") or ""):
            out.append(f"Caja sin texto con fontSize: «{cid}» (no rompe nada; sobra de una edición a mano)")
    return out


def outside_labels(cells, rects, label, boxes, containers, edge_labels):
    """Etiquetas que van fuera de su ícono (labelPosition o verticalLabelPosition): encimadas entre
    sí, sobre un elemento o sobre una etiqueta de flecha."""
    out, labs = [], []
    for cid, c in cells.items():
        st = style_of(c)
        text = plain(c.get("value"))
        if c.get("vertex") != "1" or not text or cid not in rects:
            continue
        lp, vp = st.get("labelPosition", "center"), st.get("verticalLabelPosition", "middle")
        if lp == "center" and vp == "middle":
            continue
        fs = float(st.get("fontSize", 11))
        lines = text.split("\n")
        w, h = max(len(l) for l in lines) * fs * 0.55, len(lines) * fs * 1.25
        x, y, bw, bh = rects[cid]
        lx = {"left": x - w - 4, "right": x + bw + 4}.get(lp, x + bw / 2 - w / 2)
        ly = {"bottom": y + bh + 2, "top": y - h - 2}.get(vp, y + bh / 2 - h / 2)
        labs.append((cid, text, (lx, ly, w, h)))
    for i, (cid, text, lab) in enumerate(labs):
        anc = ancestors(cells, cid)
        # regla del plugin (2.19.0): la etiqueta no debe salirse del grupo que contiene a su ícono
        parent = cells[cid].get("parent")
        if parent in rects and cells[parent].get("vertex") == "1":
            # el ancho se estima de más (0,55 por letra), así que aquí se usa el 90 %; el alto es fiable
            # y draw.io deja unos píxeles más de los estimados, así que se piden 6 px de aire abajo y arriba
            px, py, pw, ph = rects[parent]
            lx, ly, lw, lh = lab
            cx, lw = lx + lw / 2, lw * 0.9
            if cx - lw / 2 < px or cx + lw / 2 > px + pw or ly < py + 6 or ly + lh > py + ph - 6:
                out.append(f"Etiqueta que toca o se sale de su grupo: «{short(text)}» y el borde de «{label[parent]}»")
        for other in boxes:
            if other == cid or other in anc or other in containers or style_of(cells[other]).get("text") == "1":
                continue
            if inter(lab, rects[other]) > 6:
                out.append(f"Etiqueta encimada: «{short(text)}» sobre «{label[other]}»")
        for cid2, text2, lab2 in labs[i + 1:]:
            if inter(lab, lab2) > 6:
                out.append(f"Etiquetas encimadas: «{short(text)}» y «{short(text2)}»")
        for etext, elab in edge_labels:
            if inter(lab, elab) > 6:
                out.append(f"Etiqueta encimada: «{short(text)}» y la de la flecha «{short(etext)}»")
    return out


def corridors(cells, rects, label):
    """Dos flechas con tramos encimados en la misma línea (comparten pasillo). Solo con trazado fijo
    o recto; las que no comparten origen ni destino."""
    segs = []
    for eid, e in cells.items():
        if e.get("edge") != "1":
            continue
        seq = edge_points(cells, rects, e)
        g = e.find("mxGeometry")
        if not seq or not ((g is not None and g.find("Array") is not None) or len(seq) == 2):
            continue
        name = plain(e.get("value")) or f"{label.get(e.get('source'))} → {label.get(e.get('target'))}"
        segs.append((eid, {e.get("source"), e.get("target")}, short(name), seq))
    out = set()
    for i, (a, ends_a, na, sa) in enumerate(segs):
        for b, ends_b, nb, sb in segs[i + 1:]:
            if ends_a & ends_b:
                continue
            for p, q in zip(sa, sa[1:]):
                for r, t in zip(sb, sb[1:]):
                    if abs(p[0] - q[0]) < 0.5 and abs(r[0] - t[0]) < 0.5 and abs(p[0] - r[0]) < 4:
                        ov = min(max(p[1], q[1]), max(r[1], t[1])) - max(min(p[1], q[1]), min(r[1], t[1]))
                    elif abs(p[1] - q[1]) < 0.5 and abs(r[1] - t[1]) < 0.5 and abs(p[1] - r[1]) < 4:
                        ov = min(max(p[0], q[0]), max(r[0], t[0])) - max(min(p[0], q[0]), min(r[0], t[0]))
                    else:
                        continue
                    if ov > 12:
                        out.add(f"Flechas que comparten pasillo: «{na}» y «{nb}»")
    return sorted(out)


REF_RE = re.compile(r"\b(?:UC|QA|CON|CRN|AS|PA|ADR)-\d+\b")
PROTOCOLS = {"https", "http", "tls", "sql", "oidc", "pkce", "jwks", "dns", "tcp", "json", "grpc", "amqp", "smtp", "ssh", "indexeddb", "manual"}
STOP = {"de", "del", "la", "las", "el", "los", "y", "o", "a", "en", "con", "por", "para", "un", "una", "al", "que", "se", "su", "sus", "sin", "lo"}


def view_texts(path):
    """{clave: texto} de la primera página: cajas por id, flechas por (origen → destino)."""
    _, cells = pages(path)[0]
    out = {}
    for cid, c in cells.items():
        text = " ".join(plain(c.get("value")).split())
        if not text:
            continue
        if c.get("edge") == "1":
            key = "flecha %s → %s" % (c.get("source"), c.get("target"))  # por id: un nombre que cambia no la rompe
            out[key] = (out[key] + " | " + text) if key in out else text
        elif c.get("vertex") == "1":
            out[cid] = text
    return out


def lost(old, new):
    """Referencias, protocolos y palabras del texto anterior que no están en el nuevo."""
    refs = sorted(set(REF_RE.findall(old)) - set(REF_RE.findall(new)))
    words = lambda t: {w for w in re.findall(r"[\wáéíóúñü-]+", t.lower()) if len(w) > 2 and w not in STOP}
    gone = words(old) - words(new)
    protos = sorted(w.upper() for w in gone if w in PROTOCOLS)
    rest = sorted(w for w in gone if w not in PROTOCOLS and not REF_RE.fullmatch(w.upper()))
    return refs, protos, rest


def diff(old_path, new_path):
    a, b = view_texts(old_path), view_texts(new_path)
    lines = []
    for k in sorted(set(a) & set(b)):
        if a[k] == b[k]:
            continue
        refs, protos, rest = lost(a[k], b[k])
        what = []
        if refs:
            what.append("referencias " + ", ".join(refs))
        if protos:
            what.append("protocolos " + ", ".join(protos))
        if rest:
            what.append("palabras " + ", ".join(rest[:8]) + (" …" if len(rest) > 8 else ""))
        tag = "PIERDE" if refs or protos or rest else "forma"
        lines.append(f"- [{tag}] {k}: «{a[k]}» → «{b[k]}»" + (f"; desaparece: {'; '.join(what)}" if what else ""))
    for k in sorted(set(a) - set(b)):
        lines.append(f"- [SALE] {k}: «{a[k]}»")
    for k in sorted(set(b) - set(a)):
        lines.append(f"- [ENTRA] {k}: «{b[k]}»")
    print(f"{new_path} frente a {old_path}: {len(lines)} cambio(s) de texto"
          + ("; los marcados PIERDE requieren la aprobación del arquitecto (regla del plugin)" if any("[PIERDE]" in l or "[SALE]" in l for l in lines) else ""))
    for l in lines:
        print(l)
    return 0


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--diff":
        if len(sys.argv) != 4:
            print("Uso: check_drawio.py --diff <anterior.drawio> <nuevo.drawio>")
            return 2
        old, new = inside(sys.argv[2]), inside(sys.argv[3])
        if old is None or new is None:
            print("Las dos versiones deben estar dentro del proyecto (regla del plugin)")
            return 2
        return diff(old, new)
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    errors = 0
    for arg in sys.argv[1:]:
        path = inside(arg)
        if path is None:
            print(f"{arg}: fuera del proyecto, no se revisa (regla del plugin)")
            continue
        try:
            probs = check(path)
        except Exception as exc:  # un archivo dañado no detiene a los demás
            print(f"{arg}: no se pudo revisar ({exc})")
            continue
        errs = [p for p in probs if p.startswith("ERROR")]
        errors += len(errs)
        if probs:
            print(f"{arg}: {len(errs)} error(es) y {len(probs) - len(errs)} aviso(s); los avisos, a revisar en el PNG")
            for p in dict.fromkeys(errs + [p for p in probs if not p.startswith("ERROR")]):
                print(f"  - {p}")
        else:
            print(f"{arg}: sin choques detectados")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
