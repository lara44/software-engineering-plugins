#!/usr/bin/env python3
"""Revisa la consistencia del proceso ADD en los archivos del proyecto (regla del plugin).

No decide nada del diseño: solo avisa.

Uso, desde la raíz del proyecto:
    python3 check_add.py estado    # status.md frente a los encabezados de it-N.md + IDs citados
    python3 check_add.py paso2     # + drivers asignados a la iteración en curso que faltan en su paso 2
    python3 check_add.py cierre    # + tabla del paso 7 frente al tablero, decisiones sin driver, ADR citados
    python3 check_add.py paso4 --foto   # antes de la revisión de diseño: guarda las decisiones del paso 4
    python3 check_add.py paso4          # después: no se perdió ninguna; fuente citada; algo que un ADR
                                        # anterior descartó; citas del libro; supuestos con su pregunta
    python3 check_add.py paso5 --foto   # igual para los pasos 5 y 6
    python3 check_add.py paso5          # + responsabilidad o formato en dos elementos; relación sin forma
                                        # de comunicación
    python3 check_add.py git      # cambios sin confirmar en la carpeta de la iteración en curso (o de
                                  # la ronda, en el paso 1); los de drafts/ aparte. Solo lee git status
Opciones: --root architecture/add (por defecto); --it N (solo para el banco de pruebas: revisa
otra iteración en modo de solo lectura, sin foto).

Salida: una línea por aviso, "ERROR …" (hay que corregirlo) o "REVISAR …" (el plugin decide si
se corrige o se explica al arquitecto). Sin avisos imprime "OK". Código de salida 1 si hay ERROR.
"""
import argparse
import difflib
import hashlib
import html
import xml.etree.ElementTree as ET
import json
import os
import unicodedata
import re
import sys
from pathlib import Path

ID = r"(?:UC|QA|CON|CRN)-\d+"
ID_RE = re.compile(r"\b(" + ID + r")\b")
AS_RE = re.compile(r"\b(AS-\d+)\b")
ADR_RE = re.compile(r"\b(ADR-\d{3})\b")
ADR_RANGE_RE = re.compile(r"\bADR-(\d{3}) a ADR-(\d{3})\b")
STATES = {
    "no abordado": "No abordado",
    "parcialmente abordado": "Parcialmente abordado",
    "completamente abordado": "Completamente abordado",
    "descartado": "Descartado",
}

avisos = []


def error(msg):
    avisos.append("ERROR " + msg)


def revisar(msg):
    avisos.append("REVISAR " + msg)


BASE = os.path.realpath(os.getcwd())  # el script solo lee dentro de la carpeta actual


def inside(path):
    """Ruta real si queda dentro de la carpeta actual; si se sale (.., enlaces), None."""
    real = os.path.realpath(str(path))
    if real == BASE or real.startswith(BASE + os.sep):
        return real
    return None


def read(path):
    real = inside(path)
    if real is None:
        error("%s está fuera de la carpeta del proyecto; no se lee" % path)
        return ""
    try:
        with open(real, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def section(text, title_re):
    """Texto de la sección ## cuyo título cumple title_re, hasta la siguiente ## ."""
    m = re.search(r"^##\s+" + title_re + r".*$", text, re.M | re.I)
    if not m:
        return ""
    rest = text[m.end():]
    n = re.search(r"^##\s", rest, re.M)
    return rest[: n.start()] if n else rest


def table_rows(text):
    """Filas de las tablas markdown del texto (sin encabezado ni separador)."""
    rows = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        s = line.strip()
        if not s.startswith("|") or re.match(r"^\|[\s:|-]+\|$", s):
            continue
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if re.match(r"^\|[\s:|-]+\|$", nxt):
            continue  # encabezado
        rows.append([c.strip() for c in s.strip("|").split("|")])
    return rows


def named_table(text, first_col_re):
    """Filas de las tablas cuyo encabezado empieza con una columna que cumple first_col_re."""
    rows, take = [], False
    lines = text.splitlines()
    for i, line in enumerate(lines):
        s = line.strip()
        if not s.startswith("|"):
            take = False
            continue
        if re.match(r"^\|[\s:|-]+\|$", s):
            continue
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        cells = [c.strip() for c in s.strip("|").split("|")]
        if re.match(r"^\|[\s:|-]+\|$", nxt):  # encabezado
            take = bool(re.match(first_col_re, cells[0], re.I))
            continue
        if take:
            rows.append(cells)
    return rows


def header(text):
    m = re.search(r"<!--\s*estado(.*?)-->", text, re.S)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip()
    return data


def iterations_named(text):
    """Números de iteración que nombra un texto ("iteración 2", "iteraciones 3 a 6", "2 y 4")."""
    found = set()
    for m in re.finditer(r"iteraci[oó]n(?:es)?\s+((?:\d+(?:\s*(?:,|y|a)\s*)?)+)", text, re.I):
        nums = [int(n) for n in re.findall(r"\d+", m.group(1))]
        if re.search(r"\d+\s*a\s*\d+", m.group(1)) and len(nums) >= 2:
            found.update(range(nums[0], nums[-1] + 1))
        else:
            found.update(nums)
    return found


def strip_parens(text):
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r"\([^()]*\)", "", text)
    return text


def adr_ids(text):
    ids = set(ADR_RE.findall(text))
    for a, b in ADR_RANGE_RE.findall(text):
        ids.update("ADR-%03d" % n for n in range(int(a), int(b) + 1))
    return ids


