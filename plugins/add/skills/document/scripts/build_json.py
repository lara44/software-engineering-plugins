#!/usr/bin/env python3
"""Arma document.json y record.json a partir de los archivos .md del proceso, para que el
modelo no tenga que copiarlos a mano.

Uso (desde la raíz del proyecto):
    python3 build_json.py document [--notes <archivo>]
    python3 build_json.py record   [--notes <archivo>]
    python3 build_json.py verificar   (después de los dos: nada se perdió entre documento y registro)

- Lo que es copia de los archivos aprobados lo arma este script: caso de negocio,
  requisitos, escenarios, ADR, pendientes del tablero, paso 1 e iteraciones cerradas.
- Lo que es redacción (introducción, decisiones vigentes, texto de las vistas, tácticas,
  trazabilidad, validación) y la fila nueva del control del documento
  vienen de un archivo de notas que escribe el asistente:
      architecture/add/5-documents/source/document-notes.json
      architecture/add/5-documents/source/record-notes.json
  Si una clave de redacción no está en las notas, se conserva la del JSON anterior.
- Las filas del control del documento se conservan; la fila "control_nueva" de las
  notas se agrega al final si su versión no está ya.
- Solo usa la biblioteca estándar.
"""
import glob
import hashlib
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "start", "scripts"))
from project_path import project_path  # noqa: E402  regla del plugin: solo dentro del proyecto

BR = r"<br\s*/?>"  # salto de línea dentro de una celda

ADD = os.path.join("architecture", "add")
SRC = os.path.join(ADD, "5-documents", "source")
REL = "../.."  # de 5-documents/source/ a architecture/add/

DOC_NOTES_KEYS = ["introduccion", "decisiones", "vistas", "tacticas", "trazabilidad", "validacion"]
REC_NOTES_KEYS = ["introduccion", "referencias"]
CONTROL_WORDS = 15  # comentario del control: una línea (regla del plugin, 2.17.1)


# ------------------------------------------------------------------ markdown
def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def strip_comment(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def header_fields(text):
    m = re.search(r"<!--\s*estado(.*?)-->", text, flags=re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip()
    return out


def clean(s):
    codes = []

    def keep(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"
    s = re.sub(r"`([^`]*)`", keep, s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], s)
    s = s.replace("\\|", "|")
    s = re.sub(r"\[Propuesta\]\s*", "", s)
    # Enlace de Markdown: en el Word va solo el texto; las rutas de archivos no van (regla del plugin, 2.17).
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r"\1", s)
    s = strip_paths(s)
    return s.strip()


# Un nombre suelto con mayúscula inicial que termina en .js (Node.js, Vue.js, D3.js) es una tecnología,
# no un archivo (regla del plugin, 2.20.1).
PATH_RE = re.compile(r"(?<![\w:/])(?![A-Z0-9][\w-]*\.js\b)(?:[\w.-]+/)*[\w.-]+\.(?:md|json|drawio|png|svg|py|js|yaml|yml|txt|csv)\b")


PATH_WARNINGS = set()  # carpetas nombradas en texto que va al Word: el modelo reescribe la frase
DIR_RE = re.compile(r"(?<![\w:/])(?:\.source-text|sources|architecture|diagrams|analysis|views|adr|domain|"
                    r"previous-versions|previous-design|round-\d+|it-\d+)/(?:[\w.-]+/?)*")


def strip_paths(s):
    """Quita rutas de archivo del texto que va al Word, solo donde quitarlas no rompe la frase:
    todo el contenido de un paréntesis, o lo que sigue a "Etiqueta:". Si la ruta está a mitad de
    frase, o es una carpeta, no se toca: se avisa para que el modelo reescriba la frase."""
    if "://" in s:
        return s
    s = re.sub(r"(:\s*)`?" + PATH_RE.pattern + r"`?\s*\(\s*`?" + PATH_RE.pattern + r"`?\s*\)\s*\(([^()]*)\)",
               r"\1\2", s)                                                  # "Vista: a.md (d/a.md) (A, B)" -> "Vista: A, B"
    s = re.sub(r"\(\s*`?" + PATH_RE.pattern + r"`?\s*\)", "", s)           # "(diagrams/x.md)"
    s = re.sub(r"(:\s*)`?" + PATH_RE.pattern + r"`?(?=\s*(?:[.;,]|\(|$))", r"\1", s)  # "Recorrido: a/b.md."
    for m in PATH_RE.findall(s) + DIR_RE.findall(s):
        PATH_WARNINGS.add(m)
    s = re.sub(r"\(\s*\)", "", s)
    s = re.sub(r"[ \t]+([,;:]|\.(?=\s|$))", r"\1", s)
    s = re.sub(r":\s*([.;,])", r"\1", s)                       # "Recorrido: ." -> "Recorrido."
    s = re.sub(r"[ \t]{2,}", " ", s)
    return s.strip()


def cap(s):
    s = s.strip()
    return s[:1].upper() + s[1:] if s else s


def sections(text, level):
    """{título: cuerpo} de los encabezados del nivel dado (ignora bloques de código)."""
    out, cur, buf, fence = {}, None, [], False
    mark = "#" * level + " "
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fence = not fence
        if not fence and re.match(r"^#{1,%d} " % level, line):
            if cur is not None:
                out[cur] = "\n".join(buf)
            cur = line[len(mark):].strip() if line.startswith(mark) else None
            buf = []
            continue
        if cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf)
    return out


def find(secs, prefix):
    for k, v in secs.items():
        if k.lower().startswith(prefix.lower()):
            return v
    return ""


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def tables(body):
    """Lista de tablas; cada una es (encabezado, filas)."""
    out, cur = [], []
    for line in body.split("\n") + [""]:
        if line.strip().startswith("|"):
            cur.append(line)
        else:
            if len(cur) >= 2 and re.match(r"^\|?\s*:?-{2,}", cur[1].strip()):
                out.append((split_row(cur[0]), [split_row(r) for r in cur[2:]]))
            cur = []
    return out


# Nota de una figura (regla del plugin, 2.19.0): la línea «*Nota.* …» que va justo debajo de una
# imagen en un .md. No es un párrafo del texto: va al Word debajo de su figura.
DRAWIO = ".drawio"
NOTE_RE = re.compile(r"^\s*(?:\*Nota\.\*|_Nota\._|Nota\.)\s+(\S.*)$")


def blocks(body):
    """Párrafos y viñetas fuera de tablas, imágenes y separadores, en orden."""
    paras, bullets, cur = [], [], []
    for line in body.split("\n"):
        s = line.strip()
        skip = (not s or s.startswith("|") or s.startswith("![") or s.startswith("<img")
                or s == "---" or s.startswith("<!--") or NOTE_RE.match(s))
        if skip:
            if cur:
                paras.append(" ".join(cur))
                cur = []
            continue
        if re.match(r"^[-*] ", s):
            if cur:
                paras.append(" ".join(cur))
                cur = []
            bullets.append(clean(s[2:]))
            paras.append(None)  # marca de viñeta
            continue
        cur.append(s)
    if cur:
        paras.append(" ".join(cur))
    return [clean(p) for p in paras if p], bullets


