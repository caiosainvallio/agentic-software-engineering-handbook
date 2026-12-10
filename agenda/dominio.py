"""Regras R1–R4. Um catálogo representa uma fotografia, sem histórico de revisões."""
from datetime import date
from zoneinfo import ZoneInfo

FUSO = ZoneInfo("America/Sao_Paulo")
VISOES = {"acompanhar": "Acompanhar", "vencidos": "Vencidos", "todos": "Todos"}


def catalogo():
    return [
        {"id": "Z", "prazo": date(2026, 5, 12), "cancelado": False},
        {"id": "A", "prazo": date(2026, 5, 11), "cancelado": False},
        {"id": "S", "prazo": None, "cancelado": False},
        {"id": "C", "prazo": date(2026, 5, 10), "cancelado": True},
        {"id": "F", "prazo": date(2026, 5, 14), "cancelado": False},
    ]


def dia(agora):
    if agora.utcoffset() is None:
        raise ValueError("informe um instante com fuso")
    return agora.astimezone(FUSO).date()


def situacao(item, hoje):
    if item["cancelado"]:
        return "Cancelado"
    if item["prazo"] is None:
        return "Conferir prazo"
    return "Vencido" if item["prazo"] < hoje else "No prazo"


def selecionar(itens, agora, visao):
    if visao not in VISOES:
        raise ValueError("visão desconhecida")
    hoje = dia(agora)
    grupos = {"acompanhar": {"No prazo", "Conferir prazo"}, "vencidos": {"Vencido"}}
    return [i for i in itens if visao == "todos" or situacao(i, hoje) in grupos[visao]]


def vencidos(editais, agora):
    return [i["id"] for i in selecionar(editais, agora, "vencidos")]
