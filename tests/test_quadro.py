"""S2. Verifique o protocolo sem exigir que uma máquina seja mais rápida."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
import unittest
from unittest.mock import patch

from labs.campo.pares import comparar_s2
from labs.integracao import piloto
from labs.integracao.quadro import Quadro


class Registro(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.q = Quadro(tmp.name, "v1")

    def reservar(self):
        return self.q.reservar("v1", "P2", "Ana", "produção")

    def test_disputa_atomica(self):
        barreira = Barrier(2, timeout=5)

        def pedir(nome):
            barreira.wait()
            return self.q.reservar("v1", "P2", nome, "produção")

        with ThreadPoolExecutor(2) as pool:
            reservas = list(pool.map(pedir, ["Ana", "Bia"]))
        self.assertEqual(reservas.count(None), 1)
        dono = reservas.index(None) ^ 1
        seq = self.q.publicar("v1", reservas[dono], "12 reais", "verificar", "P2")
        self.assertEqual(self.q.conferir("v1", seq)["dono"], ["Ana", "Bia"][dono])

    def test_repetir_publicacao_e_reler_so_novidades(self):
        chave = self.reservar()
        args = ("v1", chave, "12 reais", "verificar", "P2")
        seq = self.q.publicar(*args)
        self.assertEqual(self.q.publicar(*args), seq)
        self.assertEqual(self.q.novidades("v1", "Bia"), self.q.historico())
        self.assertEqual(self.q.novidades("v1", "Bia"), [])
        self.assertEqual(len(self.q.novidades("v1", "integrador")), 1)
        with self.assertRaises(ValueError):
            self.q.publicar("v1", chave, "12 centavos", "liberar", "P2")

    def test_correcao_tardia_invalida_parecer_sem_apagar_historico(self):
        chave = self.reservar()
        primeiro = self.q.publicar("v1", chave, "12", "aceitar", "unidade incerta")
        self.q.novidades("v1", "leitor")
        novo = self.q.publicar("v1", chave, "12 reais", "reter", "P2", primeiro)
        self.assertEqual(self.q.novidades("v1", "leitor"), [self.q.conferir("v1", novo)])
        self.assertEqual(self.q.historico()[1]["anterior"], primeiro)
        with self.assertRaises(ValueError):
            self.q.conferir("v1", primeiro)
        with self.assertRaises(ValueError):
            self.q.publicar("v1", chave, "outro", "aceitar", "P2", primeiro)
        with self.assertRaises(ValueError):
            self.q.interromper(chave)

    def test_interrupcao_libera_sem_revalidar_o_dono_antigo(self):
        antiga = self.reservar()
        self.q.interromper(antiga)
        atual = self.reservar()
        with self.assertRaises(ValueError):
            self.q.publicar("v1", antiga, "12", "reter", "P2")
        self.assertEqual(self.q.publicar("v1", atual, "12", "reter", "P2"), 1)

    def test_transacao_interrompida_desfaz_reserva(self):
        with self.assertRaises(InterruptedError), self.q.transacao() as db:
            db.execute("INSERT INTO reservas VALUES (1,'P2','Ana','produção','x')")
            raise InterruptedError
        self.assertTrue(self.reservar())

    def test_base_alterada_inclusive_retorno_ao_mesmo_nome(self):
        antiga = self.reservar()
        seq = self.q.publicar("v1", antiga, "12", "reter", "P2")
        self.q.trocar_base("v1", "v2")
        with self.assertRaises(ValueError):
            self.reservar()
        self.assertEqual(self.q.novidades("v2", "leitor"), [])
        self.q.trocar_base("v2", "v1")
        with self.assertRaises(ValueError):
            self.q.conferir("v1", seq)
        with self.assertRaises(ValueError):
            self.q.publicar("v1", antiga, "12", "reter", "P2")
        self.assertNotEqual(self.reservar(), antiga)
        self.assertEqual(len(self.q.historico()), 1)


class Integracao(unittest.TestCase):
    def test_copias_isoladas_e_retorno_real(self):
        with TemporaryDirectory() as tmp:
            pasta = Path(tmp)
            itens = [("P1", 12), ("P2", 1200), ("P3", 375), ("E4", -200)]
            r = piloto.rodada(pasta, "referência", "C", itens)
            self.assertEqual(r["saldos"], [1387, 1387, 1387, 397])
            self.assertEqual(r["divergencias"], ["P2", "E4"])
            self.assertEqual((r["composicao"], r["retorno"]), ("retida", "ponte"))
            a, b, c = [pasta / nome / "pedidos/leitura.py"
                       for nome in ("produtor", "leitor", "composicao")]
            self.assertFalse(a.samefile(b))
            self.assertNotEqual(a.read_bytes(), b.read_bytes())
            self.assertEqual(a.read_bytes(), c.read_bytes())

    def test_troca_entre_matriz_e_aceite_exige_nova_conferencia(self):
        integrar = piloto.integrar

        def alterar(pasta, ponte, *args):
            resultado = integrar(pasta, ponte, *args)
            with (ponte / "pedidos/leitura.py").open("a") as arquivo:
                arquivo.write("# revisão posterior")
            return resultado

        with TemporaryDirectory() as tmp, patch.object(piloto, "integrar", alterar):
            with self.assertRaisesRegex(ValueError, "base alterada"):
                piloto.rodada(Path(tmp), "deriva", "A", next(piloto.casos("fixo"))[2])

    def test_compensacao_conserva_saldo_e_revela_duas_divergencias(self):
        casos = list(piloto.casos("teste"))
        self.assertEqual([ordem for _, ordem, _ in casos], ["ABC", "BCA", "CAB"])
        with TemporaryDirectory() as tmp:
            r = piloto.rodada(Path(tmp), "compensação", "B", casos[1][2])
            self.assertEqual(len(set(r["saldos"])), 1)
            self.assertEqual(set(r["divergencias"]), {"E4", "P2"})


class Relato(unittest.TestCase):
    def setUp(self):
        self.linhas = [dict(tarefa="x", condicao=c, base="r", deteccao=d, aceite=t,
                            relogio=t, esforco=t+1, revisao=1, espera=0, duplicacoes=0,
                            reaberturas=0, falsos_aceites=0)
                       for c, d, t in (("A", 3, 8), ("B", 4, 6), ("C", 2, 5))]
        self.d = dict(tarefas=["x"], tipo="inéditos", teto=10, linhas=self.linhas)

    def test_pares_preservam_chave_e_esforco(self):
        r = comparar_s2(self.d)
        self.assertEqual(r["pares"]["x"], {"B_menos_C_deteccao": 2, "A_menos_C_aceite": 3})
        self.assertEqual(r["condicoes"]["C"]["esforco"], 6)
        self.assertEqual(r["condicoes"]["C"]["relogio"], 5)
        self.assertEqual(r["decisao"], "submeter C à revisão")

    def test_simulacao_perda_empate_teto_e_falso_aceite(self):
        for alteracao in (dict(falsos_aceites=1), dict(esforco=11), dict(deteccao=4),
                          dict(aceite=8, relogio=8), dict(aceite=None)):
            linhas = self.linhas[:2] + [{**self.linhas[2], **alteracao}]
            self.assertEqual(comparar_s2(dict(self.d, linhas=linhas))["decisao"], "manter L06")
        self.assertEqual(comparar_s2(dict(self.d, tipo="simulação"))["decisao"], "manter L06")

    def test_lacuna_preserva_custo_e_chave(self):
        self.linhas.pop()
        r = comparar_s2(self.d)
        self.assertIsNone(r["pares"]["x"]["B_menos_C_deteccao"])
        self.assertEqual(r["condicoes"]["A"]["esforco"], 9)
        self.assertFalse(r["completo"])

    def test_recusa_duplicata_base_divergente_e_medida_invalida(self):
        for alteracao in (dict(condicao="B"), dict(base="outra"), dict(espera=-1),
                          dict(esforco=float("nan")), dict(deteccao=True)):
            linhas = self.linhas[:2] + [{**self.linhas[2], **alteracao}]
            with self.assertRaises(ValueError):
                comparar_s2(dict(self.d, linhas=linhas))
