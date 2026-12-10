"""Servidor didático em loopback, com relógio fixo e dados fictícios."""
import argparse
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from runpy import run_path

from agenda.dominio import dia
from agenda.tela import visiveis
from agenda.web import resposta


def servidor(agora, tela=visiveis, porta=0):
    dia(agora)

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            status, tipo, corpo = resposta(self.path, agora, tela)
            dados = corpo.encode()
            self.send_response(status)
            self.send_header("Content-Type", tipo)
            self.send_header("Content-Length", str(len(dados)))
            self.send_header("Cache-Control", "no-store")
            if tipo.startswith("text/csv"):
                self.send_header("Content-Disposition", 'attachment; filename="editais.csv"')
            self.end_headers()
            self.wfile.write(dados)

        def log_message(self, *args):
            pass

    return HTTPServer(("127.0.0.1", porta), Handler)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--agora", type=datetime.fromisoformat, default="2026-05-13T02:59:59+00:00")
    p.add_argument("--porta", type=int, default=8765)
    p.add_argument("--tela", type=Path, help="adaptador Python local de confiança para L05")
    a = p.parse_args()
    tela = run_path(str(a.tela))["visiveis"] if a.tela else visiveis
    try:
        dia(a.agora)
    except ValueError as erro:
        p.error(str(erro))
    with servidor(a.agora, tela, a.porta) as http:
        print(f"http://127.0.0.1:{http.server_port}/", flush=True)
        try:
            http.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
