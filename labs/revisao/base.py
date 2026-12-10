def vencidos(editais, agora):
    hoje = agora.date()
    return [i["id"] for i in editais if not i["cancelado"]
            and i["prazo"] and i["prazo"] < hoje]
