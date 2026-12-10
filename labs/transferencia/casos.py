"""Casos didáticos públicos. As expectativas são enumeradas sem chamar a aplicação."""

from datetime import date, timedelta


def casos(inicio=date(2028, 2, 22)):
    a, b, c, d = [(inicio + timedelta(weeks=i)).isoformat() for i in range(4)]
    x = (inicio + timedelta(days=2)).isoformat()

    def serie(s, n, sala):
        return dict(serie=s, inicio=a, quantidade=n, sala=sala)

    def mudar(origem, dia, sala="Leste, 2"):
        return dict(serie="A", origem=origem, dia=dia, sala=sala)

    def cancelar(data):
        return dict(serie="A", data=data)

    def linha(origem, dia=None, sala="Sul", s="A"):
        return dict(serie=s, origem=origem, dia=dia or origem, sala=sala)

    def caso(nome, series, m, c, esperado):
        return dict(
            nome=nome,
            entrada=dict(series=series, mudancas=m, cancelamentos=c),
            esperado=esperado,
        )

    A = serie("A", 3, "Sul")
    B = serie("B", 1, "Sul")
    yield caso("antigo", [A], [], [cancelar(b)], [linha(a), linha(c)])
    yield caso(
        "mudanca ativa",
        [A],
        [mudar(b, x)],
        [],
        [linha(a), linha(b, x, "Leste, 2"), linha(c)],
    )
    yield caso(
        "cancelamento deslocado",
        [A],
        [mudar(b, d)],
        [cancelar(b)],
        [linha(a), linha(c)],
    )
    yield caso(
        "destino coincide",
        [A],
        [mudar(a, b, "Sul")],
        [cancelar(b)],
        [linha(a, b), linha(c)],
    )
    yield caso(
        "series distintas",
        [B, A],
        [],
        [cancelar(a), cancelar(a)],
        [linha(a, s="B"), linha(b), linha(c)],
    )
    yield caso(
        "empate e ordem",
        [B, A],
        [mudar(c, a, "Sul"), mudar(b, a, "Átrio")],
        [],
        [linha(a), linha(c, a), linha(a, s="B"), linha(b, a, "Átrio")],
    )
    yield caso(
        "sem encontros", [serie("A", 1, "Sul")], [mudar(a, d)], [cancelar(a)], []
    )


def consultas(caso, segunda):
    yield None, caso["esperado"]
    if segunda:
        salas = {s["sala"] for s in caso["entrada"]["series"]}
        salas.update(m["sala"] for m in caso["entrada"]["mudancas"])
        for sala in sorted(salas | {"Inexistente"}):
            yield sala, [r for r in caso["esperado"] if r["sala"] == sala]
