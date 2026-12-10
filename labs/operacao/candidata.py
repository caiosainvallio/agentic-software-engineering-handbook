"""Versão de ensaio que passa nas vendas positivas. Compare com o contrato P1."""


def centavos(item):
    v = item["valor"]
    u = item.get("unidade", "centavo")
    if type(v) is not int or u not in ("centavo", "real"):
        raise ValueError("evento inválido")
    return abs(v * 100) if u == "real" else v
