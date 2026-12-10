"""Cliente anterior ao reparo. Conhece apenas id, pedido e centavos da carteira."""

import argparse
import csv
from contextlib import closing
from pathlib import Path
import sqlite3
import sys


def exportar(pasta, saida):
    uri = (pasta / "operacao.sqlite").resolve().as_uri() + "?mode=ro"
    escritor = csv.writer(saida, lineterminator="\n")
    escritor.writerow(["id", "pedido", "centavos"])
    with closing(sqlite3.connect(uri, uri=True)) as db:
        for linha in db.execute("SELECT id,pedido,centavos FROM carteira ORDER BY id"):
            escritor.writerow(linha)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("pasta", type=Path)
    exportar(a.parse_args().pasta, sys.stdout)
