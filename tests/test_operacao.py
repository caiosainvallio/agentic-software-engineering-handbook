from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import closing
import unittest

from labs.operacao.ensaio import abrir, executar, recuperar
from labs.operacao.solution import decidir
from labs.retomada.solution import decidir as retomar


class Operacao(unittest.TestCase):
    def test_retorno_alterado(self):
        with TemporaryDirectory() as t:
            p = Path(t) / "caso"
            self.assertEqual(executar(p, decidir, "incidente"), "interromper")
            (p / "estavel.py").write_bytes(b"raise AssertionError")
            with self.assertRaisesRegex(ValueError, "alterado"):
                recuperar(p)
            with closing(abrir(p)) as db:
                self.assertEqual(
                    db.execute("SELECT count(*) FROM reparos").fetchone()[0], 0
                )

    def test_sinal_ausente_nao_autoriza_reparo(self):
        with TemporaryDirectory() as t:
            p = Path(t) / "caso"
            executar(p, decidir, "sem-sinal")
            with self.assertRaisesRegex(ValueError, "investigação"):
                recuperar(p)

    def test_divergencia_posterior_reabre(self):
        with TemporaryDirectory() as t:
            p = Path(t) / "caso"
            executar(p, decidir, "incidente")
            self.assertEqual(recuperar(p), 1)
            with closing(abrir(p)) as db, db:
                db.execute("UPDATE reparos SET valor=0")
            with self.assertRaisesRegex(ValueError, "nova divergência"):
                recuperar(p)

    def test_deriva_mesmo_com_saida_compativel(self):
        s = dict(
            consultavel=True,
            recibo="igual",
            mesma_base=False,
            compativel=True,
            vigente=True,
            confirmado_local=True,
        )
        self.assertEqual(retomar(s), "revisar")

    def test_limite_e_erro_prevalecem(self):
        s = dict(
            pares=4,
            estorno_real=True,
            erros_tecnicos=0,
            divergencias=0,
            controle_ruim=0,
            telemetria=True,
        )
        self.assertEqual(decidir(s), "avancar")
        self.assertEqual(decidir(dict(s, pares=3)), "aguardar")
        self.assertEqual(decidir(dict(s, divergencias=1)), "interromper")
