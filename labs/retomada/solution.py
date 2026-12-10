"""Política pura. O controlador confere a composição e consulta o destino."""


def decidir(s):
    if not s["consultavel"] or s["recibo"] == "conflito":
        return "conciliar"
    if not s["mesma_base"] or not s["compativel"]:
        return "revisar"
    if not s["vigente"]:
        return "reter"
    if s["recibo"] == "igual":
        return "confirmar"
    if s["confirmado_local"]:
        return "conciliar"
    return "enviar"