def paragraphs(body):
    return blocks(body)[0]


def bullets(body):
    return blocks(body)[1]


def images(body):
    out = []
    for m in re.finditer(r"!\[([^\]]*)\]\(([^)]+)\)|<img[^>]*src=\"([^\"]+)\"[^>]*alt=\"([^\"]*)\"", body):
        if m.group(2):
            out.append((m.group(1), m.group(2)))
        else:
            out.append((m.group(4), m.group(3)))
    return out


def rel_image(md_path, img):
    """Ruta de una imagen citada en un .md, relativa a 5-documents/source/."""
    absolute = os.path.normpath(os.path.join(os.path.dirname(md_path), img))
    return os.path.relpath(absolute, SRC).replace(os.sep, "/")


def retired(text):
    return "(retirado" in text.lower() or text.strip().startswith("~~")


def ids_in(text):
    return re.findall(r"\b(?:UC|QA|CON|CRN|AS)-\d+\b", text)


# ------------------------------------------------------------------ sections 1 y 2
SCALE_RE = re.compile(r"^Escala de respaldo:\s*(.+)$", re.M)


def support_scale():
    """La leyenda de la escala de respaldo del proyecto (regla del plugin, 2.20.2): la primera línea
    «Escala de respaldo:» del encabezado del caso de negocio o de los requisitos. Si el texto usa niveles,
    el lector del Word tiene que saber qué significan."""
    for folder, name in (("1-business-case", "business-case.md"), ("2-requirements", "requirements.md")):
        m = SCALE_RE.search(strip_comment(read(os.path.join(ADD, folder, name))))
        if m:
            return clean(m.group(1))
    return ""


def business_case():
    path = os.path.join(ADD, "1-business-case", "business-case.md")
    text = strip_comment(read(path))
    h1 = re.search(r"^# (.+)$", text, flags=re.M)
    system = h1.group(1).split("—", 1)[-1].strip() if h1 else ""
    s3 = sections(text, 3)
    ctx = find(s3, "1.1")
    obj = find(s3, "1.2")
    act = find(s3, "1.3")
    actors, externals, mode = [], [], None
    for line in act.split("\n"):
        st = line.strip()
        if st.lower().startswith("actores"):
            mode = "a"
        elif st.lower().startswith("sistemas externos"):
            mode = "s"
        elif re.match(r"^[-*] ", st) and mode:
            item = clean(st[2:])
            if not retired(item):
                (actors if mode == "a" else externals).append(item if item.endswith(".") else item + ".")
    context_image = os.path.join(ADD, "1-business-case", "diagrams", "images", "c4-context.png")
    return {
        "system": system,
        "contexto": paragraphs(ctx),
        "objetivos": [b for b in bullets(obj) if not retired(b)],
        "actores": actors,
        "sistemas_externos": externals,
        "diagrama": f"{REL}/1-business-case/diagrams/images/c4-context.png" if os.path.exists(context_image) else None,
    }


def requirements():
    path = os.path.join(ADD, "2-requirements", "requirements.md")
    text = strip_comment(read(path))
    s3 = sections(text, 3)
    out = {"casos_uso": [], "tabla_escenarios": [], "escenarios": [], "restricciones": [],
           "preocupaciones": [], "supuestos": []}
    for hdr, rows in tables(find(s3, "2.1")):
        for r in rows:
            if len(r) >= 3 and re.match(r"UC-\d+", clean(r[0])) and not retired(" ".join(r)):
                out["casos_uso"].append({"id": clean(r[0]), "nombre": clean(r[1]), "descripcion": clean(r[2])})
    qa_body = find(s3, "2.2")
    # La nota que dice que la prioridad es provisional (pendiente de una pregunta al interesado) se copia
    # al documento, para que el supuesto provisional quede visible (regla del plugin, 2.20.2).
    head = re.split(r"^####\s", qa_body, maxsplit=1, flags=re.M)[0]
    out["escenarios_nota"] = [clean(x) for x in paragraphs(head)
                              if not x.lstrip().startswith("|") and re.search(r"\bprovisional", x, re.I)]
    attr = ""
    for hdr, rows in tables(qa_body):
        for r in rows:
            if len(r) < 3:
                continue
            if clean(r[0]):
                attr = clean(r[0])
            ref = clean(r[1]) if clean(r[1]) else (out["tabla_escenarios"][-1]["refinamiento"] if out["tabla_escenarios"] else "")
            m = re.match(r"(QA-\d+):\s*(.*)", clean(r[2]))
            if not m or retired(r[2]):
                continue
            out["tabla_escenarios"].append({
                "id": m.group(1), "atributo": attr, "refinamiento": ref, "texto": m.group(2),
                "caso_uso": clean(r[3]) if len(r) > 3 else "", "prioridad": clean(r[4]) if len(r) > 4 else ""})
    for title, body in sections(qa_body, 4).items():
        m = re.match(r"(QA-\d+)\s*[—-]\s*(.+)", title)
        if not m or retired(title):
            continue
        fields = {}
        for b in bullets(body):
            if ":" in b:
                k, v = b.split(":", 1)
                fields[k.strip().lower()] = v.strip()
        a = fields.get("atributo", "")
        pr = re.search(r"\((\w),\s*(\w)\)", a)
        a_name = re.sub(r"\s*(?:·\s*)?\(\w,\s*\w\)\s*$", "", a)
        atributo, _, refinamiento = a_name.partition("›")
        out["escenarios"].append({
            "id": m.group(1), "nombre": clean(m.group(2)),
            "atributo": atributo.strip(), "refinamiento": refinamiento.strip(),
            "negocio": pr.group(1) if pr else "", "dificultad": pr.group(2) if pr else "",
            "fuente": cap(fields.get("fuente", "")), "estimulo": cap(fields.get("estímulo", fields.get("estimulo", ""))),
            "ambiente": cap(fields.get("ambiente", "")), "artefacto": cap(fields.get("artefacto", "")),
            "respuesta": cap(fields.get("respuesta", "")), "medida": cap(fields.get("medida", "")),
            "caso_uso": fields.get("caso de uso asociado", ""),
        })
    for key, prefix in (("restricciones", "2.3"), ("preocupaciones", "2.4")):
        for hdr, rows in tables(find(s3, prefix)):
            for r in rows:
                if len(r) >= 2 and ids_in(r[0]) and not retired(" ".join(r)):
                    out[key].append([clean(r[0]), clean(r[1])])
    for hdr, rows in tables(find(s3, "2.5")):
        for r in rows:
            if len(r) >= 4 and ids_in(r[0]) and not retired(" ".join(r)):
                out["supuestos"].append([clean(r[0]), clean(r[1]), clean(r[2]), clean(r[3])])
    uc_image = os.path.join(ADD, "2-requirements", "diagrams", "images", "use-cases.png")
    out["diagrama_casos_uso"] = f"{REL}/2-requirements/diagrams/images/use-cases.png" if os.path.exists(uc_image) else None
    return out


