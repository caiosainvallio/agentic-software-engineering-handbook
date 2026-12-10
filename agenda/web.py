"""Consulta local somente para a amostra sintética."""
import csv
from html import escape
from io import StringIO
from urllib.parse import parse_qs, urlencode, urlsplit

from agenda.dominio import VISOES, catalogo, dia, selecionar, situacao
from agenda.tela import visiveis

CABECALHO = ["Edital", "Prazo", "Situação"]
ESTILO = """
body{max-width:46rem;margin:3rem auto;padding:0 1rem;color:#142e3d;font:1.05rem/1.55 system-ui}
h1{line-height:1.2} small{color:#215853} a{color:#00615b} select,button{font:inherit;padding:.42rem}
button{background:#064c50;color:white;border:2px solid #064c50;border-radius:.3rem}
fieldset{border:1px solid #81999a;margin:0 0 1rem}label{display:inline-block;padding:.4rem}
table{width:100%;border-collapse:collapse;margin:1rem 0}
th,td{padding:.45rem;text-align:left;border-bottom:1px solid #cad9d9}
thead{background:#e3f1ed} :focus-visible{outline:3px solid #a93c05;outline-offset:3px}
"""


def linhas(itens, hoje):
    return [[i["id"], i["prazo"].isoformat() if i["prazo"] else "Sem data",
             situacao(i, hoje)] for i in itens]


def pagina(linhas_tela, visao, hoje):
    opcoes = "".join(
        f'<label><input type="radio" name="visao" value="{v}"'
        f'{" checked" if v == visao else ""}> {nome}</label>'
        for v, nome in VISOES.items())
    cab = "".join(f'<th scope="col">{c}</th>' for c in CABECALHO)
    corpo = "".join('<tr>' + ''.join(f'<td>{escape(c)}</td>' for c in linha)
                    + '</tr>' for linha in linhas_tela)
    tabela = (f'<table><caption>{VISOES[visao]}</caption><thead><tr>{cab}</tr></thead>'
              f'<tbody>{corpo}</tbody></table>' if corpo else
              '<p>Nenhum edital nesta visão.</p>')
    link = "/exportar?" + urlencode({"visao": visao})
    return f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{VISOES[visao]} · Agenda de editais</title><style>{ESTILO}</style>
<main><small>OFICINA · DADOS FICTÍCIOS</small><h1>Agenda de editais</h1>
<p>Consulta em {hoje:%d/%m/%Y}, pelo calendário de São Paulo. O relógio está fixo.</p>
<form action="/" method="get"><fieldset><legend>Mostrar</legend>{opcoes}</fieldset>
<button>Aplicar</button></form>
<h2>{VISOES[visao]}</h2>{tabela}
<p><a href="{link}">Exportar esta visão em CSV</a></p>
<p>Em Acompanhar, confira também os itens sem data. Todos inclui cancelados e vencidos.
O cadastro desta oficina é uma fotografia. A consulta não determina elegibilidade.</p></main></html>"""


def resposta(url, agora, tela=visiveis):
    partes = urlsplit(url)
    texto = "text/plain; charset=utf-8"
    if partes.path not in ("/", "/exportar"):
        return 404, texto, "Página inexistente"
    campos = parse_qs(partes.query, keep_blank_values=True)
    valores = campos.get("visao", ["acompanhar"])
    if set(campos) - {"visao"} or len(valores) != 1 or valores[0] not in VISOES:
        return 400, texto, "Selecione uma única visão válida"
    visao = valores[0]
    itens, hoje = catalogo(), dia(agora)
    if partes.path == "/exportar":
        buf = StringIO(newline="")
        writer = csv.writer(buf)
        writer.writerows([CABECALHO, *linhas(selecionar(itens, agora, visao), hoje)])
        return 200, "text/csv; charset=utf-8", buf.getvalue()
    return 200, "text/html; charset=utf-8", pagina(linhas(tela(itens, agora, visao), hoje), visao, hoje)
