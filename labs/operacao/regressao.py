"""Reabra a decisão de aceite usando um estorno explícito e sua forma antiga."""

import argparse
from pathlib import Path
from runpy import run_path


def verificar(ler):
    casos = [
        ({"valor": 12, "unidade": "real"}, 1200),
        ({"valor": -200}, -200),
        ({"valor": -2, "unidade": "real"}, -200),
        ({"valor": -7, "unidade": "real"}, -700),
    ]
    erros = 0
    for corpo, esperado in casos:
        valor = ler(dict(corpo))
        ok = type(valor) is int and valor == esperado
        erros += int(not ok)
        print("PASSOU" if ok else "FALHOU", corpo, valor, "esperado", esperado)
    print(f"{len(casos)-erros}/{len(casos)} conversões")
    return int(erros > 0)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("leitor", type=Path)
    raise SystemExit(verificar(run_path(str(a.parse_args().leitor))["centavos"]))
