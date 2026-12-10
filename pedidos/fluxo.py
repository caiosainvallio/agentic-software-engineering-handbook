"""Entrada, persistência e emissão do relatório. Não consulta sistemas externos."""
import csv
import hashlib
import io
import json
import sqlite3
from contextlib import closing
from pathlib import Path

from .leitura import centavos

AMOSTRA = [("P1", 12), ("P2", 1200), ("P3", 375), ("E4", -200)]


def codificar(valor, formato):
    if formato == "misto" and valor % 100 == 0:
        return {"valor": valor // 100, "unidade": "real"}
    return {"valor": valor}


def criar(base, formato):
    if formato not in {"antigo", "misto"}:
        raise ValueError("formato desconhecido")
    # A criação exclusiva impede que uma segunda tarefa reutilize o mesmo destino.
    Path(base).touch(exist_ok=False)
    with closing(sqlite3.connect(base)) as db, db:
        db.execute("CREATE TABLE eventos (seq INTEGER PRIMARY KEY, pedido TEXT UNIQUE, corpo TEXT)")
        db.executemany("INSERT INTO eventos(pedido, corpo) VALUES (?, ?)",
                       [(p, json.dumps(codificar(v, formato), sort_keys=True)) for p, v in AMOSTRA])


def registros(base):
    uri = Path(base).resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        return [(p, json.loads(c)) for p, c in db.execute(
            "SELECT pedido, corpo FROM eventos ORDER BY seq")]


def relatorio(base, execucao):
    buffer = io.StringIO(newline="")
    saida = csv.writer(buffer, lineterminator="\n")
    saida.writerow(["pedido", "centavos"])
    rastro = []
    for pedido, corpo in registros(base):
        valor = centavos(corpo)
        if type(valor) is not int:
            raise ValueError("o consumidor deve devolver centavos inteiros")
        saida.writerow([pedido, valor])
        rastro.append(dict(execucao=execucao, pedido=pedido, entrada=corpo, centavos=valor))
    texto = buffer.getvalue()
    return texto, dict(execucao=execucao, linhas=rastro,
                       csv_sha256=hashlib.sha256(texto.encode()).hexdigest())
