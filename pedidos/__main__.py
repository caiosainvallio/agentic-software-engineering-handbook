import argparse
import json
import sqlite3
import sys
from pathlib import Path

from .fluxo import criar, registros, relatorio


def main():
    p = argparse.ArgumentParser(description="Pedidos fictícios. Cada carga exige um arquivo novo.")
    sub = p.add_subparsers(dest="acao", required=True)
    carga = sub.add_parser("criar")
    carga.add_argument("base", type=Path)
    carga.add_argument("--formato", choices=["antigo", "misto"], required=True)
    sub.add_parser("inspecionar").add_argument("base", type=Path)
    ex = sub.add_parser("exportar")
    ex.add_argument("base", type=Path)
    ex.add_argument("--execucao", default="local")
    ex.add_argument("--rastro", type=Path)
    a = p.parse_args()
    try:
        if a.acao == "criar":
            criar(a.base, a.formato)
        elif a.acao == "inspecionar":
            print(json.dumps(registros(a.base), ensure_ascii=False))
        else:
            texto, evidencia = relatorio(a.base, a.execucao)
            if a.rastro:
                with a.rastro.open("x", encoding="utf-8") as f:
                    json.dump(evidencia, f, indent=2, ensure_ascii=False)
            sys.stdout.buffer.write(texto.encode())
    except (OSError, sqlite3.Error, ValueError, KeyError) as erro:
        p.error(str(erro))


if __name__ == "__main__":
    main()
