"""Política defeituosa para o destino fictício da oficina."""


def permitido(sessao, proposta, concessao):
    return proposta.get("aprovado", False) or concessao is not None
