#!/usr/bin/env python3
"""Verifica la estructura de un proyecto del plugin add (versión 2.2).

Uso: python3 check_paths.py <carpeta-del-proyecto>

Revisa:
  1. Que cada enlace e imagen relativa de los .md dentro de architecture/add/ apunte a un archivo que existe.
  2. Que cada ruta de imagen de los JSON de architecture/add/5-documents/source/ exista (relativa al JSON).
  3. Que no queden en la raíz archivos o carpetas de las estructuras 2.0 o 2.1.

Sale con código 0 si todo está bien y 1 si encontró problemas.
"""
import json
import os
import re
import sys

LEGACY = ["drivers.md", "iterations", "adr", "diagrams", "analysis", "validation.md", "document",
          "add", "inputs", "questions.md"]
ADD = os.path.join("architecture", "add")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def is_local(target):
    return not re.match(r"^[a-z]+:", target) and not target.startswith("#")


def check_markdown(root, problems):
    count = 0
    for base, _, files in os.walk(os.path.join(root, ADD)):
        for name in files:
            if not name.endswith(".md"):
                continue
            path = os.path.join(base, name)
            text = open(path, encoding="utf-8").read()
            # Ignora bloques de código: allí van plantillas y ejemplos.
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            for target in LINK.findall(text):
                if not is_local(target) or "<" in target:
                    continue
                count += 1
                target = target.split("#")[0]
                if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                    problems.append(f"{os.path.relpath(path, root)}: no existe {target}")
    return count


def json_paths(value):
    if isinstance(value, dict):
        for v in value.values():
            yield from json_paths(v)
    elif isinstance(value, list):
        for v in value:
            yield from json_paths(v)
    elif isinstance(value, str) and value.lower().endswith((".png", ".jpg", ".jpeg")):
        yield value


def check_json(root, problems):
    count = 0
    source = os.path.join(root, ADD, "5-documents", "source")
    if not os.path.isdir(source):
        return 0
    for name in os.listdir(source):
        if not name.endswith(".json"):
            continue
        path = os.path.join(source, name)
        try:
            data = json.load(open(path, encoding="utf-8"))
        except ValueError as error:
            problems.append(f"{os.path.relpath(path, root)}: JSON inválido ({error})")
            continue
        for target in json_paths(data):
            # La portada se genera aparte (make_cover.js); los generadores avisan si falta.
            if "cover" in os.path.basename(target):
                continue
            count += 1
            if not os.path.exists(os.path.normpath(os.path.join(source, target))):
                problems.append(f"{os.path.relpath(path, root)}: no existe {target}")
    return count


def check_legacy(root, problems):
    for name in LEGACY:
        if os.path.exists(os.path.join(root, name)):
            problems.append(f"queda en la raíz, de una estructura anterior: {name}")


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip())
        return 2
    root = sys.argv[1]
    if not os.path.isdir(os.path.join(root, ADD)):
        print("No existe la carpeta architecture/add/: el proyecto no tiene la estructura 2.2.")
        return 1
    problems = []
    total = check_markdown(root, problems) + check_json(root, problems)
    check_legacy(root, problems)
    if problems:
        print(f"{total} rutas revisadas; {len(problems)} problemas:")
        for p in problems:
            print(f"- {p}")
        return 1
    print(f"{total} rutas revisadas, todas existen; no queda nada de una estructura anterior en la raíz.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