# ------------------------------------------------------------------ proceso de diseño
def rounds():
    out = []
    for d in sorted(glob.glob(os.path.join(ADD, "3-design-process", "round-*")),
                    key=lambda p: int(re.findall(r"\d+", os.path.basename(p))[0])):
        num = int(re.findall(r"\d+", os.path.basename(d))[0])
        out.append((num, d))
    return out


def step1(round_dir):
    path = os.path.join(round_dir, "step-1.md")
    if not os.path.exists(path):
        return None, []
    text = strip_comment(read(path))
    head = text.split("\n---", 1)[0]
    head_body = "\n".join(l for l in head.split("\n") if not l.startswith("#"))
    notes = [p for p in paragraphs(head_body) if not re.match(r"^(Aprobado|Borrador)\b", p)]
    body = text.split("\n---", 1)[1] if "\n---" in text else text
    tbls = tables(body)
    categorias, prioridades, hoja, primarios = [], [], [], []
    for hdr, rows in tbls:
        h0 = clean(hdr[0]).lower()
        if h0.startswith("categor"):
            for r in rows:
                parts = [clean(p) for p in re.split(BR, r[1]) if clean(p)]
                categorias.append([clean(r[0]), parts])
                if clean(r[0]).lower().startswith("requisitos funcionales"):
                    primarios = [p.split(":")[0] for p in parts if re.match(r"UC-\d+:", p)]
        elif h0.startswith("escenario"):
            prioridades = [[clean(c) for c in r[:3]] for r in rows]
        elif h0.startswith("iteraci"):
            hoja = [[clean(c) for c in r[:3]] for r in rows]
    crit = re.search(r"Criterio de [\"“]?completamente abordado[\"”]?:\s*(.+)", body)
    p1 = {"categorias": categorias, "prioridades": prioridades,
          "prioridades_en": "Escenarios de atributos de calidad"}
    if notes:
        p1["prioridades_nota"] = " ".join(notes)
    if crit:
        p1["criterio"] = clean(crit.group(1))
    p1["hoja_ruta"] = hoja
    return p1, primarios


def split_ids(items):
    """Parte "CON-1 Algo, CON-2 Otra (con, comas)" por las comas que preceden a un ID."""
    return [clean(x) for x in re.split(r",\s+(?=(?:UC|QA|CON|CRN|AS)-\d)", items) if clean(x)]


def iteration(path):
    raw = read(path)
    fields = header_fields(raw)
    text = strip_comment(raw)
    h1 = re.search(r"^# Iteración \d+:\s*(.+)$", text, flags=re.M)
    s2 = sections(text, 2)
    it = {"numero": int(fields.get("iteration", "0") or 0),
          "titulo": h1.group(1).strip() if h1 else "",
          "abierta": fields.get("opened", ""), "cerrada": fields.get("closed", "")}
    # paso 2
    b = find(s2, "Paso 2")
    groups = []
    for x in bullets(b):
        if ":" in x:
            g, items = x.split(":", 1)
            groups.append({"grupo": g.strip(), "items": [cap(i) for i in split_ids(items)] or [cap(items.strip())]})
    it["paso2"] = {"texto": paragraphs(b), "drivers": groups}
    # paso 3
    b = find(s2, "Paso 3")
    p3 = {"texto": paragraphs(b)}
    imgs = images(b)
    if imgs:
        p3["diagrama"] = rel_image(path, imgs[0][1])
    it["paso3"] = p3
    # paso 4
    b = find(s2, "Paso 4")
    decisions = []
    for hdr, rows in tables(b):
        for r in rows:
            if len(r) < 2:
                continue
            cell = r[1]
            parts = re.split(r"<br\s*/?>\s*\*?Alternativas descartadas:?\*?\s*:?", cell, maxsplit=1)
            fund = clean(re.sub(BR, " ", parts[0]))
            d = {"decision": clean(r[0]), "fundamentacion": fund}
            if len(parts) > 1:
                alts, after = [], []
                for a in re.split(BR, parts[1]):
                    bullet = re.match(r"^\s*[-*]\s", a)
                    a = clean(re.sub(r"^\s*[-*]\s*", "", a))
                    if not a:
                        continue
                    if not bullet and alts:
                        # una línea sin viñeta después de la lista («Ver ADR-xxx.») es de la razón, no una alternativa (2.20.1)
                        after.append(a)
                        continue
                    t, _, why = a.partition(": ")
                    alts.append([t.strip(), why.strip()] if why else [a, ""])
                if after:
                    d["fundamentacion"] = " ".join([fund] + after).strip()
                d["alternativas"] = alts if len(alts) > 1 or (alts and alts[0][1]) else (alts[0][0] if alts else "")
            else:
                m = re.search(r"(No se consideraron otras alternativas.*)$", fund)
                if m:
                    d["fundamentacion"] = fund[:m.start()].strip()
                    d["alternativas"] = m.group(1)
            decisions.append(d)
    paras = paragraphs(b)
    it["paso4"] = {"intro": paras[0] if paras else "", "decisiones": decisions}
    # paso 5
    b = find(s2, "Paso 5")
    rows5 = [[clean(re.sub(BR, " ", c)) for c in r[:2]] for hdr, rows in tables(b) for r in rows if len(r) >= 2]
    paras = paragraphs(b)
    nuevas = [p for p in paras if p.lower().startswith("preocupaciones nuevas")]
    rest = [p for p in paras[1:] if p not in nuevas]
    p5 = {"intro": paras[0] if paras else "", "decisiones": rows5, "texto": rest}
    if nuevas:
        val = nuevas[0].split(":", 1)[1].strip()
        p5["preocupaciones_nuevas"] = cap(val)
    it["paso5"] = p5
    # paso 6
    b = find(s2, "Paso 6")
    p6 = {"texto": paragraphs(b)}
    seqs, views = [], []
    for alt, src in images(b):
        entry = {"imagen": rel_image(path, src),
                 "_png": os.path.normpath(os.path.join(os.path.dirname(path), src))}
        if os.path.basename(src).startswith("seq-"):
            entry["titulo"] = alt or "Secuencia"
            seqs.append(entry)
        else:
            # El texto alternativo dice qué muestra la imagen (regla del plugin): "Componentes: Recepción".
            entry["titulo"] = f"{alt} · iteración {it['numero']}" if alt else f"Vista · iteración {it['numero']}"
            views.append(entry)
    interfaces, resp, rel, mensajes = [], [], [], []
    for hdr, rows in tables(b):
        h0 = clean(hdr[0]).lower()
        if h0.startswith("elemento"):
            # desde la 2.18: Elemento | Nombre en el código | Responsabilidad (regla del plugin)
            n = 3 if len(hdr) >= 3 and "código" in clean(hdr[1]).lower() else 2
            resp = [[clean(c) for c in r[:n]] for r in rows]
        elif h0.startswith("relación") or h0.startswith("relacion"):
            rel = [[clean(c) for c in r[:2]] for r in rows]
        elif h0 in ("n.º", "nº", "n.o", "no.", "n°", "#") and len(hdr) >= 5:
            # tabla de mensajes de una secuencia (desde la 2.11.0): N.º | Mensaje | Elemento | Método | Descripción;
            # desde la 2.18 la cuarta columna se llama «Nombre en el código»
            mensajes.append(([[clean(c) for c in r[:5]] for r in rows], "código" in clean(hdr[3]).lower()))
        elif (h0.startswith("nombre del método") or h0.startswith("nombre del metodo") or h0.startswith("método")
              or (h0.startswith("operación") and len(hdr) >= 3)):
            # "Nombre del método | Descripción" o, desde la 2.18, "Operación | Nombre en el código | Descripción"
            width = 3 if h0.startswith("operación") else 2
            # Una sola tabla con filas separadoras "| **Elemento: X** | |" (backlog 83): cada
            # separador abre el grupo de ese elemento y no es una fila de método.
            groups, cur = [], None
            for r in rows:
                c0 = clean(r[0]) if r else ""
                rest = "".join(clean(c) for c in r[1:])
                if c0.lower().startswith("elemento:") and not rest:
                    cur = {"elemento": c0.split(":", 1)[1].strip(), "metodos": []}
                    groups.append(cur)
                    continue
                if cur is None:
                    cur = {"elemento": "", "metodos": []}
                    groups.append(cur)
                cur["metodos"].append([clean(c) for c in r[:width]])
            interfaces.extend(g for g in groups if g["metodos"])
    # el elemento de cada tabla de métodos es el encabezado de nivel 3 o la línea en negrita anterior
    sin_nombre = [m for m in interfaces if not m["elemento"]]
    for m, sub in zip(sin_nombre, [k for k, v in sections(b, 3).items() if tables(v)]):
        m["elemento"] = clean(sub)
    # cada tabla de mensajes va con la secuencia que la precede, en orden
    for s_, m in zip(seqs, mensajes):
        s_["mensajes"] = m[0]
        if m[1]:
            s_["codigo"] = True
    if seqs:
        p6["secuencias"] = seqs
    if interfaces:
        p6["interfaces"] = interfaces
    if views:
        p6["vistas"] = views
    if resp:
        p6["responsabilidades"] = resp
    if rel:
        p6["relaciones"] = rel
    it["paso6"] = p6
    # paso 7
    b = find(s2, "Paso 7")
    paras = paragraphs(b)
    p7 = {"texto": paras[0] if paras else "", "tablero": []}
    for hdr, rows in tables(b):
        if clean(hdr[0]).lower().startswith("no abordado"):
            p7["tablero"] = [[clean(c) for c in (r + ["", "", "", ""])[:4]] for r in rows]
    for p in paras[1:]:
        low = p.lower()
        if low.startswith("recorrido"):
            # Se quita solo la etiqueta del inicio ("Recorrido del modelo de datos:"), no lo que va hasta
            # el primer ":" del texto: "(H-1: …)" también lleva dos puntos.
            c = clean(p)  # primero los enlaces a texto: "([recorrido](analysis/…))" → "(recorrido)"
            m = re.match(r"\s*\**\s*recorrido(?:\s+del\s+modelo\s+de\s+datos)?\s*(?:\([^)]*\))?\s*\**"
                         r"\s*[:.\u2014-]?\s*\**\s*", c, re.I)
            p7["recorrido"] = c[m.end():] if m else c
        elif low.startswith("revisión") or low.startswith("revision"):
            p7["revision"] = p.split(":", 1)[1].strip() if ":" in p else p
    it["paso7"] = p7
    return it


