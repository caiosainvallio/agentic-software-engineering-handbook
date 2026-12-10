"""Aceite pela interface HTTP. Execute apenas adaptadores locais de confiança."""
import argparse
import csv
import io
import sys
from contextlib import contextmanager
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from runpy import run_path
from threading import Thread
from urllib.error import HTTPError
from urllib.parse import urlencode, urlsplit
from urllib.request import build_opener, ProxyHandler



class Tela(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.rows, self.link, self.celula = [], None, None
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "a" and dict(attrs).get("href", "").startswith("/exportar?"):
            self.link = dict(attrs)["href"]
        elif tag == "tr":
            self.rows.append([])
        elif tag == "td":
            self.celula = ""

    def handle_data(self, data):
        if self.celula is not None:
            self.celula += data

    def handle_endtag(self, tag):
        if tag == "td":
            self.rows[-1].append(self.celula)
            self.celula = None


@contextmanager
def local(agora, tela):
    from agenda.__main__ import servidor

    with servidor(datetime.fromisoformat(agora), tela) as http:
        t = Thread(target=http.serve_forever, kwargs={"poll_interval": 0.01})
        t.start()
        try:
            yield f"http://127.0.0.1:{http.server_port}"
        finally:
            http.shutdown()
            t.join()


def ler(base, caminho):
    with build_opener(ProxyHandler({})).open(base + caminho, timeout=4) as r:
        return r.headers.get_content_type(), r.read().decode()


def exigir(condicao, detalhe):
    if not condicao:
        raise ValueError(detalhe)


def verificar(base, visao, esperado):
    caminho = "/" if not visao else "/?" + urlencode({"visao": visao})
    tipo, html = ler(base, caminho)
    exigir(tipo == "text/html", tipo)
    tela = Tela(html)
    linhas = [r for r in tela.rows if r]
    ids = [r[0] for r in linhas]
    exigir(ids == list(esperado), f"tela {ids}, esperado {list(esperado)}")
    if not esperado:
        exigir("Nenhum edital nesta visão." in html, "falta estado vazio")
    exigir(tela.link and not urlsplit(tela.link).netloc, "falta exportação local")
    tipo, texto = ler(base, tela.link)
    arquivo = list(csv.reader(io.StringIO(texto)))
    exigir(tipo == "text/csv" and arquivo == [["Edital", "Prazo", "Situação"], *linhas],
           "arquivo diverge da tela")
    if "S" in ids:
        exigir(["S", "Sem data", "Conferir prazo"] in linhas, "sem data invisível")
    if "C" in ids:
        exigir(["C", "2026-05-10", "Cancelado"] in linhas, "cancelamento perdido")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("adaptador", type=Path, nargs="?")
    p.add_argument("--projeto", type=Path, help="raiz da cópia completa devolvida pelo executor")
    a = p.parse_args()
    if bool(a.projeto) == bool(a.adaptador):
        p.error("indique um adaptador ou --projeto PASTA")
    raiz = (a.projeto or Path(__file__).resolve().parents[2]).resolve()
    if not (raiz / "agenda/__init__.py").is_file():
        p.error("a pasta precisa conter agenda/__init__.py")
    sys.path.insert(0, str(raiz))
    from agenda.tela import visiveis
    tela = visiveis if a.projeto else run_path(str(a.adaptador))["visiveis"]
    total = acertos = 0
    for instante, casos in [
        ("2026-05-13T02:59:59+00:00", [("", "ZSF"), ("vencidos", "A"), ("todos", "ZASCF")]),
        ("2026-05-13T03:00:00+00:00", [("acompanhar", "SF"), ("vencidos", "ZA")]),
        ("2026-05-10T15:00:00+00:00", [("vencidos", ""), ("todos", "ZASCF")]),
    ]:
        with local(instante, tela) as base:
            for visao, esperado in casos:
                total += 1
                try:
                    verificar(base, visao, esperado)
                except (ValueError, HTTPError) as erro:
                    print("FALHOU", instante, visao or "inicial", erro)
                else:
                    acertos += 1
                    print("PASSOU", instante, visao or "inicial")
    print(f"{acertos}/{total} consultas")
    return int(acertos != total)


if __name__ == "__main__":
    raise SystemExit(main())
