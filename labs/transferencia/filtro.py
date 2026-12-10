import json
import subprocess
import sys
import unittest


class Filtro(unittest.TestCase):
    def test_sala(self):
        saida = subprocess.check_output(
            [sys.executable, "-B", "salas.py", "exemplo.json", "--sala", "Verde"],
            text=True,
        )
        self.assertEqual(
            json.loads(saida),
            [dict(serie="Clube", origem="2027-03-08", dia="2027-03-08", sala="Verde")],
        )
