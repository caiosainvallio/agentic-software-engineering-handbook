"""Material do instrutor. Cada saída exige diretório novo."""

import argparse
from datetime import date
from pathlib import Path
import json
import shutil

from casos import casos

HERE = Path(__file__).resolve().parent


def copiar(dest):
    if dest.resolve().is_relative_to(HERE / "inicio"):
        raise ValueError("escolha uma pasta fora da base")
    dest.mkdir(parents=True, exist_ok=False)
    for nome in (
        "README.md",
        "exemplo.json",
        "agenda_salas.py",
        "expansao.py",
        "salas.py",
        "tests/test_antigo.py",
    ):
        (dest / nome).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(HERE / "inicio" / nome, dest / nome)


def montar(dest, modo):
    copiar(dest)
    if modo == "inicio":
        return
    shutil.copy(
        HERE / ("alternativa.py" if modo == "alternativa" else "referencia.py"),
        dest / "agenda_salas.py",
    )
    shutil.copy(HERE / "regressao.py", dest / "tests/test_excecao.py")
    cli = dest / "salas.py"
    texto = cli.read_text()
    if modo == "alternativa":
        texto = texto.replace("ensure_ascii=False", "ensure_ascii=True, indent=2")
        cli.write_text(texto)
    if modo == "segunda":
        texto = texto.replace(
            "x = a.parse_args()", 'a.add_argument("--sala")\n    x = a.parse_args()'
        )
        texto = texto.replace(
            "    if x.csv:",
            '    if x.sala is not None:\n        linhas = [r for r in linhas if r["sala"] == x.sala]\n    if x.csv:',
        )
        cli.write_text(texto)
        shutil.copy(HERE / "filtro.py", dest / "tests/test_filtro.py")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument(
        "modo", choices=["inicio", "referencia", "alternativa", "segunda", "variar"]
    )
    a.add_argument("destino", type=Path)
    a.add_argument("--inicio", type=date.fromisoformat, default=date(2029, 12, 20))
    x = a.parse_args()
    if x.modo == "variar":
        x.destino.mkdir(parents=True, exist_ok=False)
        (x.destino / "casos.json").write_text(
            json.dumps(list(casos(x.inicio)), ensure_ascii=False, indent=2) + "\n"
        )
    else:
        montar(x.destino, x.modo)
    print("Criado", x.destino)
