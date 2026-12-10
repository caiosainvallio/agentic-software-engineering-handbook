"""Regra acordada antes de observar a janela. Avançar libera apenas outro ensaio."""


def decidir(s):
    if s["erros_tecnicos"] or s["divergencias"] or s["controle_ruim"]:
        return "interromper"
    if not s["telemetria"]:
        return "interromper"
    if s["pares"] < 4 or not s["estorno_real"]:
        return "aguardar"
    return "avancar"
