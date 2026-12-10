"""Troque o código em uma bancada nova e releia o mesmo cadastro persistido."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

from casos import casos
from check import decodificar, fontes, sha


def ensaiar(primeira, segunda, pasta):
    for origem in (primeira, segunda, Path(__file__).resolve().parent / "inicio"):
        if pasta.resolve().is_relative_to(origem.resolve()):
            raise ValueError("use uma pasta de retorno fora das versões")
    pasta.mkdir(parents=True, exist_ok=False)
    alvo = pasta / "ativa"
    entrada = pasta / "cadastro.json"
    c = list(casos())[1]
    dados = json.dumps(c["entrada"], ensure_ascii=False).encode()
    entrada.write_bytes(dados)
    etapas = []

    def trocar(nome, origem, filtro=False):
        if alvo.exists():
            alvo.rename(pasta / etapas[-1]["etapa"])
        shutil.copytree(
            origem, alvo, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc")
        )
        antes = fontes(alvo)
        saidas = {}
        for formato in ("json", "csv"):
            for sala in [None, "Leste, 2"] if filtro else [None]:
                args = [sys.executable, "-EBs", "salas.py", str(entrada.resolve())]
                if formato == "csv":
                    args.append("--csv")
                if sala:
                    args.extend(["--sala", sala])
                r = subprocess.run(
                    args, cwd=alvo, capture_output=True, check=True, timeout=8
                )
                linhas = decodificar(r.stdout.decode(), formato)
                esperadas = [v for v in c["esperado"] if not sala or v["sala"] == sala]
                saidas[formato + ("-sala" if sala else "")] = dict(
                    linhas=linhas, correto=linhas == esperadas
                )
                if entrada.read_bytes() != dados:
                    raise ValueError("cadastro alterado")
        if antes != fontes(alvo):
            raise ValueError("cópia alterada durante a leitura")
        etapas.append(
            dict(etapa=nome, fontes=antes, entrada_sha=sha(dados), saidas=saidas)
        )
        print(
            nome,
            ", ".join(
                k + (" correto" if v["correto"] else " diverge")
                for k, v in saidas.items()
            ),
        )
        return all(v["correto"] for v in saidas.values())

    inicial = Path(__file__).resolve().parent / "inicio"
    a = trocar("primeira", primeira)
    b = trocar("segunda", segunda, True)
    volta = trocar("volta-primeira", pasta / "primeira")
    legado = trocar("legado", inicial)
    final = trocar("restabelecida", pasta / "primeira")
    etapas[-1]["ativa"] = "primeira entrega restaurada"
    (pasta / "diario.json").write_text(
        json.dumps(etapas, ensure_ascii=False, indent=2) + "\n"
    )
    identidade = etapas[0]["fontes"] == etapas[2]["fontes"] == etapas[4]["fontes"]
    historico = etapas[3]["saidas"]
    falha_prevista = historico["json"]["correto"] and not historico["csv"]["correto"]
    if not (
        a and b and volta and not legado and falha_prevista and final and identidade
    ):
        raise ValueError("retorno não demonstrado, examine o diário")
    print(
        "Retorno à primeira versão demonstrado para consultas sem filtro. Reter o legado. Filtro novo fora da garantia."
    )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("primeira", type=Path)
    a.add_argument("segunda", type=Path)
    a.add_argument("pasta", type=Path)
    x = a.parse_args()
    ensaiar(x.primeira, x.segunda, x.pasta)
