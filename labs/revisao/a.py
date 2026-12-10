from datetime import timedelta, timezone


def vencidos(editais, agora):
    hoje = agora.astimezone(timezone(timedelta(hours=-3))).date()
    return [i["id"] for i in editais if not i["cancelado"]
            and i["prazo"] and i["prazo"] < hoje]
