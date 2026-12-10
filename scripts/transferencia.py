"""Reproduza a calibração publicada. Nunca recebe dados de uma rodada reservada."""

import argparse
from datetime import date
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "labs/transferencia"))
sys.path.insert(1, str(Path(__file__).resolve().parents[1]))
from calibrar import calibrar, erros
from casos import casos
from check import avaliar, carregar, fontes
from labs.campo.pares import analisar
from preparar import montar, HERE
from retorno import ensaiar

REGISTRO = HERE / "evidencia.json"


def exigir(ok, motivo):
    if not ok:
        raise RuntimeError(motivo)


def suite(p, codigo, *sinais):
    r = subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
        cwd=p,
        text=True,
        capture_output=True,
        timeout=20,
    )
    exigir(r.returncode == codigo and all(s in r.stderr for s in sinais), r.stderr)


def executar(p, pacote):
    inicial = p / "candidata"
    if pacote:
        with ZipFile(pacote) as z:
            z.extractall(inicial)
    else:
        montar(inicial, "inicio")
    exigir(fontes(inicial) == fontes(HERE / "inicio"), "desafio divergente")
    suite(inicial, 0, "Ran 1 test", "OK")
    lote = carregar(None)
    base = avaliar(inicial, lote)
    exigir(
        base["grupos"] == 2 and base["decisao"] == "reter", "defeito inicial ausente"
    )
    shutil.copy(HERE / "regressao.py", inicial / "tests/test_excecao.py")
    suite(inicial, 1, "FAIL: test_cancelada_na_origem", "2027-03-08")
    shutil.copy(HERE / "referencia.py", inicial / "agenda_salas.py")
    suite(inicial, 0, "Ran 2 tests", "OK")
    outra = p / "segunda"
    montar(outra, "segunda")
    suite(outra, 0, "Ran 3 tests", "OK")
    shutil.copy(HERE / "filtro.py", inicial / "tests/test_filtro.py")
    suite(inicial, 1, "unrecognized arguments: --sala Verde")
    (inicial / "tests/test_filtro.py").unlink()
    extra = p / "variacao.json"
    extra.write_text(json.dumps(list(casos(date(2029, 12, 20)))))
    primeira = avaliar(inicial, carregar(extra))
    segunda = avaliar(outra, lote, True)
    exigir(
        primeira["decisao"] == segunda["decisao"] == "compatível na amostra",
        "referência reprovada",
    )
    ensaiar(inicial, outra, p / "retorno")
    matriz = calibrar(p / "controles")
    taxas = {k: erros(matriz, k) for k in ("antigo", "literal", "externo")}
    exigir(
        taxas["literal"] == dict(falso_aceite=3, falsa_recusa=1), "contraprova literal"
    )
    exigir(
        taxas["externo"] == dict(falso_aceite=0, falsa_recusa=0), "calibração externa"
    )
    pares = analisar(json.loads((HERE.parent / "campo/pares.json").read_text()))
    return dict(
        tipo="Calibração sintética pública. Transferência humana não medida.",
        primeira_com_variacao=primeira["grupos"],
        consultas_segunda=len(segunda["consultas"]),
        retorno="primeira versão recuperada para os comandos antigos, legado retido",
        propostas=matriz,
        erros=taxas,
        pares=pares,
    )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("--pacote", type=Path)
    a.add_argument("--registrar", action="store_true")
    x = a.parse_args()
    with TemporaryDirectory() as t:
        r = executar(Path(t), x.pacote)
    if x.registrar:
        REGISTRO.write_text(json.dumps(r, ensure_ascii=False, indent=2) + "\n")
    exigir(
        r == json.loads(REGISTRO.read_text()),
        "divergência no registro de transferência",
    )
    print(
        "Calibração reproduzida.",
        r["primeira_com_variacao"],
        "grupos na primeira etapa e",
        r["consultas_segunda"],
        "consultas na segunda.",
    )
