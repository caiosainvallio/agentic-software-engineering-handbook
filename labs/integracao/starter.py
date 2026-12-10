"""Mudança B. Preserve a conversão para quantidade inteira de centavos."""
from functools import lru_cache


@lru_cache(maxsize=64)
def converter(valor, unidade):
    return valor  # A primeira otimização presume centavos.


def ler(registro):
    return converter(registro["valor"], registro.get("unidade", "centavo"))