def git_pending(target):
    """Archivos sin confirmar en la carpeta (modificados, nuevos o borrados). Solo lee git status."""
    import subprocess
    # Solo una carpeta dentro del proyecto, pasada como ruta relativa (regla del plugin).
    rel = os.path.relpath(os.path.realpath(str(target)), BASE)
    if rel == os.pardir or rel.startswith(os.pardir + os.sep) or os.path.isabs(rel):
        print("REVISAR %s está fuera del proyecto; no se revisa git" % target)
        return
    try:
        out = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "--", "./" + rel],
                             capture_output=True, text=True, timeout=30, check=False)
    except (OSError, subprocess.SubprocessError):
        print("REVISAR no pude ejecutar git; el proyecto no se está guardando en git")
        return
    if out.returncode != 0:
        print("REVISAR el proyecto no está en un repositorio de git; no hay commit que proponer")
        return
    files = [ln[3:] for ln in out.stdout.splitlines() if ln.strip()]
    drafts = [f for f in files if "/drafts/" in f or f.startswith("drafts/")]
    rest = len(files) - len(drafts)
    if not files:
        print("OK %s no tiene cambios sin confirmar" % target)
        return
    extra = ""
    if drafts:
        extra = " (y %d borrador%s en drafts/)" % (len(drafts), "" if len(drafts) == 1 else "es")
    print("REVISAR %s tiene %d cambio%s sin confirmar en git%s" % (target, rest, "" if rest == 1 else "s", extra))
    for f in files[:15]:
        print("  - " + f)


