"""Primeira entrega fictícia para revisão."""


def vencidos(editais, agora):
    hoje = agora.date()
    return [
        item["id"]
        for item in editais
        if not item["cancelado"] and item["prazo"] and item["prazo"] < hoje
    ]
