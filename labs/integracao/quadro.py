"""Quadro SQLite de uma rodada local. Cada operação usa uma conexão própria."""
from contextlib import closing, contextmanager
from pathlib import Path
import sqlite3
from uuid import uuid4


class Quadro:
    def __init__(self, pasta, base):
        self.arquivo = Path(pasta) / "quadro.sqlite"
        self.arquivo.touch(exist_ok=False)
        with closing(sqlite3.connect(self.arquivo)) as db, db:
            db.executescript("""
                CREATE TABLE versoes (versao INTEGER PRIMARY KEY, base TEXT NOT NULL);
                CREATE TABLE reservas (versao INTEGER, tarefa TEXT, dono TEXT, escopo TEXT,
                    chave TEXT UNIQUE, PRIMARY KEY(versao,tarefa));
                CREATE TABLE achados (seq INTEGER PRIMARY KEY, chave TEXT, evidencia TEXT,
                    resultado TEXT, limite TEXT, anterior INTEGER, UNIQUE(chave,anterior));
                CREATE TABLE cursores (participante TEXT PRIMARY KEY, seq INTEGER);
                CREATE VIEW eventos AS
                    SELECT seq, versao, base, tarefa, dono, escopo, evidencia, resultado,
                           limite, NULLIF(anterior,0) AS anterior
                    FROM achados JOIN reservas USING(chave) JOIN versoes USING(versao);
            """)
            db.execute("INSERT INTO versoes(base) VALUES (?)", (base,))

    @contextmanager
    def transacao(self):
        with closing(sqlite3.connect(self.arquivo, timeout=5)) as db, db:
            db.row_factory = sqlite3.Row
            db.execute("BEGIN IMMEDIATE")
            yield db

    @staticmethod
    def versao(db, base):
        atual = db.execute("SELECT * FROM versoes ORDER BY versao DESC LIMIT 1").fetchone()
        if atual["base"] != base:
            raise ValueError("base alterada, repita a conferência")
        return atual["versao"]

    def trocar_base(self, antiga, nova):
        with self.transacao() as db:
            self.versao(db, antiga)
            if nova != antiga:
                db.execute("INSERT INTO versoes(base) VALUES (?)", (nova,))

    def reservar(self, base, tarefa, dono, escopo):
        if not all(v.strip() for v in (base, tarefa, dono, escopo)):
            raise ValueError("reserva incompleta")
        chave = uuid4().hex
        with self.transacao() as db:
            v = self.versao(db, base)
            r = db.execute("INSERT INTO reservas VALUES (?,?,?,?,?) "
                           "ON CONFLICT(versao,tarefa) DO NOTHING", (v, tarefa, dono, escopo, chave))
            return chave if r.rowcount else None

    def interromper(self, chave):
        # Liberação explícita de trabalho sem achado. Nunca apaga o histórico.
        with self.transacao() as db:
            r = db.execute("DELETE FROM reservas WHERE chave=? AND NOT EXISTS "
                           "(SELECT 1 FROM achados WHERE chave=?)", (chave, chave))
            if not r.rowcount:
                raise ValueError("reserva ausente ou já publicada")

    def publicar(self, base, chave, evidencia, resultado, limite, anterior=0):
        dados = (evidencia, resultado, limite)
        if not all(v.strip() for v in dados):
            raise ValueError("achado incompleto")
        with self.transacao() as db:
            v = self.versao(db, base)
            if not db.execute("SELECT 1 FROM reservas WHERE versao=? AND chave=?", (v, chave)).fetchone():
                raise ValueError("reserva inválida")
            ultimo = db.execute("SELECT * FROM achados WHERE chave=? ORDER BY seq DESC LIMIT 1",
                                (chave,)).fetchone()
            if (ultimo and ultimo["anterior"] == anterior and
                    (ultimo["evidencia"], ultimo["resultado"], ultimo["limite"]) == dados):
                return ultimo["seq"]  # repetição após perda da resposta
            if anterior != (ultimo["seq"] if ultimo else 0):
                raise ValueError("correção exige a última sequência desta tarefa")
            return db.execute("INSERT INTO achados(chave,evidencia,resultado,limite,anterior) "
                              "VALUES (?,?,?,?,?)", (chave, *dados, anterior)).lastrowid

    def novidades(self, base, participante):
        with self.transacao() as db:
            v = self.versao(db, base)
            linhas = db.execute("SELECT * FROM eventos WHERE versao=? AND seq > "
                                "COALESCE((SELECT seq FROM cursores WHERE participante=?),0) "
                                "ORDER BY seq", (v, participante)).fetchall()
            if linhas:
                db.execute("INSERT OR REPLACE INTO cursores VALUES (?,?)",
                           (participante, linhas[-1]["seq"]))
            return [dict(r) for r in linhas]

    def conferir(self, base, seq):
        with self.transacao() as db:
            v = self.versao(db, base)
            evento = db.execute("SELECT * FROM eventos WHERE versao=? AND seq=? AND NOT EXISTS "
                                "(SELECT 1 FROM achados WHERE anterior=?)", (v, seq, seq)).fetchone()
            if not evento:
                raise ValueError("achado vencido, repita a conferência")
            return dict(evento)

    def historico(self):
        with self.transacao() as db:
            return [dict(r) for r in db.execute("SELECT * FROM eventos ORDER BY seq")]
