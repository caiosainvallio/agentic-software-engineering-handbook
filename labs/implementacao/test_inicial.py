import unittest
from datetime import datetime
from agenda.dominio import catalogo, vencidos


class Dominio(unittest.TestCase):
    def test_lista_de_vencidos(self):
        agora = datetime.fromisoformat("2026-05-13T02:59:59+00:00")
        self.assertEqual(vencidos(catalogo(), agora), ["A"])
