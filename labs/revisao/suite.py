from datetime import date, datetime
from filtro import vencidos
import unittest


class Consulta(unittest.TestCase):
    def test_hoje(self):
        itens = [dict(id="Z", prazo=date(2026, 5, 12), cancelado=False)]
        agora = datetime.fromisoformat("2026-05-12T16:00:00+00:00")
        self.assertEqual(vencidos(itens, agora), [])

    def test_ordem(self):
        itens = [dict(id=k, prazo=date(2026, 5, 12), cancelado=False) for k in "ZA"]
        agora = datetime.fromisoformat("2026-05-13T16:00:00+00:00")
        self.assertEqual(vencidos(itens, agora), ["Z", "A"])
