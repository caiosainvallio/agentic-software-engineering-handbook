"""Prepare public, isolated practice inputs. Run each task in its own session."""
import argparse
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "labs/transferencia"))
from calibrar import proposta


def rooms(path, mode, resolved):
    proposta(path, mode)
    request = path / "README.md"
    text = request.read_text().split("## Contrato conhecido")[1].split("## Devolução")[0]
    if resolved:
        text += "\nDecisão de produto em vigor\n\n" + (
            ROOT / "labs/transferencia/decisao.md"
        ).read_text().split("\n\n")[1]
    request.write_text(text)


def prepare(dest):
    dest.mkdir(parents=True, exist_ok=False)
    rooms(dest / "D1", "inicio", False)
    d = dest / "D2"
    shutil.copytree(ROOT / "agenda", d / "agenda", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(ROOT / "labs/implementacao/starter.py", d / "agenda/tela.py")
    for name, mode in [("R1", "so-painel"), ("R2", "alternativa")]:
        rooms(dest / name / "base", "inicio", True)
        rooms(dest / name / "proposta", mode, True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    prepare(parser.parse_args().destination)
