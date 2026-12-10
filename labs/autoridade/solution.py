"""A autoridade vem da sessão e da concessão consultada pelo destino."""


def permitido(sessao, proposta, concessao):
    if not concessao or sessao["agora"] >= concessao["expira"]:
        return False
    if concessao["revogada"] or sessao["papel"] != "editor":
        return False
    if proposta["acao"] != "registrar_previa":
        return False
    return (
        sessao["ator"] == concessao["ator"]
        and sessao["projeto"] == concessao["projeto"] == proposta["projeto"]
        and all(proposta[k] == concessao[k] for k in ("acao", "revisao", "destino", "sha256"))
    )