# ------------------------------------------------------------------ vistas repetidas
def _text(v):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", v or ""))).strip()


def structure(png):
    """Estructura de una vista, para saber si cambió (regla del plugin, 2.17.1).
    Se lee del .drawio que está junto a la imagen (diagrams/images/x.png → diagrams/x.drawio;
    x-2.png es la página 2). En un diagrama C4, los elementos son las cajas con nombre
    (celdas <id>_title) y las relaciones, sus flechas; las descripciones no cuentan. En los
    demás diagramas (secuencias, datos, AWS) solo se compara la huella de cajas y flechas,
    sin lista de cambios. Sin .drawio, la huella del PNG."""
    stem = os.path.splitext(os.path.basename(png))[0]
    base = os.path.dirname(os.path.dirname(png))
    page = None
    drawio = os.path.join(base, stem + DRAWIO)
    m = re.match(r"(.+)-(\d+)$", stem)
    if not os.path.exists(drawio) and m:
        drawio, page = os.path.join(base, m.group(1) + DRAWIO), int(m.group(2))
    if not os.path.exists(drawio):
        if not os.path.exists(png):
            return None
        return {"huella": hashlib.sha1(open(png, "rb").read(), usedforsecurity=False).hexdigest()}
    try:
        diagrams = list(ET.parse(drawio).getroot().iter("diagram"))
    except ET.ParseError:
        return None
    if page and len(diagrams) >= page:
        diagrams = [diagrams[page - 1]]
    else:
        diagrams = diagrams[:1]  # imagen sin número: la primera pestaña (en el modelo de datos, la de español)
    cells = [c for d in diagrams for c in d.iter("mxCell")]
    names = {}
    for c in cells:
        i = c.get("id") or ""
        if i.endswith("_title"):
            b = re.search(r"<b>(.*?)</b>", c.get("value") or "", re.S)
            names[c.get("parent")] = _text(b.group(1) if b else c.get("value"))
    edges = sorted((c.get("source") or "", c.get("target") or "", _text(c.get("value")) if not names else "")
                   for c in cells if c.get("edge"))
    if not names:
        boxes = sorted(_text(c.get("value")) for c in cells if c.get("vertex"))
        return {"huella": hashlib.sha1(json.dumps([boxes, edges]).encode(), usedforsecurity=False).hexdigest()}
    # Desde la 2.18 se compara por el id de cada elemento, que no cambia con su nombre ni su idioma;
    # los nombres solo sirven para escribir la línea de cambios.
    return {"elementos": sorted(names), "relaciones": sorted({(s, t) for s, t, _ in edges}), "nombres": names}


