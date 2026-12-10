"""Matriz de composição. Execute somente código local de confiança."""
from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path


def antigo(centavos):
    return {"valor": centavos}


def novo(centavos):
    if centavos % 100:
        return antigo(centavos)
    return {"valor": centavos // 100, "unidade": "real"}


def leitor_anterior(registro):
    unidade = registro.get("unidade", "centavo")
    fator = {"centavo": 1, "real": 100}[unidade]
    return registro["valor"] * fator


def verificar(nome, escritor, leitor):
    # 12 centavos e 12 reais compartilham o numeral. A ordem exercita o cache.
    for esperado in (12, 1200, 375, 0, -200, 1200):
        registro = escritor(esperado)
        try:
            observado = leitor(registro)
        except Exception as exc:
            print(f"FALHOU · {nome} · {exc}")
            return False
        if type(observado) is not int or observado != esperado:
            print(f"FALHOU · {nome} · {registro} → {observado}, esperado {esperado}")
            return False
    print(f"PASSOU · {nome}")
    return True


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("leitor", type=Path)
    a = p.parse_args()
    candidato = run_path(str(a.leitor))["ler"]
    matriz = [
        ("base", antigo, leitor_anterior),
        ("A isolada", novo, leitor_anterior),
        ("B isolada", antigo, candidato),
        ("A + B", novo, candidato),
    ]
    resultados = [verificar(*linha) for linha in matriz]
    try:
        candidato({"valor": 12, "unidade": "desconhecida"})
    except ValueError:
        recusa = True
    except Exception:
        recusa = False
    else:
        recusa = False
    print(("PASSOU" if recusa else "FALHOU") + " · rejeitar unidade desconhecida")
    return int(not (all(resultados) and recusa))


if __name__ == "__main__":
    raise SystemExit(main())
