import csv
import io
import unittest
from copy import deepcopy
from datetime import datetime, date

from agenda.dominio import catalogo, dia, selecionar, situacao, vencidos
from agenda.web import resposta

ANTES = datetime.fromisoformat("2026-05-13T02:59:59.999999+00:00")
DEPOIS = datetime.fromisoformat("2026-05-13T03:00:00+00:00")


class Contrato(unittest.TestCase):
    def test_fronteira_e_ordem(self):
        self.assertEqual(vencidos(catalogo(), ANTES), ["A"])
        self.assertEqual(vencidos(catalogo(), DEPOIS), ["Z", "A"])
        outro = datetime.fromisoformat("2026-05-12T23:00:00-04:00")
        self.assertEqual(vencidos(catalogo(), outro), ["Z", "A"])

    def test_cancelado_sem_data(self):
        item = dict(id="X", prazo=None, cancelado=True)
        self.assertEqual(situacao(item, dia(ANTES)), "Cancelado")
        for v in ("acompanhar", "vencidos"):
            self.assertEqual(selecionar([item], ANTES, v), [])

    def test_particao_sem_mutacao(self):
        itens = catalogo()
        copia = deepcopy(itens)
        for t in (ANTES, DEPOIS):
            grupos = [{i["id"] for i in selecionar(itens, t, v)} for v in ("acompanhar", "vencidos")]
            self.assertFalse(grupos[0] & grupos[1])
            self.assertEqual(grupos[0] | grupos[1], set("ZASF"))
            self.assertEqual(selecionar(itens, t, "todos"), copia)
        self.assertEqual(itens, copia)

    def test_historico_e_rejeicao_de_relogio_ambiguo(self):
        self.assertEqual(dia(datetime.fromisoformat("2018-01-13T02:30:00+00:00")), date(2018, 1, 13))
        with self.assertRaises(ValueError):
            dia(datetime(2026, 5, 13))

    def test_consulta_invalida(self):
        for path in ("/?visao=", "/?visao=outra", "/?visao=todos&visao=vencidos",
                     "/exportar?visao=x", "/?apagar=1"):
            self.assertEqual(resposta(path, ANTES)[0], 400)
        self.assertEqual(resposta("/inexistente", ANTES)[0], 404)

    def test_regressao_da_tela(self):
        status, _, html = resposta("/?visao=vencidos", ANTES)
        self.assertEqual(status, 200)
        self.assertIn("<td>A</td>", html)
        self.assertNotIn("<td>C</td>", html)

    def test_arquivo_tem_campos_de_negocio(self):
        _, _, dados = resposta("/exportar", ANTES)
        self.assertEqual(list(csv.reader(io.StringIO(dados))), [
            ["Edital", "Prazo", "Situação"], ["Z", "2026-05-12", "No prazo"],
            ["S", "Sem data", "Conferir prazo"], ["F", "2026-05-14", "No prazo"]])


if __name__ == "__main__":
    unittest.main()