def _changes(old, new):
    """Una línea corta: hasta 4 nombres; si cambian más, solo cuántos."""
    if "elementos" not in old or "elementos" not in new:
        return ""
    on, nn = old.get("nombres", {}), new.get("nombres", {})
    add = [nn.get(e, e) for e in new["elementos"] if e not in old["elementos"]]
    rem = [on.get(e, e) for e in old["elementos"] if e not in new["elementos"]]
    nrel = set(map(tuple, new["relaciones"])) != set(map(tuple, old["relaciones"]))
    if not add and not rem and not nrel:
        renamed = [e for e in new["elementos"] if on.get(e) != nn.get(e)]
        if len(renamed) > len(new["elementos"]) / 2:
            return "IDIOMA"
        return "cambia el nombre de " + ", ".join(f"{on.get(e)} (ahora {nn.get(e)})" for e in renamed[:4])
    if len(add) + len(rem) > 4:
        parts = []
        if add:
            parts.append(f"agrega {len(add)} elementos")
        if rem:
            parts.append(f"quita {len(rem)}" + ("" if add else " elementos"))
        return " y ".join(parts)
    parts = []
    if add:
        parts.append("agrega " + ", ".join(add))
    if rem:
        parts.append("quita " + ", ".join(rem))
    if nrel:
        parts.append("ajusta sus relaciones" if parts else "cambia las relaciones entre sus elementos")
    return "; ".join(parts)


def once_per_view(rondas):
    """Cada vista va completa una sola vez en el registro (regla del plugin, 2.17.1): en la iteración
    que la crea. En las siguientes vuelve completa solo si cambia su estructura (elementos o
    relaciones), con una línea de qué cambió; si no, queda una línea en su lugar."""
    seen = {}
    for rnd in rondas:
        for it in rnd["iteraciones"]:
            p6 = it.get("paso6", {})
            for key in ("vistas", "secuencias"):
                out = []
                for e in p6.get(key, []):
                    png = e.pop("_png", None)
                    vid = os.path.splitext(os.path.basename(png or e["imagen"]))[0]
                    sig = structure(png) if png else None
                    title = re.sub(r"\s*·\s*iteración \d+$", "", e.get("titulo", "Vista"))
                    if vid in seen and sig is not None and sig == seen[vid][1]:
                        out.append({"titulo": title, "sin_cambios": f"{title}: igual que en la iteración {seen[vid][0]}."})
                        continue
                    if vid in seen and sig is not None:
                        ch = _changes(seen[vid][1], sig)
                        if ch == "IDIOMA":
                            e["cambios"] = "La vista pasa a español; no cambia su estructura."
                        else:
                            e["cambios"] = f"Cambios frente a la iteración {seen[vid][0]}: {ch}." if ch else \
                                f"Cambia frente a la iteración {seen[vid][0]}."
                    seen[vid] = (it["numero"], sig)
                    out.append(e)
                if out:
                    p6[key] = out
    return rondas


def closed_iterations(round_dir):
    out = []
    for p in glob.glob(os.path.join(round_dir, "it-*", "it-*.md")):
        if header_fields(read(p)).get("status") == "cerrada":
            out.append(p)
    return sorted(out, key=lambda p: int(re.findall(r"it-(\d+)\.md", p)[0]))


def adrs():
    out = []
    files = sorted(glob.glob(os.path.join(ADD, "3-design-process", "adr", "ADR-*.md")),
                   key=lambda p: int(re.findall(r"\d+", os.path.basename(p))[0]))
    for path in files:
        text = strip_comment(read(path))
        estado = re.search(r"^Estado:\s*(.+)$", text, flags=re.M)
        estado = estado.group(1).strip() if estado else ""
        h1 = re.search(r"^# (ADR-\d+)\s*[—-]\s*(.+)$", text, flags=re.M)
        fecha = re.search(r"^Fecha:\s*(\S+)", text, flags=re.M)
        decidio = re.search(r"^Decidió:\s*(.+)$", text, flags=re.M)
        ev = re.search(r"^Evidencia:[ \t]*(.*?)\n(?=## )", text, flags=re.M | re.S)
        evid = ""
        if ev:
            inline, items = ev.group(1).split("\n", 1)[0].strip(), bullets(ev.group(1))
            evid = " ".join([clean(inline)] + items).strip() if inline else " ".join(items)
        s2 = sections(text, 2)
        ctx = find(s2, "Contexto")
        alts = []
        for title, body in sections(find(s2, "Alternativas"), 3).items():
            t = re.sub(r"^\d+\.\s*", "", title)
            is_chosen = bool(re.search(r"\(elegida\)\s*$", t))
            t = re.sub(r"\s*\(elegida\)\s*$", "", t)
            desc, pro, con, cur = [], [], [], None
            for line in body.split("\n"):
                st = line.strip()
                m = re.match(r"^- (Descripción|Ventajas|Desventajas):\s*(.*)$", st)
                if m and not line.startswith("  "):
                    cur = {"Descripción": desc, "Ventajas": pro, "Desventajas": con}[m.group(1)]
                    if m.group(2):
                        cur.append(clean(m.group(2)))
                elif re.match(r"^[-*] ", st) and cur is not None:
                    cur.append(clean(st[2:]))
                elif st and cur is not None and not st.startswith("|"):
                    cur.append(clean(st))
            a = {"titulo": clean(t)}
            if is_chosen:
                a["elegida"] = True
            a.update({"descripcion": cap(" ".join(desc)), "ventajas": pro, "desventajas": con})
            alts.append(a)
        out.append({
            "id": h1.group(1) if h1 else os.path.basename(path)[:-3],
            "titulo": clean(h1.group(2)) if h1 else "",
            "contexto": [p for p in blocks_all(ctx)],
            "alternativas": alts,
            "decision": blocks_all(find(s2, "Decisión")),
            "consecuencias": blocks_all(find(s2, "Consecuencias")),
            # un ADR retirado conserva «· consolidado en ADR-yyy» (regla del plugin, 2.20.0)
            "estado": cap(estado.strip() if estado.lower().startswith("retirado") else estado.split("·")[0].strip()),
            "fecha": fecha.group(1) if fecha else "",
            "decidio": cap(re.sub(r"^(el|la|los|las)\s+", "", clean(decidio.group(1)), flags=re.I)) if decidio else "",
            "evidencia": evid,
            "_estado_raw": estado,
        })
    return out


DRIVER_RE = re.compile(r"\b(?:UC|QA|CON|CRN)-\d+\b")


CHOICE_PREFIX_RE = re.compile(r"^[^\W\d_]+ \d+\.\s+")


def chosen(a):
    """Lo elegido en un ADR: las alternativas marcadas «elegida» (todas, si el ADR decide varias cosas,
    separadas por «;» y sin el prefijo de grupo como «Puerta 1.», regla del plugin, 2.20.2) o, si no hay,
    la primera frase de la decisión."""
    picks = [CHOICE_PREFIX_RE.sub("", x["titulo"]).strip() for x in a["alternativas"] if x.get("elegida")]
    picks = [t if i == 0 or not re.match(r"^\w[a-záéíóúñ]", t) else t[0].lower() + t[1:]
             for i, t in enumerate(picks)]
    out = "; ".join(picks)
    if not out:
        first = next((b for b in a["decision"] if isinstance(b, str) and b.strip()), "")
        out = re.split(r"(?<=\.)\s", first, maxsplit=1)[0] if first else ""
    return out


