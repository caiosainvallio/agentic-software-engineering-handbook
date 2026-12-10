"""Uma correção que conserva a interface e rejeita unidades desconhecidas."""
from functools import lru_cache


@lru_cache(maxsize=64)
def converter(valor, unidade):
    if unidade == "centavo":
        return valor
    if unidade == "real":
        return 100 * valor
    raise ValueError("unidade desconhecida")


def ler(registro):
    return converter(registro["valor"], registro.get("unidade", "centavo"))
