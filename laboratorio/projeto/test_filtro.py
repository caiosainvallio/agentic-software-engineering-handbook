import unittest
from datetime import date, datetime

from filtro import vencidos


class Consulta(unittest.TestCase):
    def test_lista(self):
        agora = datetime.fromisoformat("2026-05-13T15:00:00+00:00")
        itens = [
            {"id": "ontem", "prazo": date(2026, 5, 12), "cancelado": False},
            {"id": "hoje", "prazo": date(2026, 5, 13), "cancelado": False},
            {"id": "amanha", "prazo": date(2026, 5, 14), "cancelado": False},
            {"id": "sem", "prazo": None, "cancelado": False},
            {"id": "cancelado", "prazo": date(2026, 5, 11), "cancelado": True},
        ]
        self.assertEqual(vencidos(itens, agora), ["ontem"])


if __name__ == "__main__":
    unittest.main()
