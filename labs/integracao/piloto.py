"""L06 S2. Sessões programadas, sem modelo ou serviço permanente."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
from random import Random
import shutil
from tempfile import TemporaryDirectory
from threading import Event
from time import perf_counter
from uuid import uuid4

from labs.campo.pares import comparar_s2
from labs.integracao import concorrencia as l06, matriz
from labs.integracao.quadro import Quadro

TETO = 30  # segundos agregados de ocupação, incluindo integração e espera


def casos(semente):
    rng = Random(semente)
    for i, ordem in enumerate(("ABC", "BCA", "CAB")):
        p2 = rng.randrange(3, 59) * 100
        estorno = -p2 if i == 1 else -rng.randrange(1, 10) * 100
        itens = [("P1", rng.randrange(1, 99)), ("P2", p2),
                 ("P3", rng.randrange(1, 10) * 100 + 17), ("E4", estorno)]
        yield f"lote-{i+1}", ordem, itens[i:] + itens[:i]


def preparar(pasta, itens):
    # Somente dados locais gerados pelo exercício entram na cópia do produtor.
    if (type(itens) is not list or len(itens) != 4 or
            any(type(par) is not tuple or len(par) != 2 or type(par[0]) is not str
                or type(par[1]) is not int for par in itens) or
            set(dict(itens)) != {"P1", "P2", "P3", "E4"}):
        raise ValueError("amostra inválida")
    ponte, parcial = pasta / "produtor", pasta / "leitor"
    matriz.preparar(ponte, "sem")
    fluxo = ponte / "pedidos/fluxo.py"
    with fluxo.open("a", encoding="utf-8") as f:
        f.write(f"\nAMOSTRA = {itens!r}\n")
    shutil.copytree(ponte, parcial)
    shutil.copy(l06.LEITOR, ponte / "pedidos/leitura.py")
    return ponte, parcial, identidade(ponte, parcial)


def identidade(ponte, parcial):
    chave = sha256()
    for raiz in (ponte, parcial):
        for arquivo in sorted((raiz / "pedidos").iterdir()):
            chave.update(sha256(arquivo.read_bytes()).digest())
    return chave.hexdigest()


def integrar(pasta, ponte, parcial, antigo, misto, esperado):
    """Só o integrador monta a proposta e testa a volta no mesmo acervo."""
    junto = pasta / "composicao"
    shutil.copytree(ponte, junto)
    leitor = junto / "pedidos/leitura.py"
    shutil.copy(parcial / "pedidos/leitura.py", leitor)
    antes = [p.read_bytes() for p in (antigo, misto)]
    linhas = [matriz.ler(raiz, db) for db in (antigo, misto) for raiz in (ponte, junto)]
    if linhas[:3] != [esperado] * 3 or linhas[3] == esperado:
        raise ValueError("matriz inesperada")
    diferencas = [p for (p, v), observado in zip(esperado[1:], linhas[3][1:], strict=True)
                  if observado != [p, v]]
    if "P2" not in diferencas or "E4" not in diferencas:
        raise ValueError("contraprova incompleta")
    shutil.copy(ponte / "pedidos/leitura.py", leitor)
    if matriz.ler(junto, misto) != esperado or antes != [p.read_bytes() for p in (antigo, misto)]:
        raise ValueError("retorno inválido")
    return dict(divergencias=diferencas, saldos=[sum(int(v) for _, v in t[1:]) for t in linhas],
                composicao="retida", retorno="ponte")


def rodada(pasta, tarefa, condicao, itens):
    if condicao not in ("A", "B", "C"):
        raise ValueError("condição inválida")
    inicio = perf_counter()
    ponte, parcial, base = preparar(pasta, itens)
    quadro = Quadro(pasta, base)
    antigo, misto = pasta / "antigo.sqlite", pasta / "misto.sqlite"
    esperado = [["pedido", "centavos"]] + [[p, str(v)] for p, v in itens]
    pronto = Event()
    espera = 0
    individual = condicao == "A"

    def reservar(papel, escopo):
        chave = quadro.reservar(base, papel, "individual" if individual else papel, escopo)
        if not chave:
            raise ValueError("tarefa já reservada")
        return chave

    def produzir():
        t = perf_counter()
        chave = reservar("produtor", "formato misto")
        matriz.executar(ponte, "criar", misto, "--formato", "misto")
        registro = dict(json.loads(matriz.executar(ponte, "inspecionar", misto)))["P2"]

        def anunciar():
            quadro.publicar(base, chave, json.dumps(registro), "P2 persistido", "leitor ainda não validado")
            pronto.set()

        if condicao == "C":
            anunciar()
        if matriz.ler(ponte, misto) != esperado:
            raise ValueError("produtor isolado")
        if condicao != "C":
            anunciar()
        return perf_counter() - t

    def ler():
        nonlocal espera
        t = perf_counter()
        chave = reservar("leitor", "legado e P2 recebido")
        matriz.executar(parcial, "criar", antigo, "--formato", "antigo")
        if matriz.ler(parcial, antigo) != esperado:
            raise ValueError("leitor isolado")
        pausa = perf_counter()
        if not pronto.wait(max(0, TETO - (pausa - inicio))):
            raise TimeoutError("sem evidência de P2")
        espera = perf_counter() - pausa
        evento, = quadro.novidades(base, "leitor")
        p2 = json.loads(quadro.conferir(base, evento["seq"])["evidencia"])
        shutil.copy(parcial / "pedidos/leitura.py", parcial / "leitor.py")
        (parcial / "sonda.py").write_text(f"from leitor import centavos\nprint(centavos({p2!r}))\n")
        valor = int(l06.testar(parcial))
        if valor == dict(itens)["P2"]:
            raise ValueError("P2 não reproduzido")
        quadro.publicar(base, chave, f"P2={valor}", "reter", "falta testar a composição")
        fim = perf_counter()
        return fim - t, fim - inicio

    antes = perf_counter()
    if individual:
        produtor = produzir()
        leitor, deteccao = ler()
    else:
        with ThreadPoolExecutor(max_workers=2) as pool:
            a = pool.submit(produzir)
            b = pool.submit(ler)
            try:
                produtor = a.result()
            finally:
                pronto.set()  # também libera a espera se o produtor falhar
            leitor, deteccao = b.result()
    revisao = perf_counter()
    eventos = quadro.novidades(base, "integrador")
    if {r["tarefa"] for r in eventos} != {"produtor", "leitor"}:
        raise ValueError("faltou uma entrega")
    matriz_final = integrar(pasta, ponte, parcial, antigo, misto, esperado)
    quadro.trocar_base(base, identidade(ponte, parcial))
    for r in eventos:
        quadro.conferir(base, r["seq"])
    fim = perf_counter()
    # Conte uma vez a preparação, as duas ocupações e a revisão, sem somar
    # o relógio da dupla mais uma vez ao esforço dos dois participantes.
    esforco = (antes - inicio) + produtor + leitor + (fim - revisao)
    return dict(tarefa=tarefa, condicao=condicao, base=base, deteccao=deteccao,
                aceite=fim-inicio if max(esforco, fim-inicio) <= TETO else None,
                relogio=fim-inicio, esforco=esforco, espera=espera, revisao=fim-revisao,
                duplicacoes=len(eventos)-len({r["tarefa"] for r in eventos}),
                reaberturas=0, falsos_aceites=0, eventos=eventos, **matriz_final)


def piloto(semente):
    plano = list(casos(semente))
    dados = dict(semente=semente, teto=TETO, tipo="simulação", tarefas=[t for t, _, _ in plano], linhas=[])
    for tarefa, ordem, itens in plano:
        for condicao in ordem:
            with TemporaryDirectory() as tmp:
                dados["linhas"].append(rodada(Path(tmp), tarefa, condicao, itens))
    return dados


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--semente", default=None)
    args = parser.parse_args()
    dados = piloto(args.semente or uuid4().hex)
    print(json.dumps(dict(plano=dados, relato=comparar_s2(dados)), ensure_ascii=False, indent=2))
