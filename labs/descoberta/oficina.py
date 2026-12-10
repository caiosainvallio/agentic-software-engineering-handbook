"""Entrevista guiada e verificação de previsões da decisão D1."""
import argparse
import json
from pathlib import Path

FALAS = {
    "rotina": "Ontem conferi os mesmos vencidos três vezes. Quero começar pelos que ainda preciso acompanhar.",
    "historico": "Na sexta precisei localizar um encerrado. Quero recuperar a lista original, inclusive cancelados.",
    "ausencia": "Quando não há data, ligo para confirmar. Se sumir, vou esquecer. Preciso de uma indicação para conferir.",
    "cancelamento": "Um cancelamento encerra o acompanhamento mesmo sem data. Não quero contá-lo como vencido.",
    "relogio": "Nesta carteira o último dia inteiro vale pelo calendário de São Paulo. Consultamos também datas antigas.",
    "arquivo": "Uso o arquivo para dividir a conferência. Preciso receber exatamente o que selecionei, na mesma ordem.",
    "excecao": "Um parceiro começa a enviar horários próprios no próximo ciclo. Ainda não decidimos qual regra vai valer.",
}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    grupo = p.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--perguntar", choices=FALAS)
    grupo.add_argument("--avaliar", type=Path)
    args = p.parse_args()
    if args.perguntar:
        print(FALAS[args.perguntar])
        return 0
    resposta = json.loads(args.avaliar.read_text())
    esperado = json.loads(Path(__file__).with_name("solution.json").read_text())
    acertos = 0
    for chave, valor in esperado.items():
        ok = resposta.get(chave) == valor
        print("COINCIDE" if ok else "REVER", chave)
        acertos += int(ok)
    print(f"{acertos}/{len(esperado)} previsões coincidem com D1")
    return int(acertos != len(esperado))


if __name__ == "__main__":
    raise SystemExit(main())
