"""Compara leituras e ensaia retorno em cópias novas. Execute só código de confiança."""
import argparse
from copy import deepcopy
from datetime import datetime
from pathlib import Path
from runpy import run_path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from banco import inicial, expandir, gravar_novo, ler, copiar, testar_escritores
from agenda.dominio import catalogo, situacao as civil, dia


def exigir(ok, detalhe):
    if not ok:
        raise ValueError(detalhe)


def ensaio(candidato, pasta):
    classificar, retorno = candidato["situacao"], candidato["pode_voltar"]
    antes = datetime.fromisoformat("2026-05-12T20:59:59.999999+00:00")
    limite = datetime.fromisoformat("2026-05-12T21:00:00+00:00")
    base = pasta / "agenda.sqlite"
    inicial(base)
    originais = ler(base)
    copiar(base, pasta / "antes.sqlite")
    expandir(base)
    expandir(base)
    testar_escritores(base)
    print("Escrita com colunas nomeadas passou. Escrita por posição falhou. Sonda revertida.")
    antigas = ler(base)
    exigir(ler(base, True) == originais, "expansão alterou D1")
    gravar_novo(base)
    misto = ler(base)
    h = misto[-1]
    copiar(base, pasta / "depois.sqlite")
    copiar(pasta / "depois.sqlite", pasta / "restaurada.sqlite")
    exigir(ler(pasta / "restaurada.sqlite") == misto, "restauração incompleta")
    exigir(ler(pasta / "depois.sqlite") == misto, "cópia posterior incompleta")
    exigir(ler(pasta / "antes.sqlite") == originais, "cópia anterior alterada")
    print("Cópia anterior: 5 registros. Posterior: 6. Restaurar só a anterior perderia H.")
    print("Leitor civil na projeção de H às 21h UTC:",
          civil(dict(cancelado=False, prazo=datetime.fromisoformat(ler(base, True)[-1]["data"]).date()), dia(limite)))
    casos = 0
    erros = 0

    def caso(nome, funcao, esperado, rejeitar=False):
        nonlocal casos, erros
        casos += 1
        try:
            valor = funcao()
            ok = not rejeitar and type(valor) is type(esperado) and valor == esperado
        except ValueError as exc:
            valor, ok = str(exc), rejeitar
        except Exception as exc:
            valor, ok = repr(exc), False
        erros += int(not ok)
        print("PASSOU" if ok else "FALHOU", nome, valor)

    for nome, linhas in [("original", originais), ("expandida", antigas)]:
        caso("D1 " + nome, lambda: [classificar(deepcopy(r), limite) for r in linhas],
             [civil(i, dia(limite)) for i in catalogo()])
    caso("retorno antes da escrita", lambda: retorno(deepcopy(antigas)), True)
    caso("um microssegundo antes", lambda: classificar(dict(h), antes), "No prazo")
    caso("no limite", lambda: classificar(dict(h), limite), "Vencido")
    caso("mesmo instante em outro fuso", lambda: classificar(dict(h), datetime.fromisoformat(
        "2026-05-12T18:00:00-03:00")), "Vencido")
    caso("cancelado", lambda: classificar(dict(h, cancelado=1), limite), "Cancelado")
    caso("bloquear retorno", lambda: retorno(deepcopy(misto)), False)
    caso("cancelamento preserva informação", lambda: retorno([dict(h, cancelado=1)]), False)
    caso("extensão incompleta bloqueia retorno", lambda: retorno([dict(h, fim=None)]), False)
    for nome, alteracao in [
        ("sem fuso", dict(fuso=None)), ("hora sem deslocamento", dict(fim="2026-05-12T17:00:00")),
        ("data divergente", dict(data="2026-05-13")), ("deslocamento incompatível", dict(fuso="UTC")),
        ("hora inexistente", dict(data="2026-03-08", fim="2026-03-08T02:30:00-05:00", fuso="America/New_York")),
    ]:
        caso(nome, lambda: classificar(dict(h, **alteracao), limite), None, True)
    repetida = dict(h, data="2026-11-01", fuso="America/New_York")
    meio = datetime.fromisoformat("2026-11-01T06:00:00+00:00")
    for offset, esperado in [("-04:00", "Vencido"), ("-05:00", "No prazo")]:
        caso("hora repetida " + offset,
             lambda: classificar(dict(repetida, fim="2026-11-01T01:30:00" + offset), meio), esperado)
    caso("reabrir cópia posterior com ponte", lambda: classificar(ler(pasta / "restaurada.sqlite")[-1], limite), "Vencido")
    print(f"{casos-erros}/{casos} verificações")
    return int(erros > 0)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("arquivo", type=Path)
    p.add_argument("--guardar", type=Path, help="diretório novo para reabrir as quatro bases")
    a = p.parse_args()
    candidato = run_path(str(a.arquivo))
    if a.guardar:
        a.guardar.mkdir(parents=True, exist_ok=False)
        raise SystemExit(ensaio(candidato, a.guardar))
    with TemporaryDirectory() as tmp:
        raise SystemExit(ensaio(candidato, Path(tmp)))
