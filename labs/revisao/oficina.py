"""Compare três propostas sintéticas para a função legada. Comandos na raiz."""
import argparse
import difflib
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ACEITE = HERE.parents[1] / "laboratorio" / "aceite.py"


def arquivos(nome):
    teste = (HERE / "suite.py").read_text()
    if nome == "c":
        teste = teste.split("    def test_ordem")[0].rstrip() + "\n"
    return {"filtro.py": (HERE / f"{nome}.py").read_text(), "test_suite.py": teste}


def inspecionar(nome):
    base, atual = arquivos("base"), arquivos(nome)
    for path in base:
        print("".join(difflib.unified_diff(base[path].splitlines(True),
                                           atual[path].splitlines(True),
                                           "base/" + path, nome + "/" + path)))
    digest = hashlib.sha256(json.dumps(atual, sort_keys=True).encode()).hexdigest()
    print("Conteúdo da proposta", digest, flush=True)
    with tempfile.TemporaryDirectory() as pasta:
        for path, fonte in atual.items():
            (Path(pasta) / path).write_text(fonte)
        return subprocess.run([sys.executable, "-B", "-m", "unittest", "-v"], cwd=pasta).returncode


def corrigir(path):
    proposto = json.loads(path.read_text())
    esperado = json.loads((HERE / "solution.json").read_text())
    if set(proposto) != set(esperado) or any(v not in ("aceitar", "reter") for v in proposto.values()):
        raise SystemExit("Informe aceitar ou reter para a, b e c após obter a evidência")
    fa = fr = ruins = boas = 0
    for nome, decisao in esperado.items():
        r = subprocess.run([sys.executable, "-B", str(ACEITE), str(HERE / f"{nome}.py")],
                           capture_output=True, text=True)
        total = {"a": 4, "b": 5, "c": 2}[nome]
        if r.returncode != int(decisao == "reter") or f"{total}/5" not in r.stdout:
            raise SystemExit("Divergência no gabarito. Reavalie " + nome)
        ruim = decisao == "reter"
        ruins += ruim
        boas += not ruim
        fa += ruim and proposto[nome] == "aceitar"
        fr += not ruim and proposto[nome] == "reter"
    print(f"Falsas aprovações {fa}/{ruins} · falsas rejeições {fr}/{boas}")
    return int(bool(fa or fr))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--diff", choices="abc")
    g.add_argument("--avaliar", type=Path)
    a = p.parse_args()
    return inspecionar(a.diff) if a.diff else corrigir(a.avaliar)


if __name__ == "__main__":
    raise SystemExit(main())
