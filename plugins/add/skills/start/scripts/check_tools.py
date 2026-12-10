#!/usr/bin/env python3
"""Revisa las herramientas que necesita el plugin add.

Uso: python3 check_tools.py [carpeta-del-proyecto] [--para diagramas|documentos]

Con --para diagramas revisa solo lo de los diagramas (Python, draw.io); con
--para documentos, solo lo de los Word (Node.js, docx, LibreOffice, poppler).
Sin --para, revisa todo.

No imprime nada si todo está instalado. Si falta algo, imprime una línea por
herramienta con qué deja de funcionar. Solo usa la biblioteca estándar y no
instala nada. Sale con código 0 siempre: que falte algo no es un error.
"""
import os
import shutil
import subprocess
import sys

from project_path import project_path  # regla del plugin: solo dentro del proyecto


def found(*names):
    return any(shutil.which(n) for n in names)


def drawio():
    if found("drawio", "draw.io"):
        return True
    paths = ["/Applications/draw.io.app", os.path.expanduser("~/Applications/draw.io.app")]
    for base in (os.environ.get("ProgramFiles", ""), os.environ.get("LOCALAPPDATA", "")):
        if base:
            paths.append(os.path.join(base, "draw.io", "draw.io.exe"))
    return any(os.path.exists(p) for p in paths)


def soffice():
    return found("soffice", "libreoffice") or os.path.exists("/Applications/LibreOffice.app/Contents/MacOS/soffice")


def pdftotext():
    return found("pdftotext") or os.path.exists("/opt/homebrew/bin/pdftotext") or os.path.exists("/usr/local/bin/pdftotext")


def node_module(name, project):
    if not found("node"):
        return False
    try:
        out = subprocess.run(["node", "-e", f"require.resolve('{name}')"], cwd=project,
                             capture_output=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return False
    return out.returncode == 0


def main():
    args = sys.argv[1:]
    scope = "todo"
    if "--para" in args:
        i = args.index("--para")
        scope = args[i + 1] if i + 1 < len(args) else "todo"
        del args[i:i + 2]
    project = project_path(args[0] if args else os.getcwd())
    checks = []
    if scope in ("todo", "diagramas"):
        checks += [
            ("Python 3", sys.version_info >= (3, 8),
             "no se pueden generar los diagramas (contexto, casos de uso, C4, modelo de datos, despliegue)"),
            ("draw.io Desktop", drawio(),
             "los diagramas se guardan como .drawio, pero sin su imagen PNG no se ven en los .md ni en los Word"),
        ]
    if scope in ("todo", "documentos"):
        checks.append(("Node.js", found("node"), "no se pueden generar los documentos Word"))
        if found("node"):
            checks.append(("la librería docx de Node", node_module("docx", project),
                           "no se pueden generar los documentos Word (se instala con npm install docx en el proyecto)"))
        checks += [
            ("LibreOffice", soffice(), "los Word salen sin números de página en la tabla de contenido"),
            ("poppler (pdftotext)", pdftotext(), "los Word salen sin números de página en la tabla de contenido"),
        ]
    missing = [(name, effect) for name, ok, effect in checks if not ok]
    for name, effect in missing:
        print(f"Falta {name}: {effect}.")


if __name__ == "__main__":
    main()
