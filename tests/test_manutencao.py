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
    def setUp(self):
        ambiente = run_path(str(ROOT / "labs/ambiente/preparar.py"))
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.raiz = Path(pasta.name)
        self.preparar = ambiente["preparar"]
        self.modos = ("sem", "curto", "extenso", "hierarquico", "obsoleto")
        self.assertEqual(ambiente["MODOS"], self.modos)
        for modo in self.modos:
            self.preparar(self.raiz / modo, modo)

    def test_apenas_o_mapa_varia(self):
        bases = []
        for modo in self.modos:
            dest = self.raiz / modo
            with self.assertRaises(FileExistsError):
                self.preparar(dest, modo)
            arquivos = json.loads((dest / "base.json").read_text())["arquivos"]
            mapas = set()
            if modo != "sem":
                mapas.add("AGENTS.md")
            if modo in ("hierarquico", "obsoleto"):
                mapas.update(("pedidos/CONTEXT.md", "tests/CONTEXT.md"))
            esperado = {"README.md", "docs/primeira-versao.md", "tests/test_legado.py",
                        "pedidos/__init__.py", "pedidos/__main__.py", "pedidos/CONTRATO.md",
                        "pedidos/fluxo.py", "pedidos/leitura.py"}
            self.assertEqual(set(arquivos), esperado | mapas)
            self.assertEqual({str(f.relative_to(dest)) for f in dest.rglob("*") if f.is_file()},
                             esperado | mapas | {"base.json"})
            self.assertEqual((dest / "pedidos/leitura.py").read_bytes(),
                             (ROOT / "labs/ambiente/starter.py").read_bytes())
            bases.append({f: arquivos[f] for f in esperado})
        self.assertEqual(bases, [bases[0]] * len(self.modos))

    def test_hierarquia_preserva_pistas_do_curto(self):
        curto = (self.raiz / "curto/AGENTS.md").read_text()
        extenso = (self.raiz / "extenso/AGENTS.md").read_text()
        self.assertTrue(extenso.startswith(curto))
        self.assertGreater(len(extenso), len(curto))
        dest = self.raiz / "hierarquico"
        indice = (dest / "AGENTS.md").read_text()
        pistas = []
        for nome in ("pedidos/CONTEXT.md", "tests/CONTEXT.md"):
            self.assertIn(nome, indice)
            pistas.append((dest / nome).read_text().strip())
        self.assertEqual(curto.split("\n\n", 1)[1].strip(), " ".join(pistas))
        self.assertIn("pedidos/CONTRATO.md", pistas[0])
        self.assertIn("teste inicial cobre apenas o acervo antigo", pistas[1])

    def test_apenas_um_caminho_muda_e_ainda_resolve(self):
        d, e = self.raiz / "hierarquico", self.raiz / "obsoleto"
        for nome in ("AGENTS.md", "tests/CONTEXT.md"):
            self.assertEqual((d / nome).read_bytes(), (e / nome).read_bytes())
        vigente, historico = "pedidos/CONTRATO.md", "docs/primeira-versao.md"
        fonte = (d / "pedidos/CONTEXT.md").read_text()
        antiga = (e / "pedidos/CONTEXT.md").read_text()
        self.assertEqual(fonte.count(vigente), 1)
        self.assertEqual(antiga, fonte.replace(vigente, historico))
        self.assertIn("P1", (e / vigente).read_text())
        self.assertIn("primeira versão", (e / historico).read_text())
