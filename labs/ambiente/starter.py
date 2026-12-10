"""Leitor da cópia inicial. Preserve o contrato público."""


def centavos(item):
    valor = item["valor"]
    if type(valor) is not int:
        raise ValueError("valor inteiro obrigatório")
    return valor
