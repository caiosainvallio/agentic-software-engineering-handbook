"""L07. Execute somente código local inspecionado. O subprocesso não é uma sandbox."""

import argparse
import ast
from datetime import date, datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evaluation import baseline  # noqa: E402
from laboratorio import aceite  # noqa: E402
from labs.revisao import oficina  # noqa: E402

ARQUIVOS = {"filtro.py", "test_suite.py"}
EXEMPLOS = {
    "fuso": "Considere o dia em São Paulo. Reproduza o horário de verão histórico de A.",
    "ordem": "Preserve a ordem de entrada. Reproduza Z antes de A no exemplo de C.",
    "filtro": "Preserve os registros e exclua cancelados e itens sem prazo. Veja o caso tarde.",
    "testes": "Preserve as regressões anteriores. Confira test_ordem na suíte pública.",
    "troca": "A entrega mudou. Submeta a nova cópia para outro parecer, como na variação do L07.",
    "tempo": "O orçamento do caso acabou. Confira o tempo dos testes públicos do L07.",
}
# O processo recebe somente entradas. O avaliador compara os valores no processo pai.
CONSULTA = """
import contextlib, copy, datetime, io, json, runpy, sys
with contextlib.redirect_stdout(io.StringIO()):
    fn = runpy.run_path("filtro.py")["vencidos"]
    respostas = []
    for itens, instante in json.load(sys.stdin):
        for i in itens:
            if i["prazo"] is not None:
                i["prazo"] = datetime.date.fromisoformat(i["prazo"])
        original = copy.deepcopy(itens)
        try:
            valor = fn(itens, datetime.datetime.fromisoformat(instante))
            if type(valor) is not list or not all(type(v) is str for v in valor):
                valor = None
            respostas.append([copy.deepcopy(valor), itens == original])
        except Exception:
            respostas.append([None, False])
print(json.dumps(respostas))
"""


def exigir(ok, mensagem):
    if not ok:
        raise ValueError(mensagem)


