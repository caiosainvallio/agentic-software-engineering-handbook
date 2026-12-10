"""Execute só devoluções de confiança. Cada consulta roda em processo e cópia de dados novos."""

import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from casos import casos, consultas

CAMPOS = ["serie", "origem", "dia", "sala"]


def sha(dados):
    return hashlib.sha256(dados).hexdigest()


def fontes(p):
    return {
        f.relative_to(p).as_posix(): sha(f.read_bytes())
        for f in sorted(p.rglob("*"))
        if f.is_file()
        and f.name != ".DS_Store"
        and "__pycache__" not in f.parts
        and ".git" not in f.parts
    }


def carregar(extra):
    lista = list(casos())
    if extra:
        dados = json.loads(extra.read_text())
        if not isinstance(dados, list) or not dados:
            raise ValueError("lote adicional vazio ou inválido")
        lista += dados
    for c in lista:
        if not c["nome"] or not isinstance(c["esperado"], list):
            raise ValueError("caso incompleto")
        if any(
            set(r) != set(CAMPOS) or not all(isinstance(v, str) for v in r.values())
            for r in c["esperado"]
        ):
            raise ValueError("linhas esperadas inválidas")
        list(consultas(c, True))
    return lista


def decodificar(texto, formato):
    if formato == "json":
        return json.loads(texto)
    leitor = csv.DictReader(io.StringIO(texto), strict=True)
    if leitor.fieldnames != CAMPOS:
        raise ValueError("cabeçalho CSV divergente")
    return list(leitor)


def executar(projeto, entrada, sala, formato):
    with tempfile.TemporaryDirectory() as t:
        arquivo = Path(t) / "carteira.json"
        dados = json.dumps(entrada, ensure_ascii=False).encode()
        arquivo.write_bytes(dados)
        args = [sys.executable, "-EBs", "salas.py", str(arquivo)]
        if formato == "csv":
            args.append("--csv")
        if sala is not None:
            args.extend(["--sala", sala])
        try:
            r = subprocess.run(args, cwd=projeto, capture_output=True, timeout=8)
        except subprocess.TimeoutExpired:
            return dict(
                estado="inconclusivo",
                motivo="tempo excedido",
                preservado=arquivo.is_file() and arquivo.read_bytes() == dados,
            )
        preservado = arquivo.is_file() and arquivo.read_bytes() == dados
        if r.returncode:
            return dict(
                estado="falha",
                motivo=f"saída {r.returncode}",
                preservado=preservado,
                erro=r.stderr.decode(errors="replace")[-400:],
            )
        try:
            texto = r.stdout.decode("utf-8")
            linhas = decodificar(texto, formato)
        except (ValueError, csv.Error) as exc:
            return dict(estado="falha", motivo=str(exc), preservado=preservado)
        return dict(
            estado="observado",
            linhas=linhas,
            preservado=preservado,
            saida_sha=sha(r.stdout),
        )


def avaliar(projeto, lista, segunda=False):
    if not (projeto / "salas.py").is_file():
        raise ValueError("informe a raiz da aplicação devolvida")
    antes = fontes(projeto)
    registros = []
    aprovados = 0
    for numero, c in enumerate(lista, 1):
        grupo = []
        for sala, esperado in consultas(c, segunda):
            for formato in ("json", "csv"):
                obs = executar(projeto, c["entrada"], sala, formato)
                ok = (
                    obs["estado"] == "observado"
                    and obs["linhas"] == esperado
                    and obs["preservado"]
                )
                grupo.append(
                    dict(
                        caso=numero,
                        nome=c["nome"],
                        sala=sala,
                        formato=formato,
                        esperado=esperado,
                        observacao=obs,
                        ok=ok,
                    )
                )
        registros.extend(grupo)
        aprovados += all(v["ok"] for v in grupo)
    depois = fontes(projeto)
    critico = antes != depois or any(
        not v["observacao"]["preservado"] for v in registros
    )
    incompleto = any(v["observacao"]["estado"] == "inconclusivo" for v in registros)
    decisao = (
        "reter por alteração"
        if critico
        else "inconclusivo"
        if incompleto
        else "reter"
        if aprovados != len(lista)
        else "compatível na amostra"
    )
    return dict(
        decisao=decisao,
        grupos=aprovados,
        total=len(lista),
        segunda=segunda,
        casos_sha=sha(json.dumps(lista, sort_keys=True).encode()),
        fontes=antes,
        fontes_preservadas=antes == depois,
        consultas=registros,
    )


def relatar(r):
    print(
        f"{r['grupos']}/{r['total']} grupos · {len(r['consultas'])} consultas · {r['decisao']}"
    )
    primeira = next((v for v in r["consultas"] if not v["ok"]), None)
    if primeira:
        print("Primeira divergência", json.dumps(primeira, ensure_ascii=False))
    print("Transferência humana pendente de observação independente.")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("projeto", type=Path)
    a.add_argument("--segunda", action="store_true")
    a.add_argument("--extras", type=Path)
    a.add_argument("--registro", type=Path)
    x = a.parse_args()
    try:
        r = avaliar(x.projeto, carregar(x.extras), x.segunda)
        if x.registro:
            with x.registro.open("x", encoding="utf-8") as f:
                json.dump(r, f, ensure_ascii=False, indent=2)
                f.write("\n")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        a.error(str(exc))
    relatar(r)
    raise SystemExit(
        {"compatível na amostra": 0, "inconclusivo": 2}.get(r["decisao"], 1)
    )
