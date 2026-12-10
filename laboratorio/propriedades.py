"""Sondas de invariância complementares aos cinco exemplos do aceite."""
import argparse
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from runpy import run_path


def sondar(f):
    contagens = {k: [0, 0] for k in ("representação", "ordem", "cancelamento", "preservação")}

    def medir(nome, ok):
        contagens[nome][0] += int(ok)
        contagens[nome][1] += 1

    for ano, mes in [(2018, 1), (2026, 5)]:
        base = datetime(ano, mes, 13, tzinfo=timezone.utc)
        for minuto in range(-60, 301, 15):
            t = base + timedelta(minutes=minuto)
            itens = [dict(id=k, prazo=date(ano, mes, d), cancelado=False)
                     for k, d in [("Z", 11), ("A", 12)]]
            entrada = deepcopy(itens)
            ids = f(entrada, t)
            medir("preservação", entrada == itens)
            for h in (-4, 3):
                outro = t.astimezone(timezone(timedelta(hours=h)))
                medir("representação", ids == f(deepcopy(itens), outro))
            medir("ordem", ids[::-1] == f(deepcopy(itens[::-1]), t))
            extra = dict(id="C", prazo=date(ano, mes, 10), cancelado=True)
            medir("cancelamento", ids == f(deepcopy(itens) + [extra], t))
    return contagens


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("arquivo", type=Path)
    resultados = sondar(run_path(str(p.parse_args().arquivo))["vencidos"])
    for nome, (n, total) in resultados.items():
        print(f"{nome} {n}/{total}")
    raise SystemExit(int(any(n != total for n, total in resultados.values())))
