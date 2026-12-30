from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "base" / "catalog.json"

COLORS = {
    "cola": "\033[38;5;160m",
    "light": "\033[38;5;203m",
    "white": "\033[97m",
    "muted": "\033[38;5;245m",
    "reset": "\033[0m",
}

def app_banner() -> str:
    c = COLORS
    return (
        f'{c["cola"]}  ███████╗ ██████╗ ██████╗  █████╗ \n'
        f'  ██╔════╝██╔═══██╗██╔══██╗██╔══██╗\n'
        f'  ███████╗██║   ██║██║  ██║███████║\n'
        f'  ╚════██║██║   ██║██║  ██║██╔══██║\n'
        f'  ███████║╚██████╔╝██████╔╝██║  ██║\n'
        f'  ╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝{c["reset"]}\n'
        f'{c["light"]}  S O D A - O S I N T{c["reset"]}\n'
        f'{c["muted"]}  Public-source intelligence • C++ engine • uv{c["reset"]}'
    )

def load_catalog() -> dict:
    with CATALOG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)
