import csv
import io
import json
import subprocess
import sys
import unittest


class Excecao(unittest.TestCase):
    def test_cancelada_na_origem(self):
        def consultar(*args):
            return subprocess.check_output(
                [sys.executable, "-B", "salas.py", "exemplo.json", *args], text=True
            )

        linhas = json.loads(consultar())
        self.assertEqual(
            [(r["serie"], r["origem"]) for r in linhas],
            [
                ("Oficina", "2027-03-01"),
                ("Clube", "2027-03-08"),
                ("Oficina", "2027-03-15"),
            ],
        )
        self.assertEqual(list(csv.DictReader(io.StringIO(consultar("--csv")))), linhas)
