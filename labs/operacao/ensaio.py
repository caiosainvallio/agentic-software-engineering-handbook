"""Exposição sintética, uma requisição de cada quatro. Relógio em minutos lógicos."""

import argparse
from contextlib import closing
from hashlib import sha256
import json
from pathlib import Path
from runpy import run_path
import sqlite3

HERE = Path(__file__).resolve().parent
ESTAVEL = HERE.parents[1] / "pedidos/leitura.py"
CANDIDATA = HERE / "candidata.py"
# Verdade da carteira fixada por quem conduz, independente de ambos os leitores.
CASOS = [
    ("P1", {"valor": 12}, 12),
    ("P2", {"valor": 12, "unidade": "real"}, 1200),
    ("P3", {"valor": 375}, 375),
    ("E4", {"valor": -2, "unidade": "real"}, -200),
]
MODOS = (
    "incidente",
    "curta",
    "saudavel",
    "sem-estorno",
    "precoce",
    "controle-ruim",
    "sem-sinal",
    "excecao",
    "bytes",
    "ambiente",
    "revisao",
)


def identidade(dados, ambiente, revisao):
    return dict(
        sha256=sha256(dados).hexdigest(),
        ambiente=ambiente,
        revisao=revisao,
        contrato="P1",
        acao="ensaio_local",
    )


def carregar(dados):
    # Só para os arquivos didáticos de confiança. Execute os mesmos bytes conferidos.
    ns = {}
    exec(compile(dados, "<leitor conferido>", "exec"), ns)
    return ns["centavos"]


def abrir(p):
    return sqlite3.connect(
        (p / "operacao.sqlite").resolve().as_uri() + "?mode=rw", uri=True
    )


def preparar(p, dados):
    p.mkdir(parents=True, exist_ok=False)
    (p / "artefato.py").write_bytes(dados)
    (p / "estavel.py").write_bytes(ESTAVEL.read_bytes())
    ler = carregar(dados)
    if [ler(dict(c)) for _, c, _ in CASOS[:3]] != [12, 1200, 375]:
        raise ValueError("pré-verificação falhou")
    aceite = identidade(dados, "bancada", "r2")
    aceite["estavel"] = sha256((p / "estavel.py").read_bytes()).hexdigest()
    (p / "aceite.json").write_text(json.dumps(aceite, indent=2) + "\n")
    with closing(sqlite3.connect(p / "operacao.sqlite")) as db, db:
        db.executescript("""
        CREATE TABLE eventos(t INTEGER, tipo TEXT, detalhe TEXT);
        CREATE TABLE entregas(id TEXT PRIMARY KEY, t INTEGER, rota TEXT, sha TEXT,
                              pedido TEXT, corpo TEXT, esperado INTEGER, valor INTEGER);
        CREATE TABLE reparos(id TEXT PRIMARY KEY, t INTEGER, valor INTEGER);
        CREATE VIEW carteira AS SELECT e.id, e.pedido, coalesce(r.valor,e.valor) AS centavos
          FROM entregas e LEFT JOIN reparos r ON e.id=r.id;
        """)


def observar(fn, corpo):
    try:
        v = fn(dict(corpo))
        return v if type(v) is int else None
    except (ValueError, KeyError):
        return None


