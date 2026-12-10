import unittest
from pedidos.leitura import centavos


class Legado(unittest.TestCase):
    def test_acervo(self):
        self.assertEqual(centavos({"valor": -200}), -200)
        self.assertEqual(centavos({"valor": 12}), 12)
