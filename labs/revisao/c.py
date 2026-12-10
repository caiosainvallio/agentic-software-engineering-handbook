from zoneinfo import ZoneInfo


def vencidos(editais, agora):
    hoje = agora.astimezone(ZoneInfo("America/Sao_Paulo")).date()
    return sorted(i["id"] for i in editais if not i["cancelado"]
                  and i["prazo"] and i["prazo"] < hoje)
