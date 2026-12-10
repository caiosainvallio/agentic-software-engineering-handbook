"""Fronteira pública do consumidor. A saída é sempre um inteiro em centavos."""


def centavos(item):
    valor = item["valor"]
    unidade = item.get("unidade", "centavo")
    if type(valor) is not int:
        raise ValueError("valor inteiro obrigatório")
    if unidade == "real":
        return valor * 100
    if unidade == "centavo":
        return valor
    raise ValueError("unidade desconhecida")
