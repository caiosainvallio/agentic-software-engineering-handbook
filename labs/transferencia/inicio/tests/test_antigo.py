import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class Antigo(unittest.TestCase):
    def test_cancelamento_simples(self):
        base = dict(
            series=[dict(serie="A", inicio="2027-01-04", quantidade=2, sala="Sul")],
            mudancas=[],
            cancelamentos=[dict(serie="A", data="2027-01-04")],
        )
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "base.json"
            p.write_text(json.dumps(base))
            saida = subprocess.check_output(
                [sys.executable, "-B", "salas.py", str(p)], text=True
            )
            self.assertEqual(
                json.loads(saida),
                [dict(serie="A", origem="2027-01-11", dia="2027-01-11", sala="Sul")],
            )
