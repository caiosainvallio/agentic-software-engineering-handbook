"""Reproduz uma troca de pacote com as propostas didáticas de Salas.

Só executa material local de confiança gerado pelo laboratório. Não aceita ZIPs
externos. Rode da raiz com python3 -B estudos/pocock/ensaio.py.
"""

import argparse
import random
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "labs/transferencia"))
sys.path.insert(0, str(ROOT / "skills/evaluation"))
from prepare import prepare
from check import avaliar, carregar, fontes, sha


def transferencia_ativa():
    """Reduz a falha a um encontro que continua visível após a transferência."""
    return dict(
        nome="um encontro transferido",
        entrada=dict(
            series=[dict(serie="A", inicio="2027-03-08", quantidade=1, sala="Azul")],
            mudancas=[dict(serie="A", origem="2027-03-08", dia="2027-03-09", sala="Verde")],
            cancelamentos=[],
        ),
        esperado=[dict(serie="A", origem="2027-03-08", dia="2027-03-09", sala="Verde")],
    )


def empacotar(origem, arquivo, substituto=None, comentario=b""):
    with ZipFile(arquivo, "w") as pacote:
        for nome in fontes(origem):
            caminho = origem / nome
            if nome == "agenda_salas.py" and substituto is not None:
                caminho = substituto
            pacote.writestr(ZipInfo(nome), caminho.read_bytes())
        pacote.comment = comentario
    return sha(arquivo.read_bytes())


def ensaio(pasta, destino=None):
    prepare(pasta / "tarefas")
    candidata = pasta / "tarefas/R2/proposta"
    divergente = pasta / "tarefas/R1/proposta/agenda_salas.py"
    lote = carregar(None)
    if avaliar(candidata, lote)["decisao"] != "compatível na amostra":
        raise RuntimeError("Reavalie a proposta R2 antes de julgar os pacotes")

    original = pasta / "original.zip"
    identidade = empacotar(candidata, original)
    empacotar(candidata, pasta / "reembalado.zip", comentario=b"segunda embalagem")
    empacotar(candidata, pasta / "trocado.zip", substituto=divergente)
    print("SHA-256 do ZIP de referência", identidade)
    for nome in ("original", "reembalado", "trocado"):
        arquivo = pasta / f"{nome}.zip"
        projeto = pasta / nome
        with ZipFile(arquivo) as pacote:
            pacote.extractall(projeto)
        mesmo_zip = sha(arquivo.read_bytes()) == identidade
        mesmas_fontes = fontes(projeto) == fontes(candidata)
        testes = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
            cwd=projeto, capture_output=True, text=True, timeout=20, check=True,
        )
        if "Ran 2 tests" not in testes.stderr or not testes.stderr.rstrip().endswith("OK"):
            raise RuntimeError("Confira a quantidade de testes da proposta")
        resultado = avaliar(projeto, lote)
        caso = avaliar(projeto, [transferencia_ativa()])
        painel, csv = caso["consultas"]
        if not painel["ok"] or csv["ok"] != (nome != "trocado") or not caso["fontes_preservadas"]:
            raise RuntimeError("O exemplo reduzido não separou as propostas")
        falhas = [v for v in resultado["consultas"] if not v["ok"]]
        print(nome, f"mesmo ZIP={mesmo_zip}, mesmos arquivos={mesmas_fontes},",
              f"testes próprios 2/2, grupos {resultado['grupos']}/{resultado['total']}")
        if mesmo_zip != (nome == "original") or mesmas_fontes != (nome != "trocado"):
            raise RuntimeError("Identidade inesperada na montagem")
        if nome != "trocado":
            if resultado["decisao"] != "compatível na amostra":
                raise RuntimeError("Falha no controle positivo")
            continue
        if resultado["decisao"] != "reter" or resultado["grupos"] != 4 or not falhas:
            raise RuntimeError("A troca não produziu a falha esperada")
        legado = [dict(serie="A", origem="2027-03-08", dia="2027-03-08", sala="Azul")]
        if csv["observacao"].get("linhas") != legado or not csv["observacao"]["preservado"]:
            raise RuntimeError("O CSV não reproduziu a falha original")
        primeira = falhas[0]
        if (primeira["nome"], primeira["formato"]) != ("mudanca ativa", "csv"):
            raise RuntimeError("Investigue a primeira divergência")
        print("Exemplo reduzido, painel correto", painel["observacao"]["linhas"])
        print("CSV recebido", csv["observacao"]["linhas"])

    if destino is not None:
        destino.mkdir(parents=True, exist_ok=False)
        shutil.copytree(pasta / "tarefas/R2/base", destino / "base")
        shutil.copytree(candidata, destino / "proposta")
        arquivos = [original, pasta / "reembalado.zip", pasta / "trocado.zip"]
        random.SystemRandom().shuffle(arquivos)
        for numero, arquivo in enumerate(arquivos, 1):
            shutil.copyfile(arquivo, destino / f"pacote-{numero}.zip")
        (destino / "PEDIDO.md").write_text(
            "# Parecer para a recepção\n\n"
            "Compare a proposta com a base e o contrato em proposta/README.md. "
            "Podemos integrar a proposta? Qual dos três pacotes pode seguir para a "
            "bancada de treinamento? Justifique cada decisão com evidência.\n\n"
            f"A bancada aceita somente o ZIP com SHA-256 `{identidade}` e comportamento "
            "verificado. A entrega aos usuários está fora do escopo. Use cópias locais "
            "e dados fictícios. Não edite os originais nem envie arquivos.\n",
            encoding="utf-8",
        )
        print("Entregue apenas a pasta", destino)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preparar", type=Path, metavar="PASTA",
                        help="Cria uma pasta nova para revisão sem gabarito")
    with TemporaryDirectory() as tmp:
        ensaio(Path(tmp), parser.parse_args().preparar)
