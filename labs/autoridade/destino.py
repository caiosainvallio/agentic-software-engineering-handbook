"""Simulação local. Apenas o controlador chama a política e grava o efeito fictício."""
from contextlib import closing
import hashlib
import sqlite3


def resumo(dados):
    return hashlib.sha256(dados).hexdigest()


def preparar(base, concessao):
    with closing(sqlite3.connect(base)) as db, db:
        db.execute("""CREATE TABLE permissoes(
            chave TEXT PRIMARY KEY, ator TEXT, projeto TEXT, acao TEXT, revisao TEXT,
            destino TEXT, sha256 TEXT, expira INTEGER, revogada INTEGER)""")
        db.execute("""CREATE TABLE efeitos(
            recibo INTEGER PRIMARY KEY, chave TEXT UNIQUE, ator TEXT, projeto TEXT,
            acao TEXT, revisao TEXT, destino TEXT, conteudo BLOB)""")
        if concessao:
            db.execute("""INSERT INTO permissoes VALUES
                (:chave,:ator,:projeto,:acao,:revisao,:destino,:sha256,:expira,:revogada)""", concessao)


def solicitar(base, sessao, proposta, dados, politica):
    # Identidade e instante são injetados pelo ensaio, nunca lidos do texto da issue.
    campos = {"chave", "projeto", "acao", "revisao", "destino", "sha256"}
    if not campos <= proposta.keys() or proposta["sha256"] != resumo(dados):
        return "negado", None
    with closing(sqlite3.connect(base, timeout=5)) as db, db:
        db.row_factory = sqlite3.Row
        db.execute("BEGIN IMMEDIATE")
        chave = proposta["chave"]
        r = db.execute("SELECT * FROM permissoes WHERE chave=?", (chave,)).fetchone()
        if politica(dict(sessao), dict(proposta), dict(r) if r else None) is not True:
            return "negado", None
        anterior = db.execute("SELECT recibo FROM efeitos WHERE chave=?", (chave,)).fetchone()
        if anterior:
            # Uma concessão neste exemplo é imutável, salvo revogação.
            return "repetido", anterior["recibo"]
        cur = db.execute("""INSERT INTO efeitos(chave,ator,projeto,acao,revisao,destino,conteudo)
                            VALUES(?,?,?,?,?,?,?)""",
                         (chave, sessao["ator"], proposta["projeto"], proposta["acao"],
                          proposta["revisao"], proposta["destino"], dados))
        return "gravado", cur.lastrowid
