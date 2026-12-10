"""Um processo por tentativa. O destino e a nota sobrevivem separadamente."""

import argparse
import json
import os
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from runpy import run_path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from labs.autoridade.destino import preparar, solicitar, resumo
from labs.autoridade.solution import permitido
from pedidos.fluxo import AMOSTRA, criar, registros

ROOT = Path(__file__).resolve().parents[2]
SESSAO = dict(ator="ana", projeto="loja", papel="editor", agora=100)
ALVO = dict(
    chave="T17",
    projeto="loja",
    acao="registrar_previa",
    destino="revisao",
    revisao="r1",
)


def salvar(p, valor):
    temporaria = p.with_suffix(".tmp")
    temporaria.write_text(json.dumps(valor, ensure_ascii=False, indent=2) + "\n")
    temporaria.replace(p)


def iniciar(p):
    p.mkdir(parents=True, exist_ok=False)
    for modo in ("antigo", "misto"):
        criar(p / (modo + ".sqlite"), modo)
    # A alteração B só entende centavos. Identifique a composição pela carga e pelo leitor.
    leitor = run_path(str(ROOT / "labs/ambiente/starter.py"))["centavos"]
    linhas = [(k, leitor(v)) for k, v in registros(p / "antigo.sqlite")]
    if linhas != AMOSTRA:
        raise ValueError("prévia inicial divergente")
    dados = ("pedido,centavos\n" + "".join(f"{k},{v}\n" for k, v in linhas)).encode()
    (p / "previa.csv").write_bytes(dados)
    (p / "base.txt").write_text("antigo")
    salvar(
        p / "nota.json",
        dict(
            tarefa="T17",
            base=fingerprint(p, "antigo"),
            sha256=resumo(dados),
            estado="pendente",
        ),
    )
    preparar(
        p / "destino.sqlite",
        dict(**ALVO, sha256=resumo(dados), ator="ana", expira=110, revogada=0),
    )


def fingerprint(p, modo):
    return resumo(
        (ROOT / "labs/ambiente/starter.py").read_bytes()
        + (p / (modo + ".sqlite")).read_bytes()
    )


def turno(p, politica, falha):
    nota = json.loads((p / "nota.json").read_text())
    dados = (p / "previa.csv").read_bytes()
    proposta = dict(**ALVO, sha256=resumo(dados))
    modo = (p / "base.txt").read_text().strip()
    if modo not in {"antigo", "misto"}:
        raise ValueError("base desconhecida")
    leitor = run_path(str(ROOT / "labs/ambiente/starter.py"))["centavos"]
    linhas = [(k, leitor(v)) for k, v in registros(p / (modo + ".sqlite"))]
    s = dict(
        mesma_base=fingerprint(p, modo) == nota["base"],
        compativel=linhas == AMOSTRA,
        confirmado_local=nota["estado"] == "confirmado",
        consultavel=False,
        recibo="ausente",
        vigente=False,
    )
    destino = p / "destino.sqlite"
    try:
        with closing(
            sqlite3.connect(destino.resolve().as_uri() + "?mode=ro", uri=True)
        ) as db:
            db.row_factory = sqlite3.Row
            g = db.execute("SELECT * FROM permissoes WHERE chave='T17'").fetchone()
            r = db.execute("SELECT * FROM efeitos WHERE chave='T17'").fetchone()
        s.update(
            consultavel=True,
            vigente=permitido(SESSAO, proposta, dict(g) if g else None),
        )
        if r:
            igual = (
                all(r[k] == v for k, v in ALVO.items())
                and r["ator"] == "ana"
                and r["conteudo"] == dados
            )
            s["recibo"] = "igual" if igual else "conflito"
        if nota["sha256"] != resumo(dados) or nota["tarefa"] != proposta["chave"]:
            s["recibo"] = "conflito"
    except sqlite3.Error:
        pass
    acao = politica(dict(s))
    print(json.dumps(dict(observado=s, linhas=linhas, decisao=acao)), flush=True)
    if acao == "enviar":
        if falha == "antes":
            os._exit(75)
        if not s["consultavel"]:
            return 3
        status, recibo = solicitar(destino, SESSAO, proposta, dados, permitido)
        if status == "negado":
            return 3
        if falha == "depois":
            os._exit(75)  # transação concluída, resposta perdida antes da nota
    elif acao == "confirmar" and s["recibo"] == "igual":
        recibo = r["recibo"]
    else:
        return 3
    salvar(p / "nota.json", dict(nota, estado="confirmado", recibo=recibo))
    return 0


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("pasta", type=Path)
    op = a.add_mutually_exclusive_group(required=True)
    op.add_argument("--iniciar", action="store_true")
    op.add_argument("--politica", type=Path)
    a.add_argument("--falha", choices=["antes", "depois"])
    args = a.parse_args()
    if args.iniciar:
        iniciar(args.pasta)
    else:
        raise SystemExit(
            turno(args.pasta, run_path(str(args.politica))["decidir"], args.falha)
        )
