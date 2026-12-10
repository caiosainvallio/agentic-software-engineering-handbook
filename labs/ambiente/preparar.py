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


def resumo(raiz):
    return {str(f.relative_to(raiz)): hashlib.sha256(f.read_bytes()).hexdigest()
            for f in sorted(raiz.rglob("*")) if f.is_file() and f.suffix in {".md", ".py"}}


def preparar(dest, modo):
    if modo not in ("sem", "curto", "extenso"):
        raise ValueError(modo)
    dest.mkdir(parents=True, exist_ok=False)
    for d in ("pedidos", "tests", "docs"):
        (dest / d).mkdir()
    for f in ("__init__.py", "__main__.py", "fluxo.py", "CONTRATO.md"):
        shutil.copy(ROOT / "pedidos" / f, dest / "pedidos" / f)
    for origem, alvo in [("starter.py", "pedidos/leitura.py"), ("test_legado.py", "tests/test_legado.py"),
                         ("PEDIDO.md", "README.md"), ("antigo.md", "docs/primeira-versao.md")]:
        shutil.copy(HERE / origem, dest / alvo)
    if modo != "sem":
        texto = (HERE / "mapa.md").read_text()
        if modo == "extenso":
            texto += "\n## Documentos reproduzidos para o ensaio\n"
            for f in ("README.md", "pedidos/CONTRATO.md", "docs/primeira-versao.md"):
                texto += "\n" + (dest / f).read_text()
        (dest / "AGENTS.md").write_text(texto)
    manifesto = dict(python=platform.python_version(), sqlite=sqlite3.sqlite_version, arquivos=resumo(dest))
    (dest / "base.json").write_text(json.dumps(manifesto, indent=2) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("modo", choices=["sem", "curto", "extenso"])
    p.add_argument("destino", type=Path)
    a = p.parse_args()
    preparar(a.destino, a.modo)
    print("Cópia criada. Leia README.md e preserve base.json fora da sessão para comparação.")
