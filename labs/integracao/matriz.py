"""L06 ampliado. Cruze duas bases persistidas com duas revisões do leitor."""
import csv
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
if not __package__:
    sys.path.insert(0, str(ROOT))
from labs.ambiente.check import ESPERADO, executar
from labs.ambiente.preparar import preparar


def ler(raiz, base):
    arquivo = executar(raiz, "exportar", base)
    return list(csv.reader(io.StringIO(arquivo.decode())))


def main():
    with tempfile.TemporaryDirectory() as tmp:
        pasta = Path(tmp)
        bom, parcial = pasta / "ponte", pasta / "parcial"
        for raiz in (bom, parcial):
            preparar(raiz, "sem")
        shutil.copy(ROOT / "pedidos/leitura.py", bom / "pedidos/leitura.py")
        obtido = []
        for formato in ("antigo", "misto"):
            base = pasta / (formato + ".sqlite")
            executar(bom, "criar", base, "--formato", formato)
            origem = json.loads(executar(bom, "inspecionar", base))
            print(formato, "P2", origem[1][1])
            original = base.read_bytes()
            for nome, raiz in [("ponte", bom), ("parcial", parcial)]:
                linhas = ler(raiz, base)
                total = sum(int(r[1]) for r in linhas[1:])
                print(formato, nome, total, "correto" if linhas == ESPERADO else "diverge")
                obtido.append((total, linhas == ESPERADO))
            if base.read_bytes() != original:
                raise SystemExit("A leitura alterou a base")
        esperado = [(1387, True), (1387, True), (1387, True), (397, False)]
        if obtido != esperado:
            raise SystemExit("Matriz inesperada")
        # A base mista criada no último passo sobrevive à troca de leitor.
        if ler(bom, base) != ESPERADO:
            raise SystemExit("Falha ao voltar à ponte")
        print("Retorno à ponte confirmado sobre a mesma base mista")
        # Duas linhas opostas podem esconder a perda de escala na soma.
        certo, errado = [1200, -1200], [12, -12]
        if sum(certo) != sum(errado) or certo == errado:
            raise SystemExit("Controle de compensação inválido")
        print("Controle de compensação: saldo zero em ambos, duas linhas divergentes")


if __name__ == "__main__":
    main()
