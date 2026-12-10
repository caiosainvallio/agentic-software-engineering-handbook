"""Dois processos alteram arquivos distintos a partir da mesma cópia. Teste a composição."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LEITOR = ROOT / "pedidos/leitura.py"
SONDA = """from leitor import centavos
from produtor import emitir
print([centavos(emitir(n)) for n in (12,1200,375,-200)])
"""
ANTIGO = 'def emitir(n): return {"valor":n}\n'
MISTO = 'def emitir(n): return {"valor":n//100,"unidade":"real"} if n%100==0 else {"valor":n}\n'


def identidade(p):
    return tuple(
        sha256((p / n).read_bytes()).hexdigest()
        for n in ("produtor.py", "leitor.py", "sonda.py")
    )


def testar(p):
    r = subprocess.run(
        [sys.executable, "-EBs", "sonda.py"],
        cwd=p,
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )
    return r.stdout.strip()


def main():
    with TemporaryDirectory() as t:
        raiz = Path(t)
        base = raiz / "base"
        base.mkdir()
        (base / "produtor.py").write_text(ANTIGO)
        shutil.copy(LEITOR, base / "leitor.py")
        (base / "sonda.py").write_text(SONDA)

        def tarefa(nome):
            p = raiz / nome
            shutil.copytree(base, p)
            if nome == "A":
                (p / "produtor.py").write_text(MISTO)
            else:
                shutil.copy(ROOT / "labs/ambiente/starter.py", p / "leitor.py")
            return identidade(p), testar(p)

        with ThreadPoolExecutor(2) as pool:
            a, b = pool.map(tarefa, ("A", "B"))
        junto = raiz / "junto"
        shutil.copytree(raiz / "A", junto)
        shutil.copy(raiz / "B/leitor.py", junto / "leitor.py")
        composta = identidade(junto)
        resultado = testar(junto)
        if composta != (a[0][0], b[0][1], a[0][2]) or composta in (a[0], b[0]):
            raise RuntimeError("composição incorreta")
        shutil.copy(LEITOR, junto / "leitor.py")
        retorno = testar(junto)
        certo = "[12, 1200, 375, -200]"
        print("A", a[1], "B", b[1], "A+B", resultado, "retorno", retorno)
        if (a[1], b[1], resultado, retorno) != (
            certo,
            certo,
            "[12, 12, 375, -2]",
            certo,
        ):
            raise RuntimeError("contraprova ausente")
        print("Reter a composição. Evidência das versões isoladas insuficiente.")


if __name__ == "__main__":
    main()
