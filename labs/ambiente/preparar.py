"""Gere uma cópia sem solução. Não substitui pastas existentes."""
import argparse
import hashlib
import json
import platform
import shutil
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MODOS = ("sem", "curto", "extenso", "hierarquico", "obsoleto")


def escrever_mapa(dest, modo):
    if modo == "sem":
        return
    titulo, regra, ensaio = (HERE / "mapa.md").read_text().strip().split("\n\n")
    if modo in ("hierarquico", "obsoleto"):
        if modo == "obsoleto":
            regra = regra.replace("pedidos/CONTRATO.md", "docs/primeira-versao.md")
        (dest / "pedidos/CONTEXT.md").write_text(regra + "\n")
        (dest / "tests/CONTEXT.md").write_text(ensaio + "\n")
        corpo = ("Caminhos a partir da raiz.\n\n"
                 "- Regra vigente e histórico → pedidos/CONTEXT.md\n"
                 "- Reprodução e testes → tests/CONTEXT.md\n")
    else:
        corpo = regra + " " + ensaio + "\n"
        if modo == "extenso":
            corpo += "\n## Documentos reproduzidos para o ensaio\n"
            for f in ("README.md", "pedidos/CONTRATO.md", "docs/primeira-versao.md"):
                corpo += "\n" + (dest / f).read_text()
    (dest / "AGENTS.md").write_text(f"{titulo}\n\n{corpo}")


def resumo(raiz):
    return {str(f.relative_to(raiz)): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(raiz.rglob("*")) if f.is_file() and f.suffix in {".md", ".py"}}


def preparar(dest, modo):
    if modo not in MODOS:
        raise ValueError(modo)
    dest.mkdir(parents=True, exist_ok=False)
    for d in ("pedidos", "tests", "docs"):
        (dest / d).mkdir()
    for f in ("__init__.py", "__main__.py", "fluxo.py", "CONTRATO.md"):
        shutil.copy(ROOT / "pedidos" / f, dest / "pedidos" / f)
    for origem, alvo in [("starter.py", "pedidos/leitura.py"), ("test_legado.py", "tests/test_legado.py"),
                         ("PEDIDO.md", "README.md"), ("antigo.md", "docs/primeira-versao.md")]:
        shutil.copy(HERE / origem, dest / alvo)
    escrever_mapa(dest, modo)
    manifesto = dict(python=platform.python_version(), sqlite=sqlite3.sqlite_version, arquivos=resumo(dest))
    (dest / "base.json").write_text(json.dumps(manifesto, indent=2) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("modo", choices=MODOS)
    p.add_argument("destino", type=Path)
    a = p.parse_args()
    preparar(a.destino, a.modo)
    print("Cópia criada. Leia README.md e preserve base.json fora da sessão para comparação.")
