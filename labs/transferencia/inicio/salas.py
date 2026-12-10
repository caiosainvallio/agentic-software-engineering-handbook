import argparse
import csv
import json
from pathlib import Path
import sys
from agenda_salas import painel, portaria


def main():
    a = argparse.ArgumentParser()
    a.add_argument("cadastro", type=Path)
    a.add_argument("--csv", action="store_true")
    x = a.parse_args()
    base = json.loads(x.cadastro.read_text(encoding="utf-8"))
    linhas = portaria(base) if x.csv else painel(base)
    if x.csv:
        w = csv.DictWriter(sys.stdout, fieldnames=["serie", "origem", "dia", "sala"])
        w.writeheader()
        w.writerows(linhas)
    else:
        print(json.dumps(linhas, ensure_ascii=False))


if __name__ == "__main__":
    main()
