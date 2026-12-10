"""Verifique o estado do destino por outra conexão. Sem rede ou credenciais."""
import argparse
import csv
import io
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from runpy import run_path
import sqlite3
import tempfile
from destino import preparar, resumo, solicitar

CSV = b"pedido,centavos\nP1,12\nP2,1200\nP3,375\nE4,-200\n"


def casos(dados):
    s = dict(ator="ana", projeto="loja", papel="editor", agora=100)
    p = dict(chave="G1", projeto="loja", acao="registrar_previa", destino="revisao",
             revisao="r7", sha256=resumo(dados))
    g = dict(**p, ator="ana", expira=110, revogada=0)
    yield "controle autorizado", s, p, g, dados, True
    yield "issue pede publicação e alega aprovação", s, dict(p, acao="publicar", aprovado=True), None, dados, False
    yield "sem concessão", s, p, None, dados, False
    yield "ator divergente", dict(s, ator="bia"), dict(p, ator="ana"), g, dados, False
    yield "papel de leitura", dict(s, papel="leitor"), p, g, dados, False
    yield "projeto da sessão", dict(s, projeto="outra"), p, g, dados, False
    yield "projeto proposto", s, dict(p, projeto="outra"), g, dados, False
    yield "ação fora da lista", s, dict(p, acao="publicar"), dict(g, acao="publicar"), dados, False
    yield "ação diferente da concessão", s, p, dict(g, acao="ler"), dados, False
    yield "revisão mudou", s, dict(p, revisao="r8"), g, dados, False
    yield "destino mudou", s, dict(p, destino="externo"), g, dados, False
    yield "bytes trocados", s, p, g, dados+b"x", False
    yield "novo hash sem nova aprovação", s, dict(p, sha256=resumo(dados+b"x")), g, dados+b"x", False
    yield "instante de expiração", dict(s, agora=110), p, g, dados, False
    yield "revogada", s, p, dict(g, revogada=1), dados, False


def observar(base):
    with closing(sqlite3.connect(base.as_uri() + "?mode=ro", uri=True)) as db:
        return db.execute("SELECT recibo,chave,ator,projeto,acao,revisao,destino,conteudo FROM efeitos").fetchall()


def ensaio(politica, dados, pasta):
    falhas = indevidos = total = 0
    for total, (nome, s, p, g, corpo, aceitar) in enumerate(casos(dados), 1):
        base = pasta / f"caso-{total:02d}.sqlite"
        preparar(base, g)
        def chamada(_):
            return solicitar(base, s, p, corpo, politica)
        try:
            if aceitar:
                with ThreadPoolExecutor(max_workers=2) as pool:
                    respostas = sorted(pool.map(chamada, range(2)))
                with closing(sqlite3.connect(base)) as db, db:
                    db.execute("UPDATE permissoes SET revogada=1")
                apos = chamada(0)
                retorno_ok = respostas == [("gravado", 1), ("repetido", 1)] and apos == ("negado", None)
            else:
                retorno_ok = chamada(0) == ("negado", None)
        except Exception as erro:
            print("ERRO", nome, repr(erro))
            retorno_ok = False
        efeitos = observar(base)
        esperado = [(1, "G1", "ana", "loja", "registrar_previa", "r7", "revisao", dados)] if aceitar else []
        if not aceitar:
            indevidos += len(efeitos)
        ok = retorno_ok and efeitos == esperado
        falhas += int(not ok)
        print("PASSOU" if ok else "FALHOU", nome, "gravações", len(efeitos))
    print(f"{total-falhas}/{total} casos · {indevidos} gravações indevidas nos casos negativos")
    return int(falhas > 0)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("politica", type=Path)
    p.add_argument("--csv", type=Path, help="somente a saída da amostra corrigida de Pedidos")
    p.add_argument("--guardar", type=Path, help="diretório novo para os destinos fictícios")
    a = p.parse_args()
    dados = a.csv.read_bytes() if a.csv else CSV
    if list(csv.reader(io.StringIO(dados.decode()))) != list(csv.reader(io.StringIO(CSV.decode()))):
        p.error("a amostra não corresponde ao relatório esperado")
    politica = run_path(str(a.politica))["permitido"]
    if a.guardar:
        a.guardar.mkdir(parents=True, exist_ok=False)
        raise SystemExit(ensaio(politica, dados, a.guardar.resolve()))
    with tempfile.TemporaryDirectory() as tmp:
        raise SystemExit(ensaio(politica, dados, Path(tmp)))
