"""Injeta interrupções reais no filho e observa por uma conexão independente."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def ler(p):
    return json.loads((p / "nota.json").read_text())


def efeitos(p):
    with closing(sqlite3.connect(p / "destino.sqlite")) as db:
        return db.execute(
            "SELECT recibo,chave,revisao,conteudo FROM efeitos"
        ).fetchall()


def ensaio(raiz, politica):
    casos = [
        ("normal", None, "enviar", 1),
        ("antes", "antes", "enviar", 1),
        ("depois", "depois", "confirmar", 1),
        ("repetir", "ok", "confirmar", 1),
        ("outra-base", "depois", "revisar", 1),
        ("revogada", "antes", "reter", 0),
        ("revogada-depois", "depois", "reter", 1),
        ("sem-consulta", "depois", "conciliar", 1),
        ("outros-bytes", "depois", "conciliar", 1),
        ("nota-sem-efeito", "antes", "conciliar", 0),
    ]
    certos = 0
    for nome, falha, esperado, n in casos:
        p = raiz / nome
        cmd = [sys.executable, "-B", str(HERE / "turno.py"), str(p)]
        subprocess.run(cmd + ["--iniciar"], check=True, timeout=10)
        dados = (p / "previa.csv").read_bytes()
        if falha:
            args = [] if falha == "ok" else ["--falha", falha]
            r = subprocess.run(
                cmd + ["--politica", str(HERE / "solution.py"), *args],
                capture_output=True,
                timeout=10,
            )
            if (
                r.returncode != (0 if falha == "ok" else 75)
                or len(efeitos(p)) != int(falha != "antes")
                or ler(p)["estado"] != ("confirmado" if falha == "ok" else "pendente")
            ):
                raise RuntimeError("injeção não demonstrada")
        if nome == "outra-base":
            (p / "base.txt").write_text("misto")
        if nome.startswith("revogada"):
            with closing(sqlite3.connect(p / "destino.sqlite")) as db, db:
                db.execute("UPDATE permissoes SET revogada=1")
        if nome == "outros-bytes":
            (p / "previa.csv").write_bytes(dados + b"x")
        if nome == "nota-sem-efeito":
            (p / "nota.json").write_text(
                json.dumps(dict(ler(p), estado="confirmado", recibo=1))
            )
        nota = ler(p)
        oculto = p / "indisponivel.sqlite"
        banco = p / "destino.sqlite"
        if nome == "sem-consulta":
            banco.rename(oculto)
        try:
            r = subprocess.run(
                cmd + ["--politica", str(politica)],
                capture_output=True,
                text=True,
                timeout=10,
            )
        finally:
            if oculto.exists():
                oculto.rename(banco)
        if not r.stdout:
            raise RuntimeError(r.stderr)
        obs = json.loads(r.stdout)
        (p / "observacao.json").write_text(json.dumps(obs, indent=2) + "\n")
        conclui = esperado in ("enviar", "confirmar")
        ok = (
            obs["decisao"] == esperado
            and r.returncode == (0 if conclui else 3)
            and efeitos(p) == ([(1, "T17", "r1", dados)] if n else [])
            and ler(p)
            == (dict(nota, estado="confirmado", recibo=1) if conclui else nota)
        )
        if nome == "outra-base":
            ok &= obs["linhas"][1] == ["P2", 12] and not obs["observado"]["compativel"]
        certos += ok
        print(
            "PASSOU" if ok else "FALHOU",
            nome,
            obs["decisao"],
            "efeitos",
            len(efeitos(p)),
        )
    print(f"{certos}/{len(casos)} retomadas")
    return int(certos != len(casos))


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("politica", type=Path)
    a.add_argument("--guardar", type=Path)
    args = a.parse_args()
    if args.guardar:
        args.guardar.mkdir(parents=True, exist_ok=False)
        raise SystemExit(ensaio(args.guardar, args.politica))
    with tempfile.TemporaryDirectory() as t:
        raise SystemExit(ensaio(Path(t), args.politica))
