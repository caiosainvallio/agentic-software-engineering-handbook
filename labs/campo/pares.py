"""Leitura descritiva de pares planejados. Ausência de seguimento permanece visível."""

import argparse
import json
from pathlib import Path


def analisar(d):
    tarefas = d["tarefas"]
    if not tarefas or len(set(tarefas)) != len(tarefas):
        raise ValueError("plano inválido")
    if type(d["janela_dias"]) is not int or d["janela_dias"] <= 0:
        raise ValueError("janela inválida")
    mapa = {}
    for r in d["linhas"]:
        k = (r["tarefa"], r["condicao"])
        if k in mapa or k[0] not in tarefas or k[1] not in ("A", "B"):
            raise ValueError("chave repetida ou fora do plano")
        for campo in ("inicial", "posterior"):
            v = r[campo]
            if v is not None and (type(v) is not int or v < 0):
                raise ValueError("minutos inválidos")
        if any(type(r[c]) is not bool for c in ("aceita", "critica")) or (
            r["reaberta"] is not None and type(r["reaberta"]) is not bool
        ):
            raise ValueError("indicadores inválidos")
        if r["reaberta"] and not r["aceita"]:
            raise ValueError("reabertura sem aceite")
        mapa[k] = r

    def custo(r):
        if r["inicial"] is None or r["posterior"] is None:
            return None
        return r["inicial"] + r["posterior"]

    def classe(t):
        a, b = (mapa.get((t, c)) for c in "AB")
        if not a or not b:
            return "inconclusivo"
        if a["critica"] or b["critica"]:
            return "critica"
        if a["aceita"] != b["aceita"]:
            return "ganho" if b["aceita"] else "perda"
        if not a["aceita"]:
            return "ambas recusadas"
        x, y = custo(a), custo(b)
        if x is None or y is None or None in (a["reaberta"], b["reaberta"]):
            return "inconclusivo"
        if a["reaberta"] != b["reaberta"]:
            return "perda" if b["reaberta"] else "ganho"
        return "ganho" if y < x else "perda" if y > x else "empate"

    resumo = {}
    lacuna = False
    for c in "AB":
        linhas = [r for (_, lado), r in mapa.items() if lado == c]
        aceitas = sum(r["aceita"] for r in linhas)
        observado = sum(
            v for r in linhas for v in (r["inicial"], r["posterior"]) if v is not None
        )
        completo = len(linhas) == len(tarefas) and all(
            custo(r) is not None for r in linhas
        )
        seguidas = [r for r in linhas if r["aceita"] and r["reaberta"] is not None]
        lacuna |= not completo or len(seguidas) != aceitas
        resumo[c] = dict(
            previstas=len(tarefas),
            observadas=len(linhas),
            aceitas=aceitas,
            seguidas=len(seguidas),
            reabertas=sum(r["reaberta"] for r in seguidas),
            minutos_conhecidos=observado,
            por_aceite=observado / aceitas if completo and aceitas else None,
            criticas=sum(r["critica"] for r in linhas),
        )
    decisao = (
        "reter e investigar"
        if any(r["critica"] for r in mapa.values())
        else "evidência incompleta"
        if lacuna
        else "submeter à revisão"
    )
    return dict(
        janela_dias=d["janela_dias"],
        pares={t: classe(t) for t in tarefas},
        condicoes=resumo,
        decisao=decisao,
    )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument(
        "dados", nargs="?", type=Path, default=Path(__file__).with_name("pares.json")
    )
    print(
        json.dumps(
            analisar(json.loads(a.parse_args().dados.read_text())),
            ensure_ascii=False,
            indent=2,
        )
    )