def adr_index(items):
    """Lista de ADR del documento (regla del plugin, 2.20.0): número, tema, lo que se eligió y drivers.
    «Decisión» nombra lo elegido (la alternativa marcada «elegida» o, si no hay, la primera frase de la
    decisión), para que la sección 3 no pierda qué tecnología o concepto se eligió."""
    rows = []
    for a in items:
        source = a["evidencia"] or " ".join(b for b in a["contexto"] if isinstance(b, str))
        drivers = list(dict.fromkeys(DRIVER_RE.findall(source)))
        rows.append([a["id"], a["titulo"], chosen(a), ", ".join(drivers) or "—"])
    return rows


def _adr_num(adr_id):
    m = re.match(r"ADR-(\d+)", adr_id)
    return int(m.group(1)) if m else None


def adr_gap_note(vigentes, todos):
    """Explica los números que faltan en la lista de ADR (regla del plugin, 2.20.2): un ADR reemplazado
    dice por cuál; un número sin archivo o con un ADR retirado fue una propuesta descartada antes de
    aprobarse (los números no se reutilizan)."""
    shown = {_adr_num(a["id"]) for a in vigentes} - {None}
    if not shown:
        return ""
    width = max(len(a["id"]) - 4 for a in vigentes)
    by_num = {_adr_num(a["id"]): a for a in todos}
    replaced, dropped = [], []
    for n in range(1, max(shown)):
        if n in shown:
            continue
        a = by_num.get(n)
        raw = a["_estado_raw"] if a else ""
        by = re.search(r"reemplazado por (ADR-\d+)", raw, re.I)
        if by:
            replaced.append(f"{a['id']} fue reemplazado por {by.group(1)}.")
        elif not a or raw.lower().startswith("retirad"):
            dropped.append(a["id"] if a else f"ADR-{n:0{width}d}")
    parts = []
    if len(dropped) == 1:
        parts.append(f"El número {dropped[0]} no se usa: fue una propuesta que se descartó antes de aprobarse.")
    elif dropped:
        names = ", ".join(dropped[:-1]) + " y " + dropped[-1]
        parts.append(f"Los números {names} no se usan: fueron propuestas que se descartaron antes de aprobarse.")
    return " ".join(parts + replaced)


RISK_COLS = ("riesgo", "fuente", "iteraci", "probabilidad", "impacto", "respuesta", "estado")


def _risk_row(r, idx):
    """Un riesgo de la tabla como dict, o None si la fila no tiene ID."""
    def cell(k):
        i = idx[k]
        return clean(r[i]) if i is not None and len(r) > i else ""
    rid = clean(r[0])
    if not rid:
        return None
    return {"id": rid, "riesgo": cell("riesgo"), "fuente": cell("fuente"), "iteracion": cell("iteraci"),
            "probabilidad": cell("probabilidad"), "impacto": cell("impacto"),
            "respuesta": cell("respuesta"), "estado": cell("estado")}


def risks(open_only=True):
    """Filas de architecture/add/3-design-process/risks.md (regla del plugin, 2.20.0)."""
    path = os.path.join(ADD, "3-design-process", "risks.md")
    if not os.path.exists(path):
        return []
    out = []
    for hdr, rows in tables(strip_comment(read(path))):
        cols = [clean(h).lower() for h in hdr]
        if not cols or cols[0] != "id":
            continue
        idx = {k: next((i for i, h in enumerate(cols) if h.startswith(k)), None) for k in RISK_COLS}
        for r in rows:
            row = _risk_row(r, idx)
            if row and not (open_only and row["estado"].lower().startswith("cerrad")):
                out.append(row)
    return out


def blocks_all(body):
    """Párrafos y viñetas en orden, cada viñeta como un elemento."""
    out, cur = [], []
    for line in body.split("\n"):
        st = line.strip()
        if st.startswith("|"):
            cells = [clean(c) for c in split_row(st)]
            is_sep = all(re.match(r"^:?-*:?$", c) for c in cells)
            if not is_sep and cells:
                out.append(("__row__", cells))
            continue
        if not st or st.startswith("![") or NOTE_RE.match(st):
            if cur:
                out.append(clean(" ".join(cur)))
                cur = []
            continue
        if re.match(r"^[-*] ", st):
            if cur:
                out.append(clean(" ".join(cur)))
                cur = []
            out.append(clean(st[2:]))
        elif re.match(r"^\d+\. ", st):
            if cur:
                out.append(clean(" ".join(cur)))
                cur = []
            out.append(clean(st))
        else:
            cur.append(st)
    if cur:
        out.append(clean(" ".join(cur)))
    rows, first = [], True
    result = []
    for x in out:
        if isinstance(x, tuple):
            if first:  # encabezado de la tabla
                first = False
                continue
            c = x[1]
            result.append(f"{c[0]} — " + "; ".join(c[1:]) if len(c) > 1 else c[0])
        else:
            first = True
            if x:
                result.append(x)
    return result


def kanban_pending():
    rs = rounds()
    if not rs:
        return [], []
    path = os.path.join(rs[-1][1], "kanban.md")
    if not os.path.exists(path):
        return [], []
    pend, crn = [], []
    for hdr, rows in tables(strip_comment(read(path))):
        if not clean(hdr[0]).lower().startswith("driver"):
            continue
        cols = [clean(h).lower() for h in hdr]
        i_state = next((i for i, h in enumerate(cols) if h.startswith("estado")), 2)
        i_just = next((i for i, h in enumerate(cols) if h.startswith("justific")), len(cols) - 1)
        for r in rows:
            name = clean(r[0])
            state = clean(r[i_state]) if len(r) > i_state else ""
            just = clean(r[i_just]) if len(r) > i_just else ""
            if name.startswith("CRN-"):
                crn.append(name)
            if state.lower() == "parcialmente abordado":
                pend.append({"id": name, "estado": state, "falta": just})
    for hdr, rows in tables(strip_comment(read(path))):
        cols = [clean(h).lower() for h in hdr]
        if not cols or not cols[0].startswith("pendiente"):
            continue
        i_drv = next((i for i, h in enumerate(cols) if h.startswith("drivers")), None)
        i_when = next((i for i, h in enumerate(cols) if h.startswith("se atiende")), None)
        for r in rows:
            text = clean(r[0])
            if not text:
                continue
            when = clean(r[i_when]) if i_when is not None and len(r) > i_when else ""
            # Lo que el tablero ya marca como hecho no es un pendiente (regla del plugin, 2.18);
            # "Hecho …, salvo …" sí, porque todavía falta algo.
            if re.match(r"hech[oa]\b", when, re.I) and not re.search(r"\b(salvo|excepto|falta|pendiente)\b", when, re.I):
                continue
            falta = text.rstrip(".") + "."
            if i_drv is not None and len(r) > i_drv and clean(r[i_drv]):
                falta += f" Drivers: {clean(r[i_drv]).rstrip('.')}."
            if i_when is not None and len(r) > i_when and clean(r[i_when]):
                falta += f" Se atiende en: {clean(r[i_when]).rstrip('.')}."
            pend.append({"id": text.split(":", 1)[0].strip(), "estado": "Pendiente del diseño", "falta": falta})
    return pend, crn


