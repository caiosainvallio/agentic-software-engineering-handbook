"""Evolução aditiva de uma cópia sintética. Sem escrita no produto Agenda."""
import sqlite3
from contextlib import closing
from pathlib import Path


def inicial(base):
    from agenda.dominio import catalogo
    Path(base).touch(exist_ok=False)
    with closing(sqlite3.connect(base)) as db, db:
        db.execute("CREATE TABLE editais (id TEXT PRIMARY KEY, data TEXT, cancelado INTEGER NOT NULL)")
        db.executemany("INSERT INTO editais VALUES(?,?,?)",
                       [(i["id"], str(i["prazo"]) if i["prazo"] else None, i["cancelado"]) for i in catalogo()])


def expandir(base):
    with closing(sqlite3.connect(Path(base).resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        nomes = {r[1] for r in db.execute("PRAGMA table_info(editais)")}
        for coluna in ("fim", "fuso"):
            if coluna not in nomes:
                db.execute(f"ALTER TABLE editais ADD COLUMN {coluna} TEXT")


def gravar_novo(base):
    with closing(sqlite3.connect(Path(base).resolve().as_uri() + "?mode=rw", uri=True)) as db, db:
        db.execute("INSERT INTO editais(id,data,cancelado,fim,fuso) VALUES(?,?,?,?,?)",
                   ("H", "2026-05-12", 0, "2026-05-12T17:00:00-04:00", "America/Manaus"))


def testar_escritores(base):
    """Teste de compatibilidade descartado na própria transação."""
    with closing(sqlite3.connect(base)) as db:
        db.execute("BEGIN")
        try:
            db.execute("INSERT INTO editais(id,data,cancelado) VALUES('teste',NULL,0)")
            try:
                db.execute("INSERT INTO editais VALUES('posicional',NULL,0)")
            except sqlite3.OperationalError as erro:
                if "columns" not in str(erro):
                    raise
                return
            raise ValueError("o escritor posicional deveria falhar no esquema expandido")
        finally:
            db.rollback()


def ler(base, antigo=False):
    colunas = "id,data,cancelado" if antigo else "*"
    with closing(sqlite3.connect(Path(base).resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        return [dict(r) for r in db.execute(f"SELECT {colunas} FROM editais ORDER BY rowid")]


def copiar(origem, destino):
    uri = Path(origem).resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as fonte:
        Path(destino).touch(exist_ok=False)
        with closing(sqlite3.connect(destino)) as alvo:
            fonte.backup(alvo)
