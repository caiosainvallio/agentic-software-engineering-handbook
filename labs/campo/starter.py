"""Primeira análise. Encontre a seleção que distorce o denominador."""


def resumir(linhas):
    aceitas = [r for r in linhas if r["aceita"]]
    minutos = sum(r["minutos"] for r in aceitas)
    return len(aceitas), minutos, minutos / len(aceitas) if aceitas else None
