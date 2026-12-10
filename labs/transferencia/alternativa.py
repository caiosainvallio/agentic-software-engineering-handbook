"""Outra implementação válida. Confronta cada ocorrência com as exceções."""

from expansao import expandir, ordenar


def painel(base):
    ativas = []
    for r in expandir(base):
        if any(
            c["serie"] == r["serie"] and c["data"] == r["origem"]
            for c in base["cancelamentos"]
        ):
            continue
        ativas.append(r)
    return ordenar(ativas)


def portaria(base):
    return list(painel(base))
