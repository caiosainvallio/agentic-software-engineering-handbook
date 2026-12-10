"""Primeira tentativa. Confia na ausência de confirmação local."""


def decidir(s):
    return "confirmar" if s["confirmado_local"] else "enviar"
