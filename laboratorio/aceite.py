"""Execute apenas implementações locais de confiança. Este processo não isola código."""

import argparse
from copy import deepcopy
from datetime import date, datetime
from pathlib import Path
from runpy import run_path


def casos():
    prazo = date(2026, 5, 12)
    itens = [
        {"id": "Z", "prazo": prazo, "cancelado": False},
        {"id": "C", "prazo": prazo, "cancelado": True},
        {"id": "S", "prazo": None, "cancelado": False},
        {"id": "A", "prazo": date(2026, 5, 11), "cancelado": False},
    ]
    # Resultados fixados pelos exemplos de negócio, sem chamar a lógica do filtro.
    yield "tarde", itens, "2026-05-13T15:00:00+00:00", ["Z", "A"]
    yield "último segundo local", itens, "2026-05-13T02:59:59+00:00", ["A"]
    yield "meia-noite local", itens, "2026-05-13T03:00:00+00:00", ["Z", "A"]
    yield "mesmo instante em outro fuso", itens, "2026-05-12T23:00:00-04:00", ["Z", "A"]
    # Em janeiro de 2018 São Paulo usava horário de verão (UTC−02).
    antigo = [{"id": "H", "prazo": date(2018, 1, 12), "cancelado": False}]
    yield "horário de verão histórico", antigo, "2018-01-13T02:30:00+00:00", ["H"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arquivo", type=Path)
    args = parser.parse_args()
    filtrar = run_path(str(args.arquivo))["vencidos"]
    total = falhas = 0
    for nome, originais, instante, esperado in casos():
        total += 1
        itens = deepcopy(originais)
        try:
            obtido = filtrar(itens, datetime.fromisoformat(instante))
            if obtido != esperado or itens != originais:
                raise ValueError(
                    f"esperado {esperado}, recebido {obtido}, entrada alterada = {itens != originais}"
                )
        except Exception as erro:
            print(f"FALHOU · {nome} · {erro}")
            falhas += 1
        else:
            print(f"PASSOU · {nome}")
    print(f"{total - falhas}/{total} cenários passaram")
    return int(falhas > 0)


if __name__ == "__main__":
    raise SystemExit(main())
