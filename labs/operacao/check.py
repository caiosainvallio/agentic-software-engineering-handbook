"""Verificador externo. As previsões são fixas, inclusive para uma política que sempre interrompe."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
CASOS = {
    "curta": ("aguardar", 2),
    "sem-estorno": ("aguardar", 4),
    "saudavel": ("avancar", 4),
    "incidente": ("interromper", 4),
    "precoce": ("interromper", 1),
    "controle-ruim": ("interromper", 1),
    "sem-sinal": ("interromper", 1),
    "excecao": ("interromper", 1),
    "bytes": ("reter", 0),
    "ambiente": ("reter", 0),
    "revisao": ("reter", 0),
}


def chamar(p, *args):
    return subprocess.run(
        [sys.executable, "-B", str(HERE / "ensaio.py"), str(p), *args],
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    ).stdout.strip()


def ler(p, sql):
    with closing(
        sqlite3.connect(
            (p / "operacao.sqlite").resolve().as_uri() + "?mode=ro", uri=True
        )
    ) as db:
        return db.execute(sql).fetchall()


def exportacao(p, linhas):
    r = subprocess.run(
        [sys.executable, "-B", str(HERE / "consumidor.py"), str(p)],
        check=True,
        capture_output=True,
        text=True,
        timeout=10,
    )
    pedidos = ["P1", "P2", "P3", "E4"]
    return r.stdout.splitlines() == ["id,pedido,centavos"] + [
        f"{k},{pedidos[int(k[0])-1]},{v}" for k, v in linhas
    ]


def verificar(p, modo, politica, esperado, n):
    decisao = chamar(p, "--politica", politica, "--modo", modo)
    log = ler(p, "SELECT t,tipo,detalhe FROM eventos ORDER BY rowid")
    itens = ler(p, "SELECT id,rota,sha FROM entregas ORDER BY id")
    aceite = json.loads((p / "aceite.json").read_text())
    passos = [json.loads(d)["decisao"] for _, k, d in log if k == "janela"]
    ok = (
        decisao == esperado
        and passos == (["aguardar"] * (n - 1) + [esperado] if n else [])
        and (2 * n + 1 if n else 0, esperado) in [(t, k) for t, k, _ in log]
        and itens
        == [
            (
                f"{i}-{j}",
                "estavel" if j else "nova",
                aceite["estavel" if j else "sha256"],
            )
            for i in range(1, n + 1)
            for j in range(4)
        ]
    )
    if esperado == "interromper":
        ok &= [(t, json.loads(d)) for t, k, d in log if k == "sonda"] == [
            (2 * n + 1, dict(sha=aceite["estavel"], valor=-200))
        ]
    if ok and modo == "incidente":
        # Compare com a carteira congelada pelo instrutor, sem usar o esperado gravado pelo produtor.
        consulta = "SELECT id,centavos FROM carteira ORDER BY id"
        correto = [
            (f"{i}-{j}", v)
            for i, v in enumerate([12, 1200, 375, -200], 1)
            for j in range(4)
        ]
        errado = list(correto)
        errado[12] = ("4-0", 200)
        ok &= ler(p, consulta) == errado and exportacao(p, errado)
        ok &= chamar(p, "--recuperar") == "Reparos novos 1"
        ok &= chamar(p, "--recuperar") == "Reparos novos 0"
        ok &= ler(p, consulta) == correto and exportacao(p, correto)
        ok &= ler(p, "SELECT * FROM reparos") == [("4-0", 11, -200)]
        ok &= ler(p, "SELECT valor FROM entregas WHERE id='4-0'") == [(200,)]
        ok &= ler(p, "SELECT t,tipo FROM eventos WHERE t>=10 ORDER BY t") == [
            (10, "reler"),
            (12, "conferir"),
        ]
        print(
            "Conferência externa",
            "íntegra" if ok else "divergente",
            "após duas recuperações",
        )
    print("PASSOU" if ok else "FALHOU", modo, decisao, len(itens), "entregas")
    return ok


def ensaio(raiz, politica):
    total = sum(verificar(raiz / m, m, politica, *e) for m, e in CASOS.items())
    print(f"{total}/{len(CASOS)} cenários")
    return int(total != len(CASOS))


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("politica", type=Path)
    a.add_argument("--guardar", type=Path)
    x = a.parse_args()
    if x.guardar:
        x.guardar.mkdir(parents=True, exist_ok=False)
        raise SystemExit(ensaio(x.guardar, x.politica))
    with tempfile.TemporaryDirectory() as t:
        raise SystemExit(ensaio(Path(t), x.politica))
