"""Leitura descritiva de pares planejados. Ausência de seguimento permanece visível."""

import argparse
import json
from math import isfinite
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


def comparar_s2(d):
    """A e B são referências distintas. Uma linha de C serve aos dois pares."""
    tarefas, teto = d["tarefas"], d["teto"]

    def numero(x):
        return type(x) in (int, float) and isfinite(x) and x >= 0

    if not tarefas or len(set(tarefas)) != len(tarefas) or not numero(teto) or not teto:
        raise ValueError("plano S2 inválido")
    mapa, bases = {}, {}
    for r in d["linhas"]:
        t, c = r["tarefa"], r["condicao"]
        if t not in tarefas or c not in ("A", "B", "C") or (t, c) in mapa:
            raise ValueError("chave repetida ou fora do plano")
        if not r["base"] or bases.setdefault(t, r["base"]) != r["base"]:
            raise ValueError("bases diferentes na mesma tarefa")
        for k in ("relogio", "esforco", "espera", "revisao"):
            if not numero(r[k]):
                raise ValueError("tempo inválido")
        for k in ("deteccao", "aceite"):
            if r[k] is not None and (not numero(r[k]) or r[k] > r["relogio"]):
                raise ValueError("evento fora da janela")
        if r["aceite"] is not None and (r["deteccao"] is None or r["deteccao"] > r["aceite"]):
            raise ValueError("aceite sem detecção")
        for k in ("duplicacoes", "reaberturas", "falsos_aceites"):
            if type(r[k]) is not int or r[k] < 0:
                raise ValueError("ocorrências inválidas")
        mapa[t, c] = r

    def delta(t, ref, campo):
        a, c = mapa.get((t, ref)), mapa.get((t, "C"))
        if not a or not c or a[campo] is None or c[campo] is None:
            return None
        return a[campo] - c[campo]

    pares = {t: dict(B_menos_C_deteccao=delta(t, "B", "deteccao"),
                     A_menos_C_aceite=delta(t, "A", "aceite")) for t in tarefas}
    resumo = {}
    for c in "ABC":
        linhas = [r for (_, lado), r in mapa.items() if lado == c]
        resumo[c] = {k: sum(r[k] for r in linhas) for k in
                     ("relogio", "esforco", "espera", "revisao", "duplicacoes",
                      "falsos_aceites", "reaberturas")}
        resumo[c].update(observadas=len(linhas), aceitas=sum(r["aceite"] is not None for r in linhas))
    completo = len(mapa) == 3 * len(tarefas) and all(
        r["aceite"] is not None and max(r["esforco"], r["relogio"]) <= teto
        for r in mapa.values())
    ganho = completo and all(
        sum(p[k] for p in pares.values()) > 0 for k in ("B_menos_C_deteccao", "A_menos_C_aceite"))
    seguro = completo and all(mapa[t, "C"]["falsos_aceites"] <=
                              min(mapa[t, lado]["falsos_aceites"] for lado in "AB") for t in tarefas)
    recomendar = ganho and seguro and d.get("tipo") == "inéditos"
    return dict(pares=pares, condicoes=resumo, completo=completo, ganho=ganho,
                decisao="submeter C à revisão" if recomendar else "manter L06")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument(
        "dados", nargs="?", type=Path, default=Path(__file__).with_name("pares.json")
    )
    a.add_argument("--s2", action="store_true")
    args = a.parse_args()
    dados = json.loads(args.dados.read_text())
    print(
        json.dumps(
            comparar_s2(dados.get("plano", dados)) if args.s2 else analisar(dados),
            ensure_ascii=False,
            indent=2,
        )
    )
