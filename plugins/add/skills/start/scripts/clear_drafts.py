"""Regla del plugin: borra un borrador ya aprobado sin depender de `rm`.

La herramienta del arquitecto puede tener `rm` bloqueado (por ejemplo, Copilot CLI con
--deny-tool='shell(rm)'). Este script borra solo carpetas que se llaman `drafts`, o archivos
que están directamente dentro de una de ellas, y siempre dentro del proyecto.

Uso, desde la raíz del proyecto:
    python3 clear_drafts.py <carpeta drafts>              borra la carpeta completa
    python3 clear_drafts.py <carpeta drafts> <archivo>... borra esos archivos y la carpeta si queda vacía
    python3 clear_drafts.py --aplicados                   busca las carpetas drafts del proyecto y borra las que
                                                          ya están aplicadas: cada archivo es idéntico al vigente
                                                          (la misma ruta sin «drafts/»); las demás las lista
"""
import filecmp
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from project_path import project_path  # noqa: E402

NAME = "drafts"


def drafts_dir(path):
    """Ruta real de una carpeta `drafts` del proyecto; cualquier otra ruta detiene el script."""
    if os.path.islink(path):
        sys.exit(f"No se borra un enlace: {path} (regla del plugin).")
    real = project_path(path)
    if os.path.basename(real) != NAME:
        sys.exit(f"Solo se borran carpetas «{NAME}»: {path} (regla del plugin).")
    if os.path.realpath(os.getcwd()) == real:
        sys.exit("No se borra la raíz del proyecto (regla del plugin).")
    return real


SKIP = {".git", "node_modules", ".source-text", "__pycache__"}


def applied(folder):
    """Archivos del borrador distintos del vigente o sin vigente (vacío = ya aplicado)."""
    parent = os.path.dirname(folder)
    pending = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if not os.path.islink(os.path.join(dirpath, d))]
        for name in filenames:
            draft = os.path.join(dirpath, name)
            rel = os.path.relpath(draft, folder)
            live = os.path.join(parent, rel)
            if os.path.islink(draft) or not os.path.isfile(live) or not filecmp.cmp(draft, live, shallow=False):
                pending.append(rel)
    return pending


def find_drafts(base):
    """Carpetas drafts del proyecto, sin entrar a .git ni a enlaces."""
    found = []
    for dirpath, dirnames, _ in os.walk(base):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP and not os.path.islink(os.path.join(dirpath, d)))
        if NAME in dirnames:
            found.append(os.path.join(dirpath, NAME))
            dirnames.remove(NAME)
    return found


def pending_line(rel, pending):
    n = len(pending)
    s = "s" if n != 1 else ""
    more = "…" if n > 5 else ""
    return f"PENDIENTE {rel}: {n} archivo{s} distinto{s} del vigente o sin vigente ({', '.join(pending[:5])}{more})"


def sweep():
    """Regla del plugin: al retomar y al aprobar, se borran solos los borradores ya aplicados."""
    base = os.path.realpath(os.getcwd())
    found = find_drafts(base)
    if not found:
        print("OK: no hay carpetas drafts en el proyecto.")
    for folder in found:
        rel = os.path.relpath(folder, base)
        pending = applied(folder)
        if pending:
            print(pending_line(rel, pending))
        else:
            shutil.rmtree(drafts_dir(rel))
            print(f"OK: borrada {rel}, idéntica a lo vigente.")


def main(argv):
    if not argv:
        sys.exit(__doc__)
    if argv == ["--aplicados"]:
        sweep()
        return 0
    if argv[0].startswith("-"):
        sys.exit(__doc__)
    folder = drafts_dir(argv[0])
    if not os.path.isdir(folder):
        print(f"OK: {argv[0]} ya no existe.")
        return 0
    if len(argv) == 1:
        shutil.rmtree(folder)
        print(f"OK: borrada {argv[0]}.")
        return 0
    for name in argv[1:]:
        target = project_path(os.path.join(folder, name))
        if os.path.dirname(target) != folder or os.path.islink(os.path.join(folder, name)):
            sys.exit(f"Solo se borran archivos directamente dentro de {argv[0]}: {name} (regla del plugin).")
        if os.path.isfile(target):
            os.remove(target)
            print(f"OK: borrado {name}.")
        else:
            print(f"OK: {name} ya no existe.")
    if not os.listdir(folder):
        os.rmdir(folder)
        print(f"OK: borrada {argv[0]}, quedó vacía.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