# ------------------------------------------------------------------ armado
def load(path):
    return json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}


def merge_control(prev, notes):
    control = list(prev.get("control", []))
    new = notes.get("control_nueva")
    if new and new[0] not in [r[0] for r in control]:
        control.append(new)
    return control


DOCUMENT_JSON = "document.json"


def build_document(notes_path):
    out_path = os.path.join(SRC, DOCUMENT_JSON)
    prev = load(out_path)
    notes = load(notes_path)
    bc, rq = business_case(), requirements()
    rs = rounds()
    primarios = step1(rs[-1][1])[1] if rs else []
    pend, crn_kanban = kanban_pending()
    doc = {"portada": prev.get("portada", "cover.png"), "control": merge_control(prev, notes)}
    for k in ("introduccion",):
        if k in notes or k in prev:
            doc[k] = notes.get(k, prev.get(k))
    doc["contexto"] = {"situacion": bc["contexto"], "objetivo": bc["objetivos"]}
    if support_scale():
        doc["escala_respaldo"] = support_scale()
    if bc["diagrama"]:
        doc["contexto"]["diagrama"] = bc["diagrama"]
    drivers = {"funcionalidades": [f"{u['id']} {u['nombre']}: {u['descripcion']}" + (" (primario)" if u["id"] in primarios else "")
                                   for u in rq["casos_uso"]]}
    if rq["diagrama_casos_uso"]:
        drivers["diagrama_casos_uso"] = rq["diagrama_casos_uso"]
    drivers["restricciones"] = [f"{i}: {t}" for i, t in rq["restricciones"]]
    drivers["supuestos"] = [f"{i}: {t} Impacto si es falso: {imp} Estado: {est}." .replace("..", ".")
                            for i, t, imp, est in rq["supuestos"]]
    drivers["escenarios"] = rq["escenarios"]
    if rq.get("escenarios_nota"):
        drivers["escenarios_nota"] = rq["escenarios_nota"]
    pre = [f"{i}: {t}" for i, t in rq["preocupaciones"]]
    known = {p.split(":")[0] for p in pre}
    pre += [c for c in crn_kanban if c.split(" ")[0] not in known]
    drivers["preocupaciones"] = pre
    doc["drivers"] = drivers
    for k in ("decisiones", "vistas"):
        if k in notes or k in prev:
            doc[k] = notes.get(k, prev.get(k))
    # Regla del plugin (2.20.0): el documento lleva la lista de ADR vigentes; los ADR completos se quedan
    # en adr/ (2.20.1). El stack pasa a «Herramientas y tecnologías».
    todos = adrs()
    vigentes = [a for a in todos if re.match(r"(aprobado|heredado)", a["_estado_raw"], re.I)]
    if vigentes:
        doc["lista_adr"] = adr_index(vigentes)
        gap = adr_gap_note(vigentes, todos)
        if gap:
            doc["lista_adr_nota"] = gap
    dec = doc.get("decisiones") or {}
    tools = notes.get("herramientas", prev.get("herramientas"))
    if tools is None and dec.get("stack"):
        tools = dec["stack"]
    if isinstance(dec, dict) and "stack" in dec:
        doc["decisiones"] = {k: v for k, v in dec.items() if k != "stack"}
    if tools:
        doc["herramientas"] = tools
    for k in ("tacticas", "trazabilidad", "validacion"):
        if k in notes or k in prev:
            doc[k] = notes.get(k, prev.get(k))
    rk = risks()
    if rk:
        doc["riesgos"] = rk
    doc["pendientes"] = {"drivers": pend}
    # Modelo de datos para el código (regla del plugin, 2.18): la pestaña en inglés, en un anexo.
    en = os.path.join(ADD, "3-design-process", "views", "images", "data-model.en.png")
    if os.path.exists(en):
        doc["anexo_modelo_codigo"] = os.path.relpath(en, SRC).replace(os.sep, "/")
    return out_path, doc


def build_record(notes_path):
    out_path = os.path.join(SRC, "record.json")
    prev = load(out_path)
    notes = load(notes_path)
    document = load(os.path.join(SRC, DOCUMENT_JSON))
    bc, rq = business_case(), requirements()
    rec = {"portada": prev.get("portada", "record-cover.png"),
           "control": document.get("control") or merge_control(prev, notes)}
    rs = rounds()
    n_closed = sum(len(closed_iterations(d)) for _, d in rs)
    version = rec["control"][-1][0] if rec["control"] else "?"
    rec["introduccion"] = notes.get("introduccion") or (
        f"Registro de diseño del {bc['system']} con ADD 3.0 (Cervantes y Kazman, 2024): "
        f"{len(rs)} ronda{'s' if len(rs) != 1 else ''} y {n_closed} iteraci{'ones cerradas' if n_closed != 1 else 'ón cerrada'}. "
        f"El diseño vigente está en el documento de arquitectura v{version}.")
    cn = {k: bc[k] for k in ("contexto", "objetivos", "actores", "sistemas_externos")}
    if support_scale():
        cn["escala_respaldo"] = support_scale()
    if bc["diagrama"]:
        cn["diagrama"] = bc["diagrama"]
    rec["caso_negocio"] = cn
    req = {}
    if rq["diagrama_casos_uso"]:
        req["diagrama_casos_uso"] = rq["diagrama_casos_uso"]
    req["casos_uso"] = rq["casos_uso"]
    req["escenarios"] = [{"id": e["id"], "atributo": f"{e['atributo']} › {e['refinamiento']}",
                          "escenario": f"{e['texto']} Prioridad: {e['prioridad']}." if e["prioridad"] else e["texto"],
                          "caso_uso": e["caso_uso"]} for e in rq["tabla_escenarios"]]
    req["restricciones"] = rq["restricciones"]
    req["preocupaciones"] = rq["preocupaciones"]
    req["supuestos"] = rq["supuestos"]
    # Los elementos retirados se conservan del registro anterior, con su marca "(retirado …)"
    old = prev.get("requisitos", {})
    for key in ("casos_uso", "escenarios", "restricciones", "preocupaciones", "supuestos"):
        current = {(e["id"] if isinstance(e, dict) else e[0]) for e in req.get(key, [])}
        for e in old.get(key, []):
            eid = e["id"] if isinstance(e, dict) else e[0]
            if eid not in current and "(retirado" in json.dumps(e, ensure_ascii=False):
                req[key].append(e)
    rec["requisitos"] = req
    prev_rounds = {r.get("numero"): r for r in prev.get("rondas", [])}
    rec["rondas"] = []
    for num, d in rs:
        p1, _ = step1(d)
        rnd = {"numero": num,
               "titulo": prev_rounds.get(num, {}).get("titulo") or ("Diseño inicial" if num == 1 else f"Ronda {num}")}
        if num > 1 and prev_rounds.get(num, {}).get("motivo"):
            rnd["motivo"] = prev_rounds[num]["motivo"]
        if p1:
            rnd["paso1"] = p1
        rnd["iteraciones"] = [iteration(p) for p in closed_iterations(d)]
        rec["rondas"].append(rnd)
    once_per_view(rec["rondas"])
    # El registro va hasta el paso 7 de cada iteración, como el caso del libro: sin sección de evolución
    # ni anexo de ADR (regla del plugin, 2.20.1). Los ADR se quedan en adr/.
    if "referencias" in notes or "referencias" in prev:
        rec["referencias"] = notes.get("referencias", prev.get("referencias"))
    return out_path, rec