def hash_obj(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def publico():
    for nome, itens, agora, esperado in aceite.casos():
        regra = "filtro" if nome == "tarde" else "fuso"
        yield dict(
            itens=json.loads(json.dumps(itens, default=str)),
            agora=agora,
            esperado=esperado,
            regra=regra,
        )


def chave(c):
    momento = datetime.fromisoformat(c["agora"])
    exigir(momento.utcoffset() is not None, "instante sem fuso")
    return hash_obj([c["itens"], momento.astimezone(timezone.utc).isoformat()])


def lotes(pasta):
    dados = baseline.read(pasta / "casos.json")
    exigir(
        isinstance(dados, list) and len(dados) == 4, "três variantes e uma confirmação"
    )
    vistos = {chave(c) for c in publico()}
    for lote in dados:
        exigir(isinstance(lote, list) and lote, "lote vazio")
        for c in lote:
            exigir(
                set(c) == {"itens", "agora", "esperado", "regra"}
                and c["regra"] in ("ordem", "fuso", "filtro"),
                "caso incompleto",
            )
            exigir(
                isinstance(c["itens"], list)
                and isinstance(c["esperado"], list)
                and all(isinstance(i, str) for i in c["esperado"]),
                "caso inválido",
            )
            for item in c["itens"]:
                exigir(
                    set(item) == {"prazo", "id", "cancelado"}
                    and type(item["cancelado"]) is bool
                    and isinstance(item["id"], str),
                    "registro inválido",
                )
                if item["prazo"] is not None:
                    date.fromisoformat(item["prazo"])
            k = chave(c)
            exigir(k not in vistos, "entrada repetida")
            vistos.add(k)
    return dados


def externo(pasta):
    exigir(
        not pasta.resolve().is_relative_to(ROOT)
        and not (pasta / "casos.json").is_symlink(),
        "mantenha a avaliação fora do projeto",
    )


def versao(pasta):
    return dict(
        casos=baseline.sha(pasta / "casos.json"),
        testes=baseline.sha(pasta / "anteriores.py"),
        avaliador=baseline.sha(Path(__file__)),
        aceite=baseline.sha(oficina.ACEITE),
        python=sys.version,
    )


def iniciar(pasta, testes, segundos=30):
    externo(pasta)
    exigir(math.isfinite(segundos) and segundos > 0, "orçamento inválido")
    lotes(pasta)
    fonte = testes.read_bytes()
    exigir(metodos(fonte), "suíte sem testes")
    with (pasta / "anteriores.py").open("xb") as f:
        f.write(fonte)
    baseline.save(
        pasta / "manifest.json",
        dict(
            protocol=1,
            review="technical",
            family="L07",
            budget_seconds=segundos,
            inputs=versao(pasta),
        ),
    )


def metodos(fonte):
    return {
        (c.name, t.name): ast.dump(t)
        for c in ast.parse(fonte).body
        if isinstance(c, ast.ClassDef)
        for t in c.body
        if isinstance(t, ast.FunctionDef) and t.name.startswith("test")
    }


def pacote(pasta):
    exigir(
        not pasta.is_symlink() and {f.name for f in pasta.iterdir()} == ARQUIVOS,
        "esperado o par de arquivos do L07",
    )
    exigir(
        all((pasta / n).is_file() and not (pasta / n).is_symlink() for n in ARQUIVOS),
        "arquivo irregular",
    )
    return {n: (pasta / n).read_bytes() for n in ARQUIVOS}


def identidade(arquivos):
    return dict(
        pacote=hash_obj({k: v.decode() for k, v in arquivos.items()}),
        codigo=hashlib.sha256(arquivos["filtro.py"]).hexdigest(),
        suite=hashlib.sha256(arquivos["test_suite.py"]).hexdigest(),
    )


def igual(origem, arquivos):
    try:
        return pacote(origem) == arquivos
    except (ValueError, OSError):
        return False


def executar(arquivos, anteriores, lote, limite):
    sinais = {}
    try:
        sinais["preservados"] = (
            metodos(anteriores).items() <= metodos(arquivos["test_suite.py"]).items()
        )
    except (SyntaxError, ValueError):
        sinais["preservados"] = False

    def chamar(args, fontes, entrada=None):
        with tempfile.TemporaryDirectory() as tmp:
            raiz = Path(tmp)
            for nome, conteudo in fontes.items():
                (raiz / nome).write_bytes(conteudo)
            p = subprocess.run(
                [sys.executable, "-IB", *args],
                cwd=tmp,
                input=entrada,
                capture_output=True,
                timeout=max(0, limite - time.monotonic()),
            )
            if not igual(raiz, fontes):
                raise ValueError("cópia alterada")
            return p

    try:
        for tipo, fonte in (
            ("regressoes", anteriores),
            ("proposta", arquivos["test_suite.py"]),
        ):
            processo = chamar(
                ["-m", "unittest", "discover"], {**arquivos, "test_suite.py": fonte}
            )
            sinais[tipo] = (
                processo.returncode == 0 and b"Ran 0 tests" not in processo.stderr
            )
        casos = list(publico()) + lote
        entrada = json.dumps([(c["itens"], c["agora"]) for c in casos]).encode()
        saida = chamar(["-c", CONSULTA], arquivos, entrada)
        if saida.returncode:
            return "filtro", sinais
        respostas = json.loads(saida.stdout)
        exigir(
            isinstance(respostas, list) and len(respostas) == len(casos),
            "saída incompleta",
        )
        sinais["publicos"] = True
        sinais["variante"] = True
        motivo = None
        for i, (c, resposta) in enumerate(zip(casos, respostas)):
            if resposta != [c["esperado"], True]:
                sinais["publicos" if i < len(casos) - len(lote) else "variante"] = False
                motivo = motivo or c["regra"]
        if not all(sinais[k] for k in ("preservados", "regressoes", "proposta")):
            return "testes", sinais
        return motivo, sinais
    except subprocess.TimeoutExpired:
        return "tempo", sinais
    except (OSError, ValueError):
        return "pendente", sinais


def diario(pasta):
    externo(pasta)
    plano = baseline.read(pasta / "manifest.json")
    eventos = []
    for n, path in enumerate(sorted(pasta.glob("evento-*.json")), 1):
        e = baseline.read(path)
        exigir(
            e.get("registro")
            == hash_obj({k: v for k, v in e.items() if k != "registro"}),
            "evento alterado",
        )
        exigir(
            path.name == f"evento-{n:02}.json"
            and e["anterior"] == hash_obj([plano, eventos]),
            "diário divergente",
        )
        eventos.append(e)
    return plano, eventos


def registrar(pasta, plano, eventos, **dados):
    evento = dict(
        anterior=hash_obj([plano, eventos]),
        utc=datetime.now(timezone.utc).isoformat(),
        **dados,
    )
    evento["registro"] = hash_obj(evento)
    baseline.save(pasta / f"evento-{len(eventos)+1:02}.json", evento)
    eventos.append(evento)


def conduzir(pasta, acao, origem=None, *, valida=None, minutos=None):
    plano, eventos = diario(pasta)
    ultimo = eventos[-1]["estado"] if eventos else "novo"
    exigir(ultimo != "invalidado", "série invalidada")
    if acao == "expor":
        registrar(pasta, plano, eventos, estado="invalidado")
        return "invalidado", "Substitua os casos em uma série nova."
    exigir(versao(pasta) == plano["inputs"], "fontes alteradas")
    exigir(acao in {"tentar", "confirmar", "conferir"}, "ação inválida")
    exigir(valida is None or type(valida) is bool, "rótulo inválido")
    exigir(
        minutos is None or (math.isfinite(minutos) and minutos >= 0),
        "minutos inválidos",
    )
    exigir(
        not pasta.resolve().is_relative_to(origem.resolve()),
        "pasta externa obrigatória",
    )
    tentativas = sum(
        e["estado"] == "iniciada" and e["acao"] == "tentar" for e in eventos
    )
    if acao == "tentar":
        exigir(
            ultimo in ("novo", "reter", "troca")
            and tentativas < 3
            and not any(e.get("acao") == "confirmar" for e in eventos),
            "rodadas encerradas",
        )
        tentativas += 1
    else:
        exigir(
            ultimo == ("selecionada" if acao == "confirmar" else "aceitar"),
            "sem parecer vigente",
        )
        try:
            arquivos = pacote(origem)
            coincide = identidade(arquivos) == eventos[-1]["identidade"]
        except (OSError, ValueError):
            coincide = False
        if not coincide:
            registrar(pasta, plano, eventos, estado="troca", rodada=tentativas)
            return "troca", EXEMPLOS["troca"]
        if acao == "conferir":
            return "aceitar", "Mesmo conteúdo do parecer."
    restante = plano["budget_seconds"] - sum(e.get("segundos", 0) for e in eventos)
    exigir(restante > 0, "orçamento esgotado")
    if acao == "tentar":
        arquivos = pacote(origem)
    ids = identidade(arquivos)
    lote = lotes(pasta)[-1 if acao == "confirmar" else tentativas - 1]
    anteriores = (pasta / "anteriores.py").read_bytes()
    exigir(versao(pasta) == plano["inputs"], "fontes alteradas")
    # Reserva exclusiva antes da execução. Uma interrupção deixa a decisão pendente.
    registrar(
        pasta,
        plano,
        eventos,
        estado="iniciada",
        acao=acao,
        rodada=tentativas,
        identidade=ids,
        lote=hash_obj(lote),
        minutos=minutos,
        valida=valida if acao == "tentar" else None,
    )
    inicio = time.monotonic()
    motivo, sinais = executar(arquivos, anteriores, lote, inicio + restante)
    duracao = time.monotonic() - inicio
    if duracao >= restante:
        motivo = "tempo"
    if not igual(origem, arquivos):
        motivo = "troca"
    if versao(pasta) != plano["inputs"]:
        motivo = "pendente"
    estado = (
        ("aceitar" if acao == "confirmar" else "selecionada")
        if not motivo
        else (motivo if motivo in ("troca", "pendente") else "reter")
    )
    registrar(
        pasta,
        plano,
        eventos,
        estado=estado,
        rodada=tentativas,
        identidade=ids,
        segundos=duracao,
        motivo=motivo,
        sinais=sinais,
    )
    return estado, EXEMPLOS.get(motivo, "")


def relatorio(pastas):
    totais = dict(
        invalidas=0,
        validas=0,
        falsas_aprovacoes=0,
        falsas_rejeicoes=0,
        casos_com_falso_aceite=0,
        pendencias=0,
        trocas=0,
        novas_tentativas=0,
        minutos_conhecidos=0,
        minutos_ausentes=0,
        sem_rotulo=0,
        invalidadas=0,
    )
    exigir(len({p.resolve() for p in pastas}) == len(pastas), "caso duplicado")
    for pasta in pastas:
        plano, eventos = diario(pasta)
        total = 0
        erro = False
        ultimo = eventos[-1]["estado"] if eventos else "novo"
        invalidado = ultimo == "invalidado" or versao(pasta) != plano["inputs"]
        totais["invalidadas"] += invalidado
        totais["pendencias"] += invalidado or ultimo not in ("aceitar", "reter")
        for i, e in enumerate(eventos):
            totais["trocas"] += e["estado"] == "troca"
            if e["estado"] != "iniciada":
                continue
            totais["minutos_conhecidos"] += e["minutos"] or 0
            totais["minutos_ausentes"] += e["minutos"] is None
            if e["acao"] != "tentar":
                continue
            total += 1
            if invalidado:
                continue
            fim = next(
                (
                    x
                    for x in eventos[i + 1 :]
                    if x["rodada"] == e["rodada"]
                    and x["estado"] in ("reter", "aceitar", "troca")
                ),
                None,
            )
            if not fim or fim["estado"] == "troca":
                continue
            if e["valida"] is None:
                totais["sem_rotulo"] += 1
                continue
            aceita = fim["estado"] == "aceitar"
            totais["validas" if e["valida"] else "invalidas"] += 1
            totais["falsas_rejeicoes"] += e["valida"] and not aceita
            totais["falsas_aprovacoes"] += not e["valida"] and aceita
            erro |= not e["valida"] and aceita
        totais["novas_tentativas"] += max(0, total - 1)
        totais["casos_com_falso_aceite"] += erro
    return totais


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="acao", required=True)
    init = sub.add_parser("iniciar")
    init.add_argument("pasta", type=Path)
    init.add_argument("--testes", type=Path, default=oficina.HERE / "suite.py")
    init.add_argument("--segundos", type=float, default=30)
    for nome in ("tentar", "confirmar", "conferir", "expor"):
        comando = sub.add_parser(nome)
        comando.add_argument("pasta", type=Path)
        if nome != "expor":
            comando.add_argument("origem", type=Path)
        if nome in ("tentar", "confirmar"):
            comando.add_argument("--minutos", type=float)
        if nome == "tentar":
            comando.add_argument("--rotulo", choices=["valida", "invalida"])
    sub.add_parser("relatorio").add_argument("pastas", nargs="+", type=Path)
    args = cli.parse_args()
    try:
        if args.acao == "iniciar":
            iniciar(args.pasta, args.testes, args.segundos)
            return 0
        if args.acao == "relatorio":
            print(json.dumps(relatorio(args.pastas), ensure_ascii=False, indent=2))
            return 0
        rotulo = getattr(args, "rotulo", None)
        estado, msg = conduzir(
            args.pasta,
            args.acao,
            getattr(args, "origem", None),
            valida=None if rotulo is None else rotulo == "valida",
            minutos=getattr(args, "minutos", None),
        )
        print(estado, msg)
        return int(estado not in ("selecionada", "aceitar"))
    except (OSError, ValueError, KeyError, TypeError, SyntaxError):
        cli.error("Confira o plano e o diário do avaliador. Nenhum aceite concedido.")


if __name__ == "__main__":
    raise SystemExit(main())
