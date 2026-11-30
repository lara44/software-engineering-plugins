#!/usr/bin/env python3
"""Convierte una sola vez las fuentes del proyecto a texto, para no repetir el trabajo
en cada sesión.

Uso:  python3 extract_sources.py [carpeta del proyecto]   (por defecto, la actual; debe estar dentro de la actual)

- Lee sources/ (sin tocarla) y escribe en .source-text/:
    <ruta de la fuente>.md   texto de cada docx, xlsx y pdf
    manifest.json            huella de cada fuente, para saber si cambió
    index.md                 una fila por fuente: tipo, dónde leerla, contenido, temas
- Solo reconvierte las fuentes nuevas o cambiadas; quita las de fuentes borradas.
- md, txt, csv y json se leen en su original (no se copian). Imágenes, diagramas y pdf
  escaneados quedan marcados para abrir el original.
- La columna "Temas" del índice la completa el asistente; el script conserva lo escrito
  para las fuentes que no cambiaron y marca "[pendiente]" en las nuevas o cambiadas.
- Solo usa la biblioteca estándar de Python (y pdftotext para los pdf, si está).
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.etree.ElementTree as ET

OUT = ".source-text"
SKIP_NAMES = {".DS_Store", "Thumbs.db", "questions.md"}
TEXT_EXT = {".md", ".txt", ".csv", ".json"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".tif", ".tiff"}
DIAGRAM_EXT = {".drawio", ".vsdx", ".puml"}
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
PENDING = "[pendiente]"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def cell(text):
    return " ".join(str(text).split()).replace("|", "\\|")


def md_table(rows):
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    used = [i for i in range(width) if any(r[i].strip() for r in rows)]
    rows = [[cell(r[i]) for i in used] for r in rows]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(used)]
    out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(out)


# ---------- docx ----------
def docx_text(path):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    body = root.find(W + "body")
    parts, headings = [], []

    def para_text(p):
        return "".join(t.text or "" for t in p.iter(W + "t")).strip()

    for el in body:
        if el.tag == W + "p":
            text = para_text(el)
            if not text:
                continue
            style = el.find(f"{W}pPr/{W}pStyle")
            name = style.get(W + "val", "") if style is not None else ""
            m = re.search(r"(?:heading|ttulo|titulo|título)\s*(\d)", name, re.I)
            if m:
                level = min(int(m.group(1)), 5)
                parts.append("#" * (level + 1) + " " + text)
                headings.append(text)
            else:
                parts.append(text)
        elif el.tag == W + "tbl":
            rows = []
            for tr in el.iter(W + "tr"):
                rows.append([" ".join(para_text(p) for p in tc.iter(W + "p")).strip()
                             for tc in tr.findall(W + "tc")])
            table = md_table(rows)
            if table:
                parts.append(table)
    content = "; ".join(headings[:8]) + (" …" if len(headings) > 8 else "")
    return "\n\n".join(parts), content or "sin títulos"


# ---------- xlsx ----------
def col_index(ref):
    letters = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + ord(ch) - 64
    return n - 1


def xlsx_text(path):
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        shared = []
        if "xl/sharedStrings.xml" in names:
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(S + "si"):
                shared.append("".join(t.text or "" for t in si.iter(S + "t")))
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        targets = {r.get("Id"): r.get("Target") for r in rels}
        parts, summary = [], []
        for sheet in wb.iter(S + "sheet"):
            name = sheet.get("name")
            target = targets.get(sheet.get(R + "id"), "")
            target = target.lstrip("/")
            target = target if target.startswith("xl/") else "xl/" + target
            if target not in names:
                continue
            ws = ET.fromstring(z.read(target))
            rows = []
            for row in ws.iter(S + "row"):
                values = {}
                for c in row.findall(S + "c"):
                    v = c.find(S + "v")
                    t = c.get("t")
                    if t == "inlineStr":
                        text = "".join(x.text or "" for x in c.iter(S + "t"))
                    elif v is None:
                        continue
                    elif t == "s":
                        text = shared[int(v.text)]
                    else:
                        text = v.text or ""
                    values[col_index(c.get("r"))] = text
                if values:
                    line = [""] * (max(values) + 1)
                    for i, text in values.items():
                        line[i] = text
                    rows.append(line)
            table = md_table(rows)
            filled = sum(1 for r in rows if any(x.strip() for x in r))
            parts.append(f"## Hoja: {name}\n\n{table or '(vacía)'}")
            summary.append(f"{name} ({filled} filas)")
    return "\n\n".join(parts), "hojas: " + "; ".join(summary)


# ---------- pdf ----------
def pdf_text(path):
    if not shutil.which("pdftotext"):
        return None, "pdf: falta pdftotext, abrir el original"
    res = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True)
    text = res.stdout
    pages = text.count("\f") + 1 if text else 0
    if len(text.strip()) < 40 * max(pages, 1):
        return None, f"pdf escaneado o sin texto ({pages} páginas): abrir el original"
    return text.replace("\f", "\n\n---\n\n"), f"{pages} páginas"


def md_headings(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            hs = [l.strip("# \n") for l in f if re.match(r"^#{1,3} ", l)]
    except OSError:
        return ""
    return "; ".join(hs[:8]) + (" …" if len(hs) > 8 else "")


def classify(rel):
    ext = os.path.splitext(rel)[1].lower()
    if ext == ".docx":
        return "docx"
    if ext == ".xlsx":
        return "xlsx"
    if ext == ".pdf":
        return "pdf"
    if ext in TEXT_EXT:
        return "texto"
    if ext in IMAGE_EXT:
        return "imagen"
    if ext in DIAGRAM_EXT:
        return "diagrama"
    return "otro"


def read_index_topics(index_path):
    topics = {}
    if not os.path.exists(index_path):
        return topics
    with open(index_path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^\| `(.+?)` \|.*\| (.*?) \|\s*$", line)
            if m:
                topics[m.group(1)] = m.group(2)
    return topics


def within(base, *parts):
    """Ruta real de base/parts si queda dentro de base; si se sale (.., enlaces), None."""
    real = os.path.realpath(os.path.join(base, *parts))
    if real == base or real.startswith(base + os.sep):
        return real
    return None


def main():
    # El proyecto es la carpeta actual o una carpeta dentro de ella: el script nunca
    # lee, escribe ni borra fuera de ahí, aunque el argumento o el manifiesto lo pidan.
    cwd = os.path.realpath(os.getcwd())
    project = within(cwd, sys.argv[1]) if len(sys.argv) > 1 else cwd
    if project is None:
        print("La carpeta del proyecto debe estar dentro de la carpeta actual.")
        return 1
    src = within(project, "sources")
    out = within(project, OUT)
    if src is None or out is None or not os.path.isdir(src):
        print("No hay carpeta sources/ en el proyecto.")
        return 1
    os.makedirs(out, exist_ok=True)
    manifest_path = os.path.join(out, "manifest.json")
    index_path = os.path.join(out, "index.md")
    old = {}
    if os.path.exists(manifest_path):
        with open(manifest_path, encoding="utf-8") as f:
            old = json.load(f)
    topics = read_index_topics(index_path)

    found = []
    for dirpath, dirnames, filenames in os.walk(src):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith((".", "__MACOSX")))
        for name in sorted(filenames):
            if name in SKIP_NAMES or name.startswith((".", "~$")):
                continue
            found.append(os.path.relpath(os.path.join(dirpath, name), src).replace(os.sep, "/"))

    new_manifest, counts, pending = {}, {"nuevas": 0, "cambiadas": 0, "sin cambio": 0, "quitadas": 0}, []
    for rel in found:
        path = within(src, rel)
        if path is None:  # un enlace que apunta fuera de sources/
            print(f"Omitida (apunta fuera de sources/): {rel}")
            continue
        digest = sha256(path)
        kind = classify(rel)
        prev = old.get(rel)
        if prev and prev.get("sha256") == digest:
            new_manifest[rel] = prev
            counts["sin cambio"] += 1
            if topics.get(rel, PENDING) == PENDING:
                pending.append(rel)
            continue
        counts["cambiadas" if prev else "nuevas"] += 1
        entry = {"sha256": digest, "kind": kind, "text": None, "content": ""}
        try:
            if kind in ("docx", "xlsx", "pdf"):
                text, content = {"docx": docx_text, "xlsx": xlsx_text, "pdf": pdf_text}[kind](path)
                entry["content"] = content
                if text:
                    target = within(out, rel + ".md")
                    if target is None:
                        raise ValueError("ruta fuera de .source-text/")
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    with open(target, "w", encoding="utf-8") as f:
                        f.write(f"<!-- Texto de sources/{rel}. Generado por extract_sources.py; no editar. -->\n\n{text}\n")
                    entry["text"] = f"{OUT}/{rel}.md"
            elif kind == "texto":
                entry["text"] = f"sources/{rel}"
                entry["content"] = md_headings(path) if rel.lower().endswith(".md") else "leer el original"
            else:
                entry["content"] = f"{kind}: abrir el original"
        except Exception as exc:  # una fuente dañada no detiene a las demás
            entry["content"] = f"no se pudo convertir ({exc.__class__.__name__}): abrir el original"
        new_manifest[rel] = entry
        topics[rel] = PENDING
        pending.append(rel)

    for rel, prev in old.items():
        if rel not in new_manifest:
            counts["quitadas"] += 1
            if prev.get("text", "") and prev["text"].startswith(OUT + "/"):
                stale = within(out, prev["text"][len(OUT) + 1:])
                if stale and os.path.isfile(stale):
                    os.remove(stale)

    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(new_manifest, f, ensure_ascii=False, indent=1)

    lines = [
        "# Índice de fuentes",
        "",
        "Generado por `extract_sources.py`. Las columnas Fuente a Contenido las escribe el script;",
        "la columna Temas la completa el asistente (qué trae y de qué secciones del proceso habla).",
        "Un texto de más de 50 KB no se lee entero: se busca en él y se lee solo el rango que hace falta.",
        "",
        "| Fuente | Tipo | Leer en | KB | Contenido | Temas |",
        "|---|---|---|---|---|---|",
    ]
    for rel in sorted(new_manifest):
        e = new_manifest[rel]
        where = f"`{e['text']}`" if e.get("text") else "original"
        target = within(project, e["text"]) if e.get("text") else within(src, rel)
        kb = round(os.path.getsize(target) / 1024) if target and os.path.isfile(target) else 0
        lines.append(f"| `{rel}` | {e['kind']} | {where} | {kb} | {cell(e.get('content', ''))} | {topics.get(rel, PENDING)} |")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Fuentes: {len(new_manifest)} · nuevas {counts['nuevas']} · cambiadas {counts['cambiadas']} · "
          f"sin cambio {counts['sin cambio']} · quitadas {counts['quitadas']}")
    if pending:
        print("Temas por completar en .source-text/index.md: " + ", ".join(pending))
    return 0


if __name__ == "__main__":
    sys.exit(main())
