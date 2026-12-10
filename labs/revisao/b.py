from zoneinfo import ZoneInfo


def vencidos(editais, agora):
    hoje = agora.astimezone(ZoneInfo("America/Sao_Paulo")).date()
    resultado = []
    for item in editais:
        if item["cancelado"] or item["prazo"] is None:
            continue
        if hoje > item["prazo"]:
            resultado.append(item["id"])
    return resultado
