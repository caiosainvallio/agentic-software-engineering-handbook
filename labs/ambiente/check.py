"""Verifique uma cópia de confiança em novos processos e bases temporárias."""
import argparse
import csv
import hashlib
import io
import json
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ESPERADO = [["pedido", "centavos"], ["P1", "12"], ["P2", "1200"], ["P3", "375"], ["E4", "-200"]]


def executar(raiz, *args, codigo=0):
    # -I ignora PYTHONPATH e o site pessoal. A raiz confiada entra explicitamente.
    boot = "import sys,runpy;sys.path.insert(0,sys.argv.pop(1));runpy.run_module('pedidos',run_name='__main__')"
    p = subprocess.run([sys.executable, "-IB", "-c", boot, str(raiz), *args],
                       cwd=raiz, capture_output=True, timeout=10)
    if p.returncode != codigo:
        raise ValueError(f"saída {p.returncode}, esperada {codigo}: {p.stderr.decode()}")
    return p.stdout


def exigir(ok, mensagem):
    if not ok:
        raise ValueError(mensagem)


def rodada(raiz, pasta, formato):
    base = pasta / (formato + ".sqlite")
    log = pasta / (formato + ".json")
    executar(raiz, "criar", base, "--formato", formato)
    antes = base.read_bytes()
    executar(raiz, "criar", base, "--formato", formato, codigo=2)
    with sqlite3.connect(base.as_uri() + "?mode=ro", uri=True) as db:
        entrada = [(p, json.loads(c)) for p, c in db.execute("SELECT pedido,corpo FROM eventos ORDER BY seq")]
    db.close()
    valores = [("P1", {"valor": 12}), ("P2", {"valor": 1200}),
               ("P3", {"valor": 375}), ("E4", {"valor": -200})]
    if formato == "misto":
        valores[1] = ("P2", {"valor": 12, "unidade": "real"})
        valores[3] = ("E4", {"valor": -2, "unidade": "real"})
    exigir(entrada == valores, "a entrada persistida diverge")
    dados = executar(raiz, "exportar", base, "--execucao", formato, "--rastro", log)
    linhas = list(csv.reader(io.StringIO(dados.decode())))
    exigir(linhas == ESPERADO, f"CSV observado {linhas}")
    evidencia = json.loads(log.read_text())
    exigir(evidencia["csv_sha256"] == hashlib.sha256(dados).hexdigest(), "hash do arquivo")
    exigir(evidencia["execucao"] == formato, "execução do relatório")
    esperado = [dict(execucao=formato, pedido=p, entrada=c, centavos=int(linha[1]))
                for (p, c), linha in zip(entrada, ESPERADO[1:])]
    exigir(evidencia["linhas"] == esperado, "rastro por pedido")
    exigir(base.read_bytes() == antes, "base alterada")


def invalido(raiz, pasta):
    base = pasta / "invalida.sqlite"
    executar(raiz, "criar", base, "--formato", "antigo")
    for corpo in ({"valor": 12, "unidade": u} for u in ["outra", None, ""]):
        with sqlite3.connect(base) as db:
            db.execute("UPDATE eventos SET corpo=? WHERE pedido='P3'", (json.dumps(corpo),))
        db.close()
        exigir(not executar(raiz, "exportar", base, codigo=2), "CSV parcial")


def avaliar(raiz):
    exigir((raiz / "pedidos/__init__.py").is_file(), "informe a raiz de uma cópia de Pedidos")
    erros = 0
    with tempfile.TemporaryDirectory() as tmp:
        for nome in ("antigo", "misto", "invalido"):
            try:
                if nome == "invalido":
                    invalido(raiz, Path(tmp))
                else:
                    rodada(raiz, Path(tmp), nome)
                print("PASSOU", nome)
            except (ValueError, OSError, KeyError, sqlite3.Error, subprocess.TimeoutExpired) as exc:
                print("FALHOU", nome, exc)
                erros += 1
    print(f"{3-erros}/3 grupos")
    return int(erros > 0)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("projeto", type=Path)
    raise SystemExit(avaliar(p.parse_args().projeto.resolve()))
