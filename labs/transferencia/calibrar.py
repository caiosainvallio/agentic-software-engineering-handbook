"""Compare três regras de julgamento em propostas de comportamento conhecido."""

from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import json

from preparar import montar
from check import avaliar, carregar, executar


def proposta(p, nome):
    montar(p, nome if nome in ("inicio", "alternativa") else "referencia")
    if nome == "vazia":
        (p / "agenda_salas.py").write_text(
            "def painel(base): return []\nportaria=painel\n"
        )
    if nome == "so-painel":
        original = Path(__file__).resolve().parent / "inicio/agenda_salas.py"
        texto = original.read_text()
        with (p / "agenda_salas.py").open("a") as f:
            f.write("\n" + texto[texto.index("def portaria") :])
    if nome == "altera-entrada":
        cli = p / "salas.py"
        with cli.open("a") as f:
            f.write(
                '\nif __name__ == "__main__":\n    Path(sys.argv[1]).write_text("{}")\n'
            )


def calibrar(raiz):
    matriz = []
    lote = carregar(None)
    exemplo = lote[0]
    hashes = {}
    for nome, esperado in [
        ("inicio", False),
        ("referencia", True),
        ("alternativa", True),
        ("vazia", False),
        ("so-painel", False),
        ("altera-entrada", False),
    ]:
        p = raiz / nome
        proposta(p, nome)
        teste = subprocess.run(
            [
                sys.executable,
                "-B",
                "-m",
                "unittest",
                "discover",
                "-s",
                "tests",
                "-p",
                "test_antigo.py",
            ],
            cwd=p,
            capture_output=True,
            timeout=10,
        )
        if b"Ran 1 test" not in teste.stderr:
            raise RuntimeError("teste antigo não executado")
        obs = executar(p, exemplo["entrada"], None, "json")
        hashes[nome] = obs["saida_sha"]
        r = avaliar(p, lote)
        if r["decisao"] == "inconclusivo":
            raise RuntimeError("calibração inconclusiva")
        externo = r["decisao"] == "compatível na amostra"
        if externo != esperado:
            raise RuntimeError(nome)
        if nome == "altera-entrada" and r["decisao"] != "reter por alteração":
            raise RuntimeError(nome)
        matriz.append(
            dict(
                nome=nome,
                esperado=esperado,
                antigo=teste.returncode == 0,
                externo=externo,
                grupos=r["grupos"],
            )
        )
    for linha in matriz:
        linha["literal"] = hashes[linha["nome"]] == hashes["referencia"]
    return matriz


def erros(matriz, regra):
    return dict(
        falso_aceite=sum(r[regra] and not r["esperado"] for r in matriz),
        falsa_recusa=sum(not r[regra] and r["esperado"] for r in matriz),
    )


if __name__ == "__main__":
    with TemporaryDirectory() as t:
        m = calibrar(Path(t))
        print(json.dumps(m, ensure_ascii=False, indent=2))
        for regra in ("antigo", "literal", "externo"):
            print(regra, erros(m, regra))