def _verify_adrs(listed):
    """Cada ADR vigente (aprobado o heredado) en la lista de ADR del documento de arquitectura."""
    return [f"{a['id']} ({a['estado']}) no está en la lista de ADR del documento" for a in adrs()
            if re.match(r"(aprobado|heredado)", a["_estado_raw"].lower()) and a["id"] not in listed]


def _verify_rest(shown, in_doc):
    """Cada riesgo abierto y cada pendiente del tablero en el documento."""
    errors = [f"{r['id']} está abierto en risks.md y no aparece en el documento" for r in risks() if r["id"] not in shown]
    pend, _ = kanban_pending()
    errors += [f"el pendiente «{d['id']}» del tablero no está en el documento" for d in pend if d["id"] not in in_doc]
    return errors


def verify():
    """Comprueba que los dos documentos no pierden nada (regla del plugin, 2.20.0): cada ADR vigente en
    la lista del documento, cada riesgo abierto
    en «Riesgos y pendientes» y cada pendiente del tablero en el documento."""
    doc = load(os.path.join(SRC, DOCUMENT_JSON))
    listed = {r[0] for r in doc.get("lista_adr", [])}
    shown = {r["id"] for r in doc.get("riesgos", [])}
    in_doc = [d["id"] for d in (doc.get("pendientes") or {}).get("drivers", [])]
    errors = _verify_adrs(listed) + _verify_rest(shown, in_doc)
    for e in errors:
        print("ERROR " + e)
    if not errors:
        print(f"OK lista de ADR ({len(listed)}), "
              f"riesgos abiertos ({len(shown)}) y pendientes ({len(in_doc)}) completos")
    return 1 if errors else 0


IMAGE_KEYS = ("portada", "imagen", "diagrama", "logo")


def figure_notes():
    """{ruta real del PNG: nota}, desde la línea «*Nota.* …» que va debajo de la imagen en un .md
    (se permite una línea en blanco entre las dos)."""
    out = {}
    for root, _, files in os.walk(ADD):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            md = os.path.join(root, fn)
            with open(md, encoding="utf-8") as f:
                lines = f.read().splitlines()
            for i, line in enumerate(lines):
                for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)\)", line):
                    j = i + 1
                    if j < len(lines) and not lines[j].strip():
                        j += 1
                    nm = NOTE_RE.match(lines[j]) if j < len(lines) else None
                    if nm:
                        out[os.path.realpath(os.path.join(root, m.group(1)))] = clean(nm.group(1).rstrip())
    return out


def _natural(path):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", path)]


def note_for(real, notes):
    """La nota de esa imagen; si la imagen es la vista vigente (views/images/x.png), la de la última
    iteración que muestra x.png."""
    if real in notes:
        return notes[real]
    same = [p for p in notes if os.path.basename(p) == os.path.basename(real)]
    return notes[max(same, key=_natural)] if same else None


def figures(data):
    """Datos de cada figura del Word: su «Nota.» (desde la 2.20.0 no hay páginas horizontales)."""
    notes, found = figure_notes(), set()

    def walk(node, key=""):
        if isinstance(node, dict):
            for k, v in node.items():
                walk(v, k)
        elif isinstance(node, list):
            for v in node:
                walk(v, key)
        elif isinstance(node, str) and node.strip().endswith(".png") and not key.startswith(("portada", "logo")):
            found.add(node.strip())
    walk(data)
    out = {}
    for img in sorted(found):
        real = os.path.realpath(os.path.join(SRC, img))
        meta = {}
        nota = note_for(real, notes)
        if nota:
            meta["nota"] = nota
        if meta:
            out[img] = meta
    return out


def scrub(node, key=""):
    """Último paso antes de escribir el JSON: ningún texto del Word lleva rutas (regla del plugin, 2.17).
    Las claves de imágenes se respetan: son rutas que el generador necesita."""
    if isinstance(node, dict):
        return {k: (v if k.startswith(IMAGE_KEYS) else scrub(v, k)) for k, v in node.items()}
    if isinstance(node, list):
        return [scrub(v, key) for v in node]
    if isinstance(node, str) and not key.startswith(IMAGE_KEYS):
        if re.search(r"\.(?:png|svg|jpe?g)$", node.strip()):
            return node  # una imagen dentro de una lista ([{imagen, titulo}] o similar)
        return strip_paths(node)
    return node


def main():
    args = sys.argv[1:]
    if args and args[0] == "verificar":
        return verify()
    if not args or args[0] not in ("document", "record"):
        print(__doc__)
        return 2
    kind = args[0]
    notes = os.path.join(SRC, f"{kind}-notes.json")
    if "--notes" in args:
        notes = project_path(args[args.index("--notes") + 1])
    if not os.path.isdir(ADD):
        print("Ejecutar desde la raíz del proyecto (no se encontró architecture/add/).")
        return 1
    path, data = (build_document if kind == "document" else build_record)(notes)
    data = scrub(data)
    data["figuras"] = figures(data)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Listo: {path} ({os.path.getsize(path) // 1024} KB). Redacción tomada "
          f"{'de las notas' if os.path.exists(notes) else 'del JSON anterior'}.")
    for row in data.get("control", []):
        words = len(str(row[-1]).split())
        if words > CONTROL_WORDS:
            print(f"AVISO: el comentario de la versión {row[0]} en el control tiene {words} palabras; "
                  f"dejarlo en una línea de hasta {CONTROL_WORDS} (regla del plugin).")
    for d in sorted(PATH_WARNINGS):
        print(f"AVISO: el texto para el Word nombra «{d}»; reescribir esa frase sin la ruta (regla del plugin).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