def open_questions():
    """Regla del plugin (2.20.0): las preguntas abiertas se cuentan en sources/questions.md, no a ojo."""
    text = read(Path("sources") / "questions.md")
    if not text:
        print("OK no existe sources/questions.md")
        return
    items, inside = [], False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("## "):
            inside = s[3:].strip() == "Abiertas"
        elif inside and s.startswith("### PA-"):
            items.append("sin interesado")
        elif inside and items and s.startswith("- Para:"):
            items[-1] = s[len("- Para:"):].strip() or "sin interesado"
    para = {}
    for who in items:
        para[who] = para.get(who, 0) + 1
    detail = ", ".join("para %s: %d" % (k, v) for k, v in para.items())
    print("Preguntas abiertas: %d%s" % (len(items), " (%s)" % detail if detail else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("modo", choices=["estado", "paso2", "cierre", "paso4", "paso5", "ventana", "git", "preguntas", "textos"])
    ap.add_argument("--root", default="architecture/add")
    ap.add_argument("--it", type=int, help=argparse.SUPPRESS)  # solo banco de pruebas; solo lectura
    ap.add_argument("--foto", action="store_true", help="paso4/paso5/ventana: guardar la foto antes de cambiar")
    ap.add_argument("--fotos", action="store_true", help="ventana: qué fotos de diagramas se pueden reemplazar por la vista vigente")
    args = ap.parse_args()
    if args.modo == "preguntas":
        open_questions()
        return 0
    root = Path(args.root)
    if inside(root) is None:
        print("ERROR --root debe estar dentro de la carpeta actual (correr desde la raíz del proyecto)")
        return 1
    if not root.is_dir():
        print("ERROR no existe %s (correr desde la raíz del proyecto)" % root)
        return 1

    if args.modo == "textos":
        clean_texts(root)
        return finish()

    status = read(root / "status.md")
    requirements = read(root / "2-requirements" / "requirements.md")
    m = re.search(r"^Ronda:\s*(\d+)", status, re.M)
    rnd = int(m.group(1)) if m else 1
    round_dir = root / "3-design-process" / ("round-%d" % rnd)
    step1 = read(round_dir / "step-1.md")
    kanban = read(round_dir / "kanban.md")
    adr_dir = root / "3-design-process" / "adr"
    existing_adrs = {p.stem for p in adr_dir.glob("ADR-*.md")}

    # Drivers conocidos: definidos en requirements.md (primera celda o encabezado) o en el tablero.
    known = set()
    for line in requirements.splitlines():
        m = re.match(r"^\s*(?:\|\s*|#+\s*)\**(" + ID + r"|AS-\d+)\b", line)
        if m:
            known.add(m.group(1))
    board = {}  # ID -> (estado, iteración, justificación)
    for row in table_rows(kanban.split("\n## ")[0]):
        m = ID_RE.match(row[0]) if row else None
        if m and len(row) >= 3:
            st = STATES.get(row[2].lower().strip("* "), row[2])
            board[m.group(1)] = (st, row[3] if len(row) > 3 else "", row[4] if len(row) > 4 else "")
    known.update(board)

    # Iteraciones de la ronda.
    its = {}
    for p in sorted(round_dir.glob("it-*/it-*.md")):
        m = re.match(r"it-(\d+)$", p.stem)
        if m:
            text = read(p)
            its[int(m.group(1))] = (p, text, header(text))
    abiertas = [n for n, (_, _, h) in its.items() if h.get("status", "").lower() == "abierta"]
    cerradas = [n for n, (_, _, h) in its.items() if h.get("status", "").lower() == "cerrada"]

    # 1. status.md frente a los encabezados.
    m = re.search(r"^Iteración en curso:\s*(\S+)", status, re.M)
    en_curso = int(m.group(1)) if m and m.group(1).isdigit() else None
    if m and en_curso is None and abiertas:
        error("status.md dice que no hay iteración en curso, pero it-%d.md está abierta" % abiertas[0])
    if en_curso is not None:
        if en_curso not in its:
            error("status.md dice iteración en curso %d y no existe it-%d/it-%d.md" % (en_curso, en_curso, en_curso))
        elif its[en_curso][2].get("status", "").lower() != "abierta":
            error("status.md dice iteración en curso %d y su encabezado dice status: %s"
                  % (en_curso, its[en_curso][2].get("status", "(vacío)")))
        else:
            m = re.search(r"^Paso en curso:\s*(\d+)", status, re.M)
            step = its[en_curso][2].get("step", "")
            if m and step and m.group(1) != step:
                error("status.md dice paso %s y el encabezado de it-%d.md dice step: %s" % (m.group(1), en_curso, step))
    m = re.search(r"^Iteraciones cerradas:\s*(\d+)", status, re.M)
    if m and int(m.group(1)) != len(cerradas):
        error("status.md dice %s iteraciones cerradas y hay %d con status: cerrada" % (m.group(1), len(cerradas)))
    if len(abiertas) > 1:
        error("hay más de una iteración abierta: %s" % ", ".join("it-%d" % n for n in abiertas))

    # Git (regla del plugin, 2.19.0): el plugin nunca hace commit; avisa al empezar y al cerrar cada paso.
    if args.modo == "git":
        target = its[abiertas[0]][0].parent if abiertas else round_dir
        git_pending(target)
        return 0

    # Ventana de corrección (regla del plugin, 2.17.1): solo la última iteración cerrada de la ronda,
    # mientras no se abra la siguiente; un script compara antes y después.
    if args.modo == "ventana":
        return window(args, its, abiertas, cerradas, adr_dir, existing_adrs, root)

    # 2. IDs citados que no existen (paso 1, tablero e iteración en curso).
    current = its.get(en_curso)
    scope = {"step-1.md": step1, "kanban.md": kanban}
    if current:
        scope[current[0].name] = current[1]
    for name, text in scope.items():
        text = re.sub(r"\b[Aa]ntes(?: era)?\s+" + ID, "", text)  # IDs anteriores a un cambio
        for i in sorted(set(ID_RE.findall(text)) | set(AS_RE.findall(text))):
            if i not in known:
                error("%s cita %s, que no está en requirements.md ni en el tablero" % (name, i))
        if name in ("step-1.md", "kanban.md"):  # los de la iteración en curso se revisan al cierre
            for a in sorted(adr_ids(text) - existing_adrs):
                error("%s cita %s y no existe adr/%s.md" % (name, a, a))

    # 2b. Historia dentro de los archivos del diseño: va en la bitácora (regla del plugin, 2.17).
    files = [("step-1.md", step1)] + [(its[k][0].name, its[k][1]) for k in sorted(its)]
    for name, text in files:
        found = history(text)
        if found:
            revisar("%s tiene historia que va en la bitácora (log.md), no en el diseño: «%s»%s"
                    % (name, found[0][:80], " y %d más" % (len(found) - 1) if len(found) > 1 else ""))

    if args.modo == "estado":
        return finish()
    if args.modo in ("paso4", "paso5"):
        if args.it is not None and args.foto:
            error("--foto no se usa con --it: --it es de solo lectura")
            return finish()
        n = args.it if args.it is not None else en_curso
        if n not in its:
            error("no hay iteración %s para revisar" % (n if n is not None else "en curso"))
            return finish()
        path, text, _ = its[n]
        snap = Path(path).parent / (".review-%s.json" % args.modo)
        if args.foto:
            if inside(snap) is None:
                error("la foto quedaría fuera de la carpeta del proyecto")
                return finish()
            snap.write_text(json.dumps(snapshot(args.modo, text), ensure_ascii=False, indent=1), encoding="utf-8")
            print("OK foto guardada: %s" % snap)
            return 0
        if args.it is None:  # flujo normal: se compara con la foto y se consume
            if snap.is_file() and inside(snap):
                before = json.loads(snap.read_text(encoding="utf-8"))
                now = snapshot(args.modo, text)
                for k in before:
                    for item in before[k]:
                        if item not in now.get(k, []):
                            error("después de la revisión falta %s «%s»; nunca se borra: se marca pendiente de decisión"
                                  % (k, item[:70]))
                snap.unlink()
            else:
                revisar("no hay foto previa (%s --foto): no se puede comprobar que la revisión no borró filas"
                        % args.modo)
        for i in sorted(set(ID_RE.findall(text)) | set(AS_RE.findall(text))):
            if i not in known:
                error("%s cita %s, que no está en requirements.md ni en el tablero" % (path.name, i))
        if args.modo == "paso4":
            check_paso4(n, text, adr_dir, existing_adrs)
        else:
            check_paso5(n, text)
        cited = "\n".join([text] + [read(adr_dir / ("%s.md" % a)) for a in sorted(adr_ids(text) & existing_adrs)])
        check_citations(path.name, cited)
        check_assumptions(path.name, text)
        return finish()
    if not current:
        error("no hay iteración en curso para revisar (status.md e it-N.md)")
        return finish()
    n, (path, text, _) = en_curso, current
    # Iteración de entendimiento de un sistema existente (regla del plugin): no rediseña.
    understanding = bool(re.search(r"entender la arquitectura existente", text, re.I))

    # 3. Paso 2: drivers asignados a la iteración que no aparecen.
    paso2 = section(text, r"Paso 2")
    if not paso2.strip():
        error("it-%d.md no tiene la sección «Paso 2»" % n)
    else:
        mentioned = set(ID_RE.findall(paso2))
        for row in table_rows(section(step1, r"Hoja de ruta")):
            if row and row[0].strip() == str(n) and len(row) >= 3:
                for d in ID_RE.findall(row[2]):
                    if d not in mentioned:
                        error("la hoja de ruta asigna %s a la iteración %d y no aparece en su paso 2" % (d, n))
        for d, (st, _, just) in board.items():
            if st in ("Completamente abordado", "Descartado") or d in mentioned:
                continue
            if n in iterations_named(just):
                revisar("el tablero deja %s para la iteración %d («%s») y no aparece en su paso 2" % (d, n, just[:80]))
        backlog = section(kanban, r"(Backlog|Pendientes)")
        for row in table_rows(backlog):
            if len(row) < 3:
                continue
            drivers_col = row[2] if len(row) >= 5 else row[1]
            when = row[3] if len(row) >= 5 else row[2]
            if n not in iterations_named(when):
                continue
            for d in ID_RE.findall(strip_parens(drivers_col)):
                if d not in mentioned and board.get(d, ("",))[0] not in ("Completamente abordado", "Descartado"):
                    revisar("el backlog asigna «%s» (%s) a la iteración %d y %s no aparece en su paso 2"
                            % (row[0][:60], d, n, d))

    if args.modo == "paso2":
        objetivo = next((l for l in paso2.splitlines() if l.strip() and not l.lstrip().startswith(("-", "|", "#"))), "")
        if len(objetivo.split()) > 45:
            revisar("el objetivo del paso 2 tiene %d palabras; el libro lo dice en una o dos frases (unas 45)"
                    % len(objetivo.split()))
        return finish()

    # 4. Cierre: tabla del paso 7 frente al tablero.
    paso7 = section(text, r"Paso 7")
    table = {}
    for row in table_rows(paso7):
        if len(row) < 3:
            continue
        for col, st in enumerate(("No abordado", "Parcialmente abordado", "Completamente abordado")):
            for d in ID_RE.findall(row[col]):
                table[d] = st
    if not table:
        error("it-%d.md no tiene la tabla del paso 7" % n)
    else:
        for d, (st, it_col, _) in board.items():
            done_before = st == "Completamente abordado" and it_col.isdigit() and int(it_col) < n
            if st == "Descartado" or done_before:
                if d in table and done_before:
                    revisar("%s quedó completamente abordado en la iteración %s y sigue en la tabla del paso 7" % (d, it_col))
                continue
            if d not in table:
                error("%s está en el tablero y falta en la tabla del paso 7 de it-%d.md" % (d, n))
            elif table[d] != st:
                error("%s: el paso 7 dice «%s» y el tablero dice «%s»" % (d, table[d], st))
        for d in table:
            if d not in board:
                error("%s está en la tabla del paso 7 y no en el tablero" % d)
        if understanding:
            for d, st in sorted(table.items()):
                if st != "No abordado":
                    revisar("%s queda «%s» en una iteración de entendimiento; entender no aborda drivers" % (d, st))

    # 4b. Lo "pendiente de decisión" bloquea el cierre de sus drivers (regla del plugin).
    for titulo in ("Paso 4", "Paso 5", "Paso 6"):
        for row in table_rows(section(text, titulo)):
            joined = " ".join(row)
            if re.search(r"pendiente de decisi[oó]n", joined, re.I):
                for d in sorted(set(ID_RE.findall(joined))):
                    if table.get(d) == "Completamente abordado":
                        error("%s está «Completamente abordado» y la fila «%s» del %s sigue pendiente de decisión"
                              % (d, row[0][:60], titulo.lower()))
    check_assumptions(path.name, text)

    # 5. Cada decisión de los pasos 4 y 5 cita al menos un driver.
    for titulo in ("Paso 4", "Paso 5"):
        for row in table_rows(section(text, titulo)):
            if len(row) >= 2 and row[0] and not ID_RE.search(row[1]):
                if understanding:  # lo heredado puede no tener driver: va a "Decisiones sin driver"
                    revisar("%s de it-%d.md: «%s» no cita driver; llevarlo a «Decisiones sin driver» del tablero"
                            % (titulo, n, row[0][:70]))
                else:
                    error("%s de it-%d.md: la decisión «%s» no cita ningún driver" % (titulo, n, row[0][:70]))

    # 6. ADR citados en la iteración que no existen.
    for a in sorted(adr_ids(text) - existing_adrs):
        error("it-%d.md cita %s y no existe adr/%s.md" % (n, a, a))

    # 7. ADR de la iteración: los heredados llevan evidencia; los demás, al menos 2 alternativas.
    for a in sorted(adr_ids(text) & existing_adrs):
        adr = read(adr_dir / ("%s.md" % a))
        estado = re.search(r"^Estado:\s*(.*)$", adr, re.M)
        if estado and estado.group(1).lower().startswith("heredado"):
            ev = re.search(r"^Evidencia:\s*(.*)$", adr, re.M)
            if not ev or not ev.group(1).strip() or ev.group(1).strip().startswith("<"):
                error("%s es heredado y no dice su evidencia (documento, diagrama o código)" % a)
        elif estado and not estado.group(1).lower().startswith("reemplazado"):
            alts = re.findall(r"^###\s+", section(adr, r"Alternativas"), re.M)
            if section(adr, r"Alternativas").strip() and len(alts) < 2:
                revisar("%s tiene %d alternativa(s); el formato pide al menos 2" % (a, len(alts)))

    # 9. Vistas nombradas que no existen y drivers completos con la medida pendiente (regla del plugin).
    views_dir = root / "3-design-process" / "views"
    it_diag = Path(path).parent / "diagrams"
    named = {"modelo de datos": "data-model", "vista de despliegue": "deployment", "despliegue": "deployment",
             "vista de desarrollo": "development-view"}
    # Solo cuenta una frase que trata la vista como existente; si dice por qué falta ("se define en
    # la iteración 3", "todavía no", "no aplica"), está bien.
    excuse = re.compile(r"se define|se definir|todav[ií]a|a[uú]n no|no aplica|m[aá]s adelante|falta", re.I)
    flagged = set()
    for sentence in re.split(r"(?<=[.!?])\s+|\n", text):
        low = sentence.lower()
        for phrase, stem in named.items():
            if stem in flagged or phrase not in low or excuse.search(sentence):
                continue
            if not (list(it_diag.glob(stem + "*")) or list(views_dir.glob(stem + "*"))):
                flagged.add(stem)
                revisar("it-%d.md trata «%s» como existente y no hay ningún %s* en la iteración ni en views/: "
                        "se crea o se dice por qué falta" % (n, phrase, stem))
    pending = re.compile(r"(se confirma|por confirmar|confirmar al construir|por medir|al construir)", re.I)
    step7 = section(text, r"Paso 7")
    for line in step7.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and ID_RE.search(cells[2] if len(cells) > 2 else "") and pending.search(cells[-1]):
            revisar("paso 7: %s está «Completamente abordado» con la medida pendiente («%s»); queda «Parcialmente abordado»"
                    % (ID_RE.search(cells[2]).group(0), pending.search(cells[-1]).group(0)))

    # 8. Vistas al día (regla del plugin): un ADR de la iteración cambiado después de la última
    #    vista generada puede no estar reflejado en las cajas ni en las flechas.
    specs = list((Path(path).parent / "diagrams").glob("*.spec.json"))
    if specs:
        last_view = max(s.stat().st_mtime for s in specs)
        for a in sorted(adr_ids(text) & existing_adrs):
            if (adr_dir / ("%s.md" % a)).stat().st_mtime > last_view + 1:
                revisar("%s cambió después de la última vista generada: recorrer las vistas (cajas y flechas) "
                        "contra lo que decide" % a)
    # 10. Al cierre se vuelven a correr las revisiones de los pasos 4 y 5 (regla del plugin, 2.17.1):
    #     una iteración que empezó antes de que existieran, o que siguió con avisos, no se cierra sin verlos.
    if not understanding:
        check_paso4(n, text, adr_dir, existing_adrs)
        check_paso5(n, text)
    return finish()


# --- Revisión de los pasos 4 y 5 (regla del plugin; la parte de juicio la hace el agente
#     design-reviewer). Todo sale como REVISAR: son señales para mirar, no fallas seguras.

SOURCE_RE = re.compile(r"\b(?:" + ID + r"|AS-\d+|ADR-\d{3}|PA-\d+)\b|sources/", re.I)
CODE_RE = re.compile(r"\b[A-Z]{2,}(?:-[A-Z0-9]+)+\b")  # FT-ADM-006 y parecidos
NOT_CODES = re.compile(r"^(?:UC|QA|CON|CRN|AS|ADR|PA)-")
COMM_RE = re.compile(r"s[ií]ncron|as[ií]ncron|https?|rest|grpc|cola|evento|mensaje|llamad|sql|consult|"
                     r"en proceso|in-process|interfaz|api|sdk|webhook|archivo|lee|escrib|publica|suscrib|"
                     r"invoca|llama|socket|smtp|correo|sftp|jdbc|orm|biblioteca|import|oidc|oauth|saml|"
                     r"jwks|token|dns|alias|federa|obtiene|env[ií]a|recibe|carga|redirig|tcp|udp|ssh|s3|"
                     r"mismo proceso", re.I)
STOP = set("el la los las de del y o a en un una por para con que se al su sus lo como sin es".split())


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return " ".join(w for w in re.findall(r"[a-z0-9-]+", s) if w not in STOP)


_here = Path(__file__).resolve()
PLUGIN_ROOT = _here.parents[3] if len(_here.parents) > 3 else None  # skills/start/scripts/ -> raíz
CITE_RE = re.compile(r"\b(CK(?:16|24))\s+§\s?([\d.]+(?:(?:\s*(?:,|y|a|–|-)\s*§?\s?)[\d.]+)*)")


def citations(text):
    out = set()
    for book, nums in CITE_RE.findall(text):
        for num in re.findall(r"\d+(?:\.\d+)*", nums):
            out.add("%s §%s" % (book, num.rstrip(".")))
    return out


def check_citations(name, text):
    """Toda cita del libro en los archivos del proyecto tiene que estar en el texto del plugin."""
    if PLUGIN_ROOT is None or not (PLUGIN_ROOT / "skills").is_dir():
        revisar("no se encontró la carpeta del plugin: no se revisaron las citas del libro")
        return
    known_cites = set()
    for p in list(PLUGIN_ROOT.glob("skills/**/*.md")) + list(PLUGIN_ROOT.glob("agents/*.md")):
        known_cites |= citations(p.read_text(encoding="utf-8"))
    for c in sorted(citations(text) - known_cites):
        revisar("%s (o un ADR que cita) cita «%s», que no está en el texto del plugin: verificar la sección" % (name, c))


def check_assumptions(name, text):
    """Cada «Supuesto:» cita su pregunta abierta (PA-x) o un supuesto aprobado (AS-x)."""
    for line in text.splitlines():
        for cell in line.split("|"):
            if re.search(r"\bSupuesto:", cell) and not re.search(r"\b(?:PA|AS)-\d+\b", cell):
                revisar("%s: «%s» no cita su pregunta abierta (PA-x) ni un supuesto aprobado (AS-x)"
                        % (name, cell.strip()[:80]))


def window_signature(text):
    """Lo que una corrección de forma no puede cambiar: drivers, supuestos, ADR, elementos y el paso 7."""
    elems = [norm(re.sub(r"\s*\(.*?\)", "", r[0])) for r in named_table(section(text, r"Paso 6"), r"Elemento")
             if len(r) >= 2 and r[0]]
    paso7 = [" | ".join(norm(c) for c in r) for r in table_rows(section(text, r"Paso 7"))]
    # Elementos que el paso 5 nombra al inicio de cada fila ("Elemento: …"); juntar filas está bien,
    # que un elemento desaparezca del paso 5 no.
    p5 = {norm(re.sub(r"\s*\(.*?\)", "", r[0].split(":")[0])) for r in table_rows(section(text, r"Paso 5"))
          if len(r) >= 2 and ":" in r[0]}
    # Qué se relaciona con qué en el paso 6: la descripción de una relación se puede corregir; la relación no
    # (regla del plugin, 2.20.2).
    rels = [norm(r[0]) for r in named_table(section(text, r"Paso 6"), r"Relaci[oó]n") if len(r) >= 2 and r[0]]
    return {"la relación del paso 6": sorted(set(rels)), "el driver": sorted(set(ID_RE.findall(text))), "el supuesto": sorted(set(AS_RE.findall(text))),
            "la pregunta abierta": sorted(set(re.findall(r"\b(PA-\d+)\b", text))),
            "el ADR": sorted(adr_ids(text)), "el elemento": sorted(set(elems)), "el elemento del paso 5": sorted(p5),
            "la fila del paso 7": paso7}


def diagram_shape(drawio):
    """Cajas y flechas de un .drawio, por su id: una corrección puede cambiar los textos, no lo dibujado
    (regla del plugin, 2.20.2)."""
    try:
        root = ET.parse(drawio).getroot()
    except (ET.ParseError, OSError):
        return {"cajas": [], "flechas": []}
    boxes, arrows = set(), set()
    for page in root.iter("diagram"):
        for c in page.iter("mxCell"):
            if c.get("edge"):
                arrows.add("%s -> %s" % (c.get("source"), c.get("target")))
            elif c.get("vertex") and c.get("parent") == "1":
                boxes.add(c.get("id"))
    return {"cajas": sorted(boxes), "flechas": sorted(arrows)}


def diagrams_shape(folder):
    return {f.name: diagram_shape(f) for f in sorted(Path(folder).glob("*.drawio"))}


def _drawio_text(v):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", v or ""))).strip()


def support_modules(drawio):
    """Módulos de soporte cerrados en una vista (regla 0): cajas cuyo tipo dice «support»."""
    out = set()
    for c in ET.parse(drawio).getroot().iter("mxCell"):
        v = (c.get("value") or "").lower()
        if (c.get("id") or "").endswith("_title") and ("support" in v or "soporte" in v):
            b = re.search(r"<b>(.*?)</b>", html.unescape(c.get("value") or ""), re.S)
            if b:
                out.add(_drawio_text(b.group(1)))
    return out


def module_components(drawio, module):
    """Componentes dibujados dentro del grupo «<módulo> · …» en cualquier página de un .drawio."""
    found = set()
    for d in ET.parse(drawio).getroot().iter("diagram"):
        cells = list(d.iter("mxCell"))
        geo = {}
        for c in cells:
            g = c.find("mxGeometry")
            if c.get("vertex") and g is not None and c.get("parent") == "1":
                geo[c.get("id")] = tuple(float(g.get(k, 0)) for k in ("x", "y", "width", "height"))
        groups = [geo[c.get("id")] for c in cells if c.get("id") in geo
                  and _drawio_text(c.get("value")).lower().startswith(module.lower() + " ·")]
        for c in cells:
            if not (c.get("id") or "").endswith("_title"):
                continue
            box = geo.get(c.get("parent"))
            b = re.search(r"<b>(.*?)</b>", html.unescape(c.get("value") or ""), re.S)
            if box and b and any(gx <= box[0] and gy <= box[1] and box[0] + box[2] <= gx + gw and box[1] + box[3] <= gy + gh
                                 for gx, gy, gw, gh in groups):
                found.add(_drawio_text(b.group(1)))
    return found


def window_photos(n, its, root):
    """Una foto de la última iteración cerrada se puede reemplazar por la vista vigente solo si esa
    iteración no diseñó por dentro los módulos que la vista vigente cierra (regla del plugin, 2.17.1)."""
    views = root / "3-design-process" / "views"
    photo_dir = Path(its[n][0]).parent / "diagrams"
    for view in sorted(views.glob("*.drawio")):
        photo = photo_dir / view.name
        if not photo.is_file():
            continue
        bad = photo_blockers(n, its, view, photo)
        if bad:
            error("la foto %s de it-%d diseña por dentro %s, que la vista vigente cierra: esa foto se queda"
                  % (view.name, n, "; ".join(bad)))
        else:
            print("OK %s: it-%d no cambió por dentro los módulos que la vista vigente cierra; la foto se puede "
                  "reemplazar por la vista vigente" % (view.name, n))


def photo_blockers(n, its, view, photo):
    """Módulos que la vista vigente cierra y que it-n diseñó por dentro (vacío: la foto se puede reemplazar)."""
    prev = next((Path(its[k][0]).parent / "diagrams" / view.name for k in sorted(its, reverse=True)
                 if k < n and (Path(its[k][0]).parent / "diagrams" / view.name).is_file()), None)
    bad = []
    for m in sorted(support_modules(view)):
        now = module_components(photo, m)
        before = module_components(prev, m) if prev else set()
        if now != before:
            bad.append("%s (%s)" % (m, ", ".join(sorted(now ^ before))[:120]))
    return bad


def window(args, its, abiertas, cerradas, adr_dir, existing_adrs, root):
    if abiertas:
        error("la ventana de corrección se cerró: it-%d está abierta. Una corrección ahora va en una iteración nueva"
              % abiertas[0])
        return finish()
    if not cerradas:
        error("no hay una iteración cerrada en la ronda en curso: la ventana solo vale para la última")
        return finish()
    n = max(cerradas)
    later = [k for k in its if k > n]
    if later:
        error("la ventana de corrección se cerró: existe it-%d después de it-%d" % (later[0], n))
        return finish()
    if args.fotos:
        window_photos(n, its, root)
        return finish()
    path, text, _ = its[n]
    snap = Path(path).parent / ".window.json"
    if inside(snap) is None:
        error("la foto quedaría fuera de la carpeta del proyecto")
        return finish()
    adr_files = lambda: {a: hashlib.sha1(read(adr_dir / ("%s.md" % a)).encode("utf-8"), usedforsecurity=False).hexdigest()
                         for a in sorted(existing_adrs)}
    diagrams = lambda: {"it": diagrams_shape(Path(path).parent / "diagrams"),
                        "views": diagrams_shape(root / "3-design-process" / "views")}
    if args.foto:
        sig = window_signature(text)
        sig["_adr_files"] = adr_files()
        sig["_diagrams"] = diagrams()
        views = root / "3-design-process" / "views"
        sig["_replaceable"] = sorted(v.name for v in views.glob("*.drawio")
                                     if (Path(path).parent / "diagrams" / v.name).is_file()
                                     and not photo_blockers(n, its, v, Path(path).parent / "diagrams" / v.name))
        snap.write_text(json.dumps(sig, ensure_ascii=False, indent=1), encoding="utf-8")
        print("OK foto de it-%d.md guardada: %s" % (n, snap))
        return 0
    if not snap.is_file():
        error("falta la foto: correr «check_add.py ventana --foto» antes de corregir it-%d.md" % n)
        return finish()
    before = json.loads(snap.read_text(encoding="utf-8"))
    now = window_signature(text)
    for k in now:
        if k not in before:
            error("la foto de la ventana es de una versión anterior del plugin (no guarda %s): correr de nuevo "
                  "«check_add.py ventana --foto» antes de corregir" % k)
            return finish()
    files_before, files_now = before.pop("_adr_files", {}), adr_files()
    check_diagrams(n, before.pop("_diagrams", None), diagrams(), before.pop("_replaceable", []))
    for a, h in files_before.items():
        if files_now.get(a) != h:
            error("el archivo de %s cambió; un ADR aprobado no se edita en una corrección de forma" % a)
    for k in before:
        if k == "la fila del paso 7":
            if before[k] != now[k]:
                error("la tabla del paso 7 de it-%d.md cambió; una corrección de forma no la toca" % n)
            continue
        for item in before[k]:
            if item not in now[k]:
                error("en it-%d.md ya no está %s «%s»" % (n, k, item[:70]))
        for item in now[k]:
            if item not in before[k]:
                error("en it-%d.md apareció %s «%s»; una corrección de forma no agrega" % (n, k, item[:70]))
    check_paso4(n, text, adr_dir, existing_adrs)
    check_paso5(n, text)
    if not any(a.startswith("ERROR") for a in avisos):
        snap.unlink()
    return finish()


def check_diagrams(n, before, now, replaceable):
    """En la ventana, los diagramas de la iteración y las vistas vigentes solo cambian textos. Una foto
    reemplazada por la vista vigente (punto 3 de la ventana) puede cambiar lo dibujado, si se podía."""
    if before is None:
        error("la foto de la ventana es de una versión anterior del plugin (no guarda los diagramas): correr de "
              "nuevo «check_add.py ventana --foto» antes de corregir")
        return
    where = {"it": "it-%d/diagrams" % n, "views": "views"}
    for k, files in before.items():
        for name, shape in files.items():
            got = now.get(k, {}).get(name)
            if got is None:
                error("%s/%s ya no está; la ventana no borra diagramas" % (where[k], name))
                continue
            if k == "it" and name in replaceable and got == now.get("views", {}).get(name):
                continue
            for part in ("cajas", "flechas"):
                if shape[part] != got[part]:
                    error("en %s/%s cambiaron las %s; la ventana solo corrige textos" % (where[k], name, part))


def snapshot(modo, text):
    """Lo que la revisión de diseño no puede borrar."""
    if modo == "paso4":
        return {"la decisión": [norm(r[0]) for r in table_rows(section(text, r"Paso 4")) if len(r) >= 2 and r[0]]}
    elems = [norm(re.sub(r"\s*\(.*?\)", "", r[0])) for r in named_table(section(text, r"Paso 6"), r"Elemento")
             if len(r) >= 2 and r[0]]
    assign = [norm(r[0]) for r in table_rows(section(text, r"Paso 5")) if len(r) >= 2 and r[0]]
    return {"el elemento": elems, "la asignación": assign}


HISTORY_RE = re.compile(
    r"Cambio a la hoja de ruta|Ajuste de (?:los )?drivers|Renumeraci[oó]n|[Dd]ecisi[oó]n del arquitecto|"
    r"aprobad[ao]s? por el arquitecto|Retorno desde el paso|"
    r"\((?:\d{1,2} (?:ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic)[a-z]* \d{4}|\d{4}-\d{2}-\d{2})\)")
COUNT_RE = re.compile(r"\b(?:\d+|dos|tres|cuatro|cinco|seis|siete|ocho) elementos\b", re.I)
CAMEL_RE = re.compile(r"\b[a-z]+(?:[A-Z][a-z0-9]+)+\b")  # getWriteOffPdf sí; vCPU, iOS no


def history(text):
    """Líneas del diseño que cuentan historia (fechas de cambios, quién decidió, renumeraciones)."""
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s or s.startswith(("<!--", "**En curso", "**Cerrada", "**Borrador", "**Aprobado")) or s.endswith("-->"):
            continue
        if HISTORY_RE.search(s):
            out.append(re.sub(r"\s+", " ", s.strip("|- ")))
    return out


DISCARD_MAX_WORDS = 70


def check_discard_reasons(n, cell):
    """Cada razón para descartar una alternativa, de una a tres frases (unas 70 palabras), como en el
    libro (regla del plugin, 2.20.1)."""
    parts = re.split(r"Alternativas descartadas:?\*?:?", cell, maxsplit=1)
    if len(parts) < 2:
        return
    for item in re.split(r"<br\s*/?>", parts[1]):
        alt, sep, why = re.sub(r"^\s*[-*]\s*", "", item).partition(": ")
        words = len(re.sub(r"<[^>]+>", " ", why).split()) if sep else 0
        if words > DISCARD_MAX_WORDS:
            revisar("paso 4 de it-%d.md: la razón para descartar «%s» tiene %d palabras; el libro usa de una a "
                    "tres frases (unas %d)" % (n, alt.strip()[:50], words, DISCARD_MAX_WORDS))


def check_paso4(n, text, adr_dir, existing_adrs):
    paso3 = section(text, r"Paso 3")
    if COUNT_RE.search(paso3) and len(re.findall(r"\b[A-ZÁÉÍÓÚ][\wáéíóúñ]+", paso3)) < 3:
        revisar("el paso 3 de it-%d.md dice cuántos elementos se refinan pero no los nombra" % n)
    rows = [r for r in table_rows(section(text, r"Paso 4")) if len(r) >= 2 and r[0]]
    for r in rows:
        dw = len(re.sub(r"<[^>]+>", " ", r[0]).split())
        if dw > 30:
            revisar("paso 4 de it-%d.md: la decisión «%s…» tiene %d palabras; es una frase que nombra el concepto "
                    "(unas 30)" % (n, r[0][:50], dw))
        why = re.split(r"Alternativas descartadas|No se consideraron", " ".join(r[1:]))[0]
        words = len(re.sub(r"<[^>]+>", " ", why).split())
        if words > 100:
            revisar("paso 4 de it-%d.md: la fundamentación de «%s» tiene %d palabras; el libro usa de dos a "
                    "cuatro frases" % (n, r[0][:50], words))
        check_discard_reasons(n, " ".join(r[1:]))
    if not rows:
        revisar("it-%d.md no tiene decisiones en la tabla del paso 4" % n)
        return
    # Alternativas descartadas de los ADR vigentes: (ADR, título normalizado).
    discarded = []
    for a in sorted(existing_adrs):
        adr = read(adr_dir / ("%s.md" % a))
        estado = re.search(r"^Estado:\s*(.*)$", adr, re.M)
        if estado and estado.group(1).lower().startswith(("reemplazado", "heredado")):
            continue
        for title in re.findall(r"^###\s+(?:\d+\.\s*)?(.+)$", section(adr, r"Alternativas"), re.M):
            if "(elegida)" in title.lower():
                continue
            t = norm(title)
            if len(t.split()) >= 2:
                discarded.append((a, t, title.strip()))
    for row in rows:
        decision, why = row[0], " ".join(row[1:])
        if not SOURCE_RE.search(why):
            revisar("paso 4 de it-%d.md: «%s» no cita fuente (driver, ADR, supuesto, pregunta o sources/)"
                    % (n, decision[:70]))
        # regla del plugin (2.19.0): toda decisión dice qué descartó, o qué restricción la impone
        if not re.search(r"Alternativas descartadas", why, re.I):
            if not re.search(r"(No se consideraron|Sin alternativa)", why, re.I):
                revisar("paso 4 de it-%d.md: «%s» no dice sus alternativas descartadas" % (n, decision[:70]))
            elif not re.search(r"(No se consideraron|Sin alternativa)[^.]*\bCON-\d+", why, re.I):
                revisar("paso 4 de it-%d.md: «%s» dice que no tuvo alternativas pero no nombra la restricción "
                        "que la impone (CON-x); si no la hay, van las descartadas" % (n, decision[:70]))
        d = norm(decision)
        own = adr_ids(" ".join(row))
        if re.search(r"reemplaza", " ".join(row), re.I):
            continue
        for a, t, title in discarded:
            if a not in own and t in d:
                revisar("paso 4 de it-%d.md: «%s» elige algo que %s descartó («%s»); "
                        "si lo reemplaza, decirlo" % (n, decision[:60], a, title))


def check_paso5(n, text):
    rows5 = [r for r in table_rows(section(text, r"Paso 5")) if len(r) >= 2 and r[0]]
    if len(rows5) > 12:
        revisar("el paso 5 de it-%d.md tiene %d filas; el libro usa pocas, en nivel de arquitectura: "
                "¿hay diseño detallado?" % (n, len(rows5)))
    for r in rows5:
        dw = len(re.sub(r"<[^>]+>", " ", r[0]).split())
        if dw > 30:
            revisar("paso 5 de it-%d.md: la decisión «%s…» tiene %d palabras; es un elemento, una responsabilidad "
                    "o una relación (unas 30)" % (n, r[0][:50], dw))
    camel = sorted({w for r in rows5 for w in CAMEL_RE.findall(" ".join(r))})
    if camel:
        revisar("el paso 5 de it-%d.md nombra métodos o identificadores de código (%s): van en las interfaces "
                "del paso 6" % (n, ", ".join(camel[:5])))
    resp = {}  # elemento -> lista de responsabilidades
    for row in table_rows(section(text, r"Paso 5")):
        if len(row) >= 2 and row[0] and not SOURCE_RE.search(" ".join(row[1:])):
            revisar("paso 5 de it-%d.md: «%s» no cita fuente (driver, ADR, supuesto o pregunta)" % (n, row[0][:70]))
    for row in named_table(section(text, r"Paso 6"), r"Elemento"):
        if len(row) < 2 or not row[0]:
            continue
        key = re.sub(r"\s*\(.*?\)", "", row[0]).strip()
        # la responsabilidad es la última columna: "Elemento | Responsabilidad" o, desde la 2.18,
        # "Elemento | Nombre en el código | Responsabilidad"
        resp.setdefault(key, []).extend(c.strip() for c in re.split(r"[;.]\s+", row[-1]) if c.strip())
    # Un mismo formato o código en dos elementos.
    owners = {}
    for el, items in resp.items():
        for code in set(CODE_RE.findall(" ".join(items))):
            if not NOT_CODES.match(code):
                owners.setdefault(code, set()).add(el)
    flagged_pairs = set()
    for code, els in sorted(owners.items()):
        if len(els) > 1:
            flagged_pairs.update((a, b) for a in els for b in els if a != b)
            revisar("pasos 5 y 6 de it-%d.md: %s aparece en las responsabilidades de %s; "
                    "¿una responsabilidad repetida?" % (n, code, " y ".join(sorted(els))))
    # La misma responsabilidad, casi con las mismas palabras, en dos elementos.
    flat = [(el, c, norm(c)) for el, items in resp.items() for c in items if len(norm(c).split()) >= 4]
    seen = set()
    for i, (e1, c1, n1) in enumerate(flat):
        for e2, c2, n2 in flat[i + 1:]:
            if e1 != e2 and (e1, e2) not in flagged_pairs and (e1, e2, n1) not in seen and difflib.SequenceMatcher(None, n1, n2).ratio() >= 0.85:
                seen.add((e1, e2, n1))
                revisar("pasos 5 y 6 de it-%d.md: «%s» (%s) y «%s» (%s) parecen la misma responsabilidad"
                        % (n, c1[:50], e1, c2[:50], e2))
    # Relaciones sin forma de comunicación (CK24 §4.5.3).
    for cells in named_table(section(text, r"Paso 6"), r"Relaci"):
        if len(cells) >= 2 and cells[0] and not COMM_RE.search(cells[1]):
            revisar("paso 6 de it-%d.md: la relación «%s» no dice cómo se comunican" % (n, cells[0][:60]))


# Redacción de las secciones 1 y 2 (regla del plugin, 2.20.2): el texto va limpio; lo literal y su ubicación
# viven en las fuentes.
SECTION_FILES = (("1-business-case", "business-case.md"), ("2-requirements", "requirements.md"))
MINUTE_RE = re.compile(r"(?<![\d:])\d{1,3}:\d{2}(?![\d:])")
ROW_RE = re.compile(r"\b(?:filas?|p[aá]ginas?|p[aá]gs?\.)\s+\d+", re.I)
TRANSCRIPT_RE = re.compile(r"\b(?:ininteligible|mal transcrit[oa]|inaudible|frase cortada|\[sic\])", re.I)
QUOTE_RE = re.compile(r"«([^»]{25,})»")


def clean_texts(root):
    for folder, name in SECTION_FILES:
        path = root / folder / name
        text = read(path)
        if not text:
            continue
        for label, rx in (("minutos u horas", MINUTE_RE), ("referencias a filas o páginas", ROW_RE),
                          ("notas sobre la transcripción", TRANSCRIPT_RE), ("citas literales", QUOTE_RE)):
            hits = [m.group(0) for m in rx.finditer(text)]
            if hits:
                revisar("%s tiene %s (%d; por ejemplo, %s): el texto va limpio, solo con los códigos del método; "
                        "lo literal se queda en la fuente" % (name, label, len(hits), hits[0][:60]))


def finish():
    if not avisos:
        print("OK")
        return 0
    seen = []
    for a in avisos:
        if a not in seen:
            seen.append(a)
    print("\n".join(seen))
    return 1 if any(a.startswith("ERROR") for a in seen) else 0


if __name__ == "__main__":
    sys.exit(main())
