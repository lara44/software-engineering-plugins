"""Regla del plugin: los scripts solo leen y escriben dentro del proyecto (la carpeta desde la que se ejecutan).

Una ruta que se sale (con .., una ruta absoluta o un enlace) detiene el script, aunque la pida el modelo:
así un texto de las fuentes no puede llevar al plugin a escribir fuera del proyecto.
"""
import os
import sys

BASE = os.path.realpath(os.getcwd())


def inside(path):
    """Ruta real si queda dentro del proyecto; si se sale, None."""
    real = os.path.realpath(str(path))
    if real == BASE or real.startswith(BASE + os.sep):
        return real
    return None


def project_path(path):
    """Ruta real dentro del proyecto; si se sale, el script termina con un mensaje."""
    real = inside(path)
    if real is None:
        sys.exit(f"Ruta fuera del proyecto: {path}. Los scripts del plugin solo leen y escriben "
                 f"dentro de {BASE} (regla del plugin).")
    return real
