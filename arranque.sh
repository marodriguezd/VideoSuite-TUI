#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$(realpath "$0")")"

# The environment is uv's: pyproject.toml + uv.lock are the single
# source of truth, and `uv sync --frozen` leaves .venv exactly as
# the lockfile pins it (and is a fast no-op when it already is).
if ! command -v uv >/dev/null 2>&1; then
    echo "Falta uv, el gestor de entornos del proyecto." >&2
    echo "Instálalo desde https://docs.astral.sh/uv/ y vuelve a intentarlo." >&2
    exit 1
fi

if ! uv sync --frozen; then
    echo "No se pudieron instalar las dependencias de Python." >&2
    echo "Comprueba la conexión e inténtalo de nuevo con: uv sync --frozen" >&2
    exit 1
fi

show_help=false
for arg in "$@"; do
    [[ "$arg" == "-h" || "$arg" == "--help" ]] && show_help=true
done

if [[ "$show_help" == false && ( " ${*:-} " == *" --gui "* || " ${*:-} " == *" -g "* ) ]]; then
    if ! .venv/bin/python -c 'import tkinter' >/dev/null 2>&1; then
        echo "El modo GUI necesita Tkinter, que no se instala con uv." >&2
        echo "Fedora: sudo dnf install python3-tkinter" >&2
        echo "Debian/Ubuntu: sudo apt install python3-tk" >&2
        echo "Arch Linux: sudo pacman -S tk" >&2
        exit 1
    fi
fi

exec .venv/bin/python src/main.py "$@"
