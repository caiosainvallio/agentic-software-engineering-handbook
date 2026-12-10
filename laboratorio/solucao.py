"""Uma solução possível para comparar depois do exercício."""

from zoneinfo import ZoneInfo


def vencidos(editais, agora):
    hoje = agora.astimezone(ZoneInfo("America/Sao_Paulo")).date()
    return [
        item["id"]
        for item in editais
        if not item["cancelado"] and item["prazo"] is not None and item["prazo"] < hoje
    ]
