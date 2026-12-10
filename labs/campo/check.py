"""Exercício com pares sintéticos. Execute apenas código local de confiança."""
import argparse
import json
from pathlib import Path
from runpy import run_path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("analise", type=Path)
    analisar = run_path(str(p.parse_args().analise))["resumir"]
    dados = json.loads(Path(__file__).with_name("amostra.json").read_text())
    falhas = 0
    for nome, linhas, esperado in [
        ("A", [r for r in dados if r["condicao"] == "A"], (3, 90, 30)),
        ("B", [r for r in dados if r["condicao"] == "B"], (2, 80, 40)),
        ("sem aceite", [dict(aceita=False, minutos=17)], (0, 17, None)),
        ("caminho alternativo", [dict(aceita=False, minutos=6),
                                 dict(aceita=True, minutos=9)], (1, 15, 15)),
    ]:
        obtido = analisar(linhas)
        ok = obtido == esperado
        falhas += int(not ok)
        print(("PASSOU" if ok else "FALHOU"), nome, obtido, "esperado", esperado)
    return int(falhas > 0)


if __name__ == "__main__":
    raise SystemExit(main())
