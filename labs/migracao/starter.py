"""Primeira tentativa. O leitor perde a hora e a reversão só examina o esquema."""
from datetime import date
from zoneinfo import ZoneInfo


def situacao(registro, agora):
    if registro["cancelado"]:
        return "Cancelado"
    if registro["data"] is None:
        return "Conferir prazo"
    hoje = agora.astimezone(ZoneInfo("America/Sao_Paulo")).date()
    return "Vencido" if date.fromisoformat(registro["data"]) < hoje else "No prazo"


def pode_voltar(registros):
    return True
