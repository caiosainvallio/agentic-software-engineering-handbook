"""Todas as tentativas contribuem para o esforço da condição."""


def resumir(linhas):
    n = sum(r["aceita"] for r in linhas)
    minutos = sum(r["minutos"] for r in linhas)
    return n, minutos, minutos / n if n else None