def executar(p, politica, modo):
    preparar(
        p,
        (ESTAVEL if modo in ("saudavel", "controle-ruim") else CANDIDATA).read_bytes(),
    )
    if modo == "bytes":
        (p / "artefato.py").write_bytes((p / "artefato.py").read_bytes() + b"\n")
    dados = (p / "artefato.py").read_bytes()
    bom = (p / "estavel.py").read_bytes()
    visto = identidade(
        dados,
        "outra" if modo == "ambiente" else "bancada",
        "r3" if modo == "revisao" else "r2",
    )
    visto["estavel"] = sha256(bom).hexdigest()
    with closing(abrir(p)) as db, db:

        def evento(t, tipo, detalhe):
            db.execute(
                "INSERT INTO eventos VALUES(?,?,?)",
                (t, tipo, json.dumps(detalhe, sort_keys=True)),
            )

        if visto != json.loads((p / "aceite.json").read_text()):
            evento(0, "reter", visto)
            return "reter"
        novo, antigo = carregar(dados), carregar(bom)
        evento(0, "iniciar", visto)
        entradas = list(CASOS)
        if modo == "curta":
            entradas = entradas[:2]
        if modo == "sem-estorno":
            entradas[-1] = entradas[0]
        if modo == "precoce":
            entradas.reverse()
        s = dict(
            pares=0,
            erros_tecnicos=0,
            divergencias=0,
            controle_ruim=0,
            estorno_real=False,
            telemetria=True,
        )
        for i, (pedido, corpo, esperado) in enumerate(entradas, 1):
            t = 2 * i
            # Um pedido exposto e três atendidos pela versão estável em cada lote.
            # A leitura pareada de sombra não grava entrega.
            sombra = observar(antigo, corpo)
            if modo == "controle-ruim":
                sombra = 0
            valor = observar(novo, {} if modo == "excecao" else corpo)
            for j in range(4):
                exposto = j == 0
                db.execute(
                    "INSERT INTO entregas VALUES(?,?,?,?,?,?,?,?)",
                    (
                        f"{i}-{j}",
                        t,
                        "nova" if exposto else "estavel",
                        visto["sha256" if exposto else "estavel"],
                        pedido,
                        json.dumps(corpo),
                        esperado,
                        valor if exposto else observar(antigo, corpo),
                    ),
                )
            s["pares"] += 1
            s["erros_tecnicos"] += int(valor is None)
            s["divergencias"] += int(valor is not None and valor != esperado)
            s["controle_ruim"] += int(sombra != esperado)
            s["estorno_real"] |= corpo.get("unidade") == "real" and esperado < 0
            s["telemetria"] = modo != "sem-sinal"
            decisao = politica(dict(s))
            if decisao not in {"interromper", "aguardar", "avancar"}:
                raise ValueError(decisao)
            evento(t, "janela", dict(**s, decisao=decisao, sombra=sombra))
            db.commit()
            if decisao != "aguardar":
                break
        evento(
            t + 1,
            decisao,
            dict(
                rota="estavel"
                if decisao == "interromper"
                else "sem ampliacao automatica"
            ),
        )
        if decisao == "interromper":
            # Tráfego posterior de prova, separado do denominador da exposição.
            evento(
                t + 1,
                "sonda",
                dict(sha=visto["estavel"], valor=observar(antigo, CASOS[-1][1])),
            )
        return decisao


def recuperar(p):
    # Apenas divergências monetárias com controle íntegro têm plano de reparo autorizado neste exercício.
    dados = (p / "estavel.py").read_bytes()
    if (
        sha256(dados).hexdigest()
        != json.loads((p / "aceite.json").read_text())["estavel"]
    ):
        raise ValueError("retorno alterado")
    ler = carregar(dados)
    with closing(abrir(p)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        parada = db.execute("SELECT t FROM eventos WHERE tipo='interromper'").fetchone()
        ultima = db.execute(
            "SELECT detalhe FROM eventos WHERE tipo='janela' ORDER BY t DESC LIMIT 1"
        ).fetchone()
        if not parada or not ultima:
            raise ValueError("sem interrupção confirmada")
        s = json.loads(ultima[0])
        if (
            s["controle_ruim"]
            or not s["telemetria"]
            or s["erros_tecnicos"]
            or not s["divergencias"]
        ):
            raise ValueError("exige investigação específica")
        t = parada[0]

        # A leitura usada pelo consumidor antigo consulta a projeção efetiva.
        def pendentes():
            return db.execute("""SELECT e.id,e.corpo,e.esperado FROM entregas e JOIN carteira c
                ON c.id=e.id WHERE c.centavos IS NOT e.esperado ORDER BY e.id""").fetchall()

        if db.execute("SELECT 1 FROM eventos WHERE tipo='conferir'").fetchone():
            if pendentes():
                raise ValueError("nova divergência")
            return 0
        erros = pendentes()
        for pedido, corpo, esperado in erros:
            if observar(ler, json.loads(corpo)) != esperado:
                raise ValueError("versão anterior incompatível")
        db.execute(
            "INSERT INTO eventos VALUES(?,?,?)",
            (t + 1, "reler", json.dumps([r[0] for r in erros])),
        )
        for chave, _, valor in erros:
            db.execute("INSERT INTO reparos VALUES(?,?,?)", (chave, t + 2, valor))
        if pendentes():
            raise ValueError("reparo incompleto")
        db.execute("INSERT INTO eventos VALUES(?,?,?)", (t + 3, "conferir", "0"))
        return len(erros)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("pasta", type=Path)
    op = a.add_mutually_exclusive_group(required=True)
    op.add_argument("--politica", type=Path)
    op.add_argument("--recuperar", action="store_true")
    op.add_argument("--ler", action="store_true")
    a.add_argument("--modo", choices=MODOS, default="incidente")
    x = a.parse_args()
    if x.recuperar:
        print("Reparos novos", recuperar(x.pasta))
    elif x.ler:
        with closing(abrir(x.pasta)) as db:
            for tabela in ("eventos", "carteira", "reparos"):
                print(tabela, *db.execute("SELECT * FROM " + tabela), sep="\n")
    else:
        print(executar(x.pasta, run_path(str(x.politica))["decidir"], x.modo))
