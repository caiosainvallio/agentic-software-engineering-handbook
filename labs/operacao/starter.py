"""Primeira tentativa. Uma execução sem exceção parece suficiente."""


def decidir(s):
    if s["erros_tecnicos"]:
        return "interromper"
    return "avancar"
