"""Reprodução local das partes VI e VII. Resultados esperados sob controle de versão."""

from pathlib import Path
import json
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    registros = []

    def rodar(nome, cmd, codigo, *sinais):
        r = subprocess.run(
            [sys.executable, "-B", *cmd.split()],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )
        if r.returncode != codigo or not all(s in r.stdout for s in sinais):
            raise SystemExit(f"{nome}: {r.returncode}\n{r.stdout}\n{r.stderr}")
        registros.append(dict(ensaio=nome, saida=codigo, observacoes=list(sinais)))
        print("OK", nome)

    rodar(
        "L06 composição",
        "labs/integracao/concorrencia.py",
        0,
        "A+B [12, 12, 375, -2]",
        "retorno [12, 1200, 375, -200]",
    )
    rodar(
        "L08 autorização",
        "labs/autoridade/check.py labs/autoridade/solution.py",
        0,
        "15/15 casos · 0 gravações indevidas",
    )
    rodar(
        "L09 inicial",
        "labs/retomada/check.py labs/retomada/starter.py",
        1,
        "3/10 retomadas",
        "FALHOU depois enviar efeitos 1",
    )
    rodar(
        "L09 referência",
        "labs/retomada/check.py labs/retomada/solution.py",
        0,
        "10/10 retomadas",
        "PASSOU depois confirmar efeitos 1",
        "PASSOU outra-base revisar efeitos 1",
    )
    rodar(
        "L10 inicial",
        "labs/operacao/check.py labs/operacao/starter.py",
        1,
        "4/11 cenários",
        "FALHOU incidente avancar 4 entregas",
    )
    rodar(
        "L10 referência",
        "labs/operacao/check.py labs/operacao/solution.py",
        0,
        "11/11 cenários",
        "Conferência externa íntegra após duas recuperações",
    )
    rodar(
        "Regressão na candidata",
        "labs/operacao/regressao.py labs/operacao/candidata.py",
        1,
        "2/4 conversões",
        "200 esperado -200",
    )
    rodar(
        "Regressão na estável",
        "labs/operacao/regressao.py pedidos/leitura.py",
        0,
        "4/4 conversões",
    )
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "parar.py"
        p.write_text('def decidir(s): return "interromper"\n')
        r = subprocess.run(
            [sys.executable, "-B", "labs/operacao/check.py", str(p)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )
        if (
            r.returncode != 1
            or "FALHOU saudavel" not in r.stdout
            or "7/11 cenários" not in r.stdout
        ):
            raise SystemExit(r.stdout + r.stderr)
        registros.append(
            dict(
                ensaio="Interromper sempre",
                saida=1,
                observacoes=["7/11 cenários", "FALHOU saudavel"],
            )
        )
    arquivo = ROOT / "labs/evidencia-operacao.json"
    if sys.argv[1:] == ["--registrar"]:
        arquivo.write_text(json.dumps(registros, ensure_ascii=False, indent=2) + "\n")
    if registros != json.loads(arquivo.read_text()):
        raise SystemExit("Divergência no registro de operação")
    print("Operação reproduzida. Nove controles.")


if __name__ == "__main__":
    main()
