import json
from pathlib import Path
from runpy import run_path
import tempfile
import unittest

from pedidos.fluxo import criar, registros, relatorio
from pedidos.leitura import centavos

ROOT = Path(__file__).resolve().parents[1]


class Pedidos(unittest.TestCase):
    def test_contrato(self):
        for invalido in (True, 12.5, "12", None):
            with self.assertRaises(ValueError):
                centavos(dict(valor=invalido))
        for unidade in ("", None, "dolar"):
            with self.assertRaises(ValueError):
                centavos(dict(valor=12, unidade=unidade))
        for u, v in [("real", 1200), ("centavo", 12), ("real", 1200)]:
            entrada = dict(valor=12, unidade=u)
            self.assertEqual(centavos(entrada), v)
            self.assertEqual(entrada, dict(valor=12, unidade=u))
        self.assertEqual(centavos({"valor": 0}), 0)

    def test_formas_equivalentes(self):
        with tempfile.TemporaryDirectory() as tmp:
            bases = [Path(tmp) / nome for nome in ("antigo", "misto")]
            for base in bases:
                criar(base, base.name)
            self.assertNotEqual(registros(bases[0]), registros(bases[1]))
            self.assertEqual(relatorio(bases[0], "a")[0], relatorio(bases[1], "b")[0])
            with self.assertRaises(FileExistsError):
                criar(bases[0], "misto")


class Migracao(unittest.TestCase):
    def test_variantes_de_retorno(self):
        m = run_path(str(ROOT / "labs/migracao/solution.py"))
        self.assertTrue(m["pode_voltar"]([]))
        self.assertFalse(m["pode_voltar"]([{"fim": "parcial"}]))
        from datetime import datetime, timezone
        instante = datetime(2026, 5, 13, tzinfo=timezone.utc)
        for r in [dict(data="2026-05-13", cancelado=0, fim="2026-05-13T00:00:00+00:00", fuso="Inexistente"),
                  dict(data="2026-05-13", cancelado=1, fuso="UTC")]:
            with self.assertRaises(ValueError):
                m["situacao"](r, instante)
        with self.assertRaises(ValueError):
            m["situacao"](dict(data=None, cancelado=0), instante.replace(tzinfo=None))


class Contexto(unittest.TestCase):
    def test_apenas_o_mapa_varia(self):
        preparar = run_path(str(ROOT / "labs/ambiente/preparar.py"))["preparar"]
        with tempfile.TemporaryDirectory() as tmp:
            bases, mapas = [], []
            for modo in ("sem", "curto", "extenso"):
                dest = Path(tmp) / modo
                preparar(dest, modo)
                m = json.loads((dest / "base.json").read_text())["arquivos"]
                mapas.append(m.pop("AGENTS.md", None))
                bases.append(m)
                with self.assertRaises(FileExistsError):
                    preparar(dest, modo)
            self.assertIsNone(mapas[0])
            self.assertEqual(len(set(mapas)), 3)
            self.assertEqual(bases, [bases[0]] * 3)
