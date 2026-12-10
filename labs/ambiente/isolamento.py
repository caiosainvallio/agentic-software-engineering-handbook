"""Demonstra separação de estado e o controle negativo de uma base compartilhada."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import tempfile
from check import executar
from preparar import preparar, resumo


def main():
    with tempfile.TemporaryDirectory() as tmp:
        raizes = [Path(tmp) / nome for nome in ("a", "b")]
        for raiz in raizes:
            preparar(raiz, "curto")
        if resumo(raizes[0]) != resumo(raizes[1]):
            raise SystemExit("As cópias partiram de fontes diferentes")

        def carga(par):
            raiz, formato = par
            base = raiz / "dados.sqlite"
            executar(raiz, "criar", base, "--formato", formato)
            executar(raiz, "exportar", base, "--execucao", raiz.name, "--rastro", raiz / "rastro.json")
            return executar(raiz, "inspecionar", base)

        with ThreadPoolExecutor(max_workers=2) as pool:
            a, b = pool.map(carga, zip(raizes, ("antigo", "misto")))
        if a == b or b'"real"' in a or b'"real"' not in b:
            raise SystemExit("Coleções inesperadas")
        print("Mesmos nomes, diretórios distintos, acervos independentes")
        compartilhada = raizes[0] / "dados.sqlite"
        executar(raizes[1], "criar", compartilhada, "--formato", "misto", codigo=2)
        if executar(raizes[0], "inspecionar", compartilhada) != a:
            raise SystemExit("Sobrescrita inesperada")
        print("Criação posterior no mesmo caminho recusada")
        if executar(raizes[1], "inspecionar", compartilhada) != a:
            raise SystemExit("Controle de leitura cruzada não reproduzido")
        print("Leitura cruzada possível com o mesmo usuário do sistema")


if __name__ == "__main__":
    main()
