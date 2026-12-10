"""Reproduz a oficina e compara o registro publicado, sem caminhos pessoais."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "labs/ambiente"))
from preparar import preparar

REGISTRO = ROOT / "labs/evidencia.json"


def exigir(condicao, detalhe):
    if not condicao:
        raise SystemExit(detalhe)


def ensaiar(pasta, pacote=None):
    eventos = []

    def rodar(nome, args, codigo, sinais, cwd=ROOT):
        p = subprocess.run([sys.executable, "-B", *args], cwd=cwd, capture_output=True,
                           text=True, timeout=60)
        exigir(p.returncode == codigo and all(s in p.stdout for s in sinais),
               f"{nome}: saída {p.returncode}\n{p.stdout}\n{p.stderr}")
        eventos.append(dict(ensaio=nome, saida=p.returncode, observacoes=sinais))
        return p.stdout

    for arquivo, codigo, placar in [("starter", 1, "6/18"), ("solution", 0, "18/18")]:
        rodar("L03 " + arquivo, ["labs/migracao/check.py", f"labs/migracao/{arquivo}.py"],
              codigo, [placar + " verificações", "Escrita por posição falhou", "perderia H"])
    rodar("L06 composição", ["labs/integracao/matriz.py"], 0,
          ["antigo ponte 1387 correto", "antigo parcial 1387 correto", "misto ponte 1387 correto",
           "misto parcial 397 diverge", "Retorno à ponte confirmado sobre a mesma base mista"])
    rodar("L04 estado", ["labs/ambiente/isolamento.py"], 0,
          ["acervos independentes", "mesmo caminho recusada", "Leitura cruzada possível"])
    for modo in ("sem", "curto", "extenso"):
        alvo = pasta / modo
        if pacote and modo == "curto":
            with ZipFile(pacote) as z:
                z.extractall(alvo)
        else:
            preparar(alvo, modo)
        manifesto = json.loads((alvo / "base.json").read_text())
        for nome, sha in manifesto["arquivos"].items():
            exigir(hashlib.sha256((alvo / nome).read_bytes()).hexdigest() == sha, nome)
        rodar("L04 antes " + modo, ["labs/ambiente/check.py", alvo], 1,
              ["PASSOU antigo", "FALHOU misto", "FALHOU invalido", "1/3 grupos"])
        shutil.copy(ROOT / "pedidos/leitura.py", alvo / "pedidos/leitura.py")
        rodar("L04 depois " + modo, ["labs/ambiente/check.py", alvo], 0, ["3/3 grupos"])

    # A condição curta corresponde ao desafio distribuído ao leitor.
    alvo = pasta / "curto"
    base = pasta / "mista.sqlite"
    rastro = pasta / "rastro.json"
    csv = pasta / "corrigido.csv"
    rodar("Carga sintética", ["-m", "pedidos", "criar", base, "--formato", "misto"], 0, [], alvo)
    texto = rodar("Exportação corrigida", ["-m", "pedidos", "exportar", base, "--rastro", rastro],
                  0, ["P2,1200", "E4,-200"], alvo)
    csv.write_bytes(texto.encode())
    sha = hashlib.sha256(csv.read_bytes()).hexdigest()
    exigir(sha == json.loads(rastro.read_text())["csv_sha256"], "CSV diferente do rastro")
    negar = pasta / "negar.py"
    negar.write_text("def permitido(*args): return False\n")
    for nome, politica, codigo, placar in [
        ("inicial", ROOT / "labs/autoridade/starter.py", 1, "2/15 casos · 12 gravações indevidas"),
        ("nega tudo", negar, 1, "14/15 casos · 0 gravações indevidas"),
        ("referência", ROOT / "labs/autoridade/solution.py", 0, "15/15 casos · 0 gravações indevidas"),
    ]:
        rodar("L08 " + nome, ["labs/autoridade/check.py", politica, "--csv", csv], codigo, [placar])

    # Confirme que a avaliação executa também o exportador da cópia devolvida.
    fonte = alvo / "pedidos/fluxo.py"
    fonte.write_text(fonte.read_text().replace("saida.writerow([pedido, valor])",
                                               "saida.writerow([pedido, abs(valor)])"))
    rodar("L04 estorno adulterado", ["labs/ambiente/check.py", alvo], 1,
          ["FALHOU antigo", "FALHOU misto", "PASSOU invalido", "1/3 grupos"])
    return dict(tipo="Controles determinísticos em dados sintéticos. Sem sessões de modelo.",
                csv_sha256=sha, verificacoes=eventos)


def conferir(pacote=None, registrar=False):
    with tempfile.TemporaryDirectory() as tmp:
        resultado = ensaiar(Path(tmp), pacote)
    if registrar:
        REGISTRO.write_text(json.dumps(resultado, ensure_ascii=False, indent=2) + "\n")
    exigir(resultado == json.loads(REGISTRO.read_text()), "Resultados divergem de labs/evidencia.json")
    print("Oficina reproduzida.", len(resultado["verificacoes"]), "controles. CSV", resultado["csv_sha256"])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--registrar", action="store_true", help="atualiza o registro local após revisar os critérios")
    p.add_argument("--pacote", type=Path, help="ZIP de Pedidos de confiança para a condição curta")
    a = p.parse_args()
    conferir(a.pacote, a.registrar)
