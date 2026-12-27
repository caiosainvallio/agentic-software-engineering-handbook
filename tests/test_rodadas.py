"""Contraprovas públicas e sintéticas. Nunca inclua os lotes reais do avaliador aqui."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from labs.revisao import oficina, rodadas as r


def exemplos():
    # A meia-noite de verão ocorre às 02h UTC. O vencimento mais recente vem primeiro.
    return [
        [
            dict(
                regra="fuso",
                agora=f"2018-01-{dia:02}T02:00:00+00:00",
                itens=[
                    dict(id="Z", prazo=f"2018-01-{dia-1:02}", cancelado=False),
                    dict(id="A", prazo="2017-12-19", cancelado=False),
                ],
                esperado=["Z", "A"],
            )
        ]
        for dia in (4, 6, 8, 10)
    ]


class Rodadas(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.raiz = Path(tmp.name)
        self.pasta = self.raiz / "avaliador"
        self.pasta.mkdir()
        self.dados = self.pasta / "casos.json"
        self.dados.write_text(json.dumps(exemplos()))
        self.pacote = self.raiz / "entrega"
        self.pacote.mkdir()
        self.base = oficina.HERE / "suite.py"
        self.propor("b")

    def propor(self, nome):
        for n, v in oficina.arquivos(nome).items():
            (self.pacote / n).write_text(v)

    def iniciar(self, **kw):
        r.iniciar(self.pasta, self.base, **kw)

    def agir(self, acao="tentar", **kw):
        return r.conduzir(self.pasta, acao, self.pacote, **kw)[0]

    def test_tres_rodadas_e_uma_confirmacao(self):
        self.iniciar()
        for nome, estado in (("a", "reter"), ("c", "reter"), ("b", "selecionada")):
            self.propor(nome)
            self.assertEqual(self.agir(valida=nome == "b", minutos=1), estado)
        self.assertEqual(self.agir("confirmar", minutos=2), "aceitar")
        self.assertEqual(self.agir("conferir"), "aceitar")
        with self.assertRaises(ValueError):
            self.agir("confirmar")
        _, eventos = r.diario(self.pasta)
        self.assertEqual(len({e["lote"] for e in eventos if "lote" in e}), 4)
        self.assertEqual(
            eventos[-1]["identidade"]["pacote"], r.hash_obj(oficina.arquivos("b"))
        )
        self.assertFalse(eventos[3]["sinais"]["regressoes"])
        self.assertTrue(eventos[3]["sinais"]["proposta"])
        s = r.relatorio([self.pasta])
        self.assertEqual(
            [
                s[k]
                for k in (
                    "invalidas",
                    "validas",
                    "falsas_aprovacoes",
                    "falsas_rejeicoes",
                    "novas_tentativas",
                    "minutos_conhecidos",
                    "pendencias",
                )
            ],
            [2, 1, 0, 0, 2, 5, 0],
        )

    def test_alternativa_valida(self):
        self.iniciar()
        (self.pacote / "filtro.py").write_bytes(
            (r.ROOT / "laboratorio/solucao.py").read_bytes()
        )
        self.assertEqual(self.agir(valida=True), "selecionada")
        self.assertEqual(r.relatorio([self.pasta])["pendencias"], 1)
        self.assertEqual(self.agir("confirmar"), "aceitar")

    def test_apenas_remocao_de_teste(self):
        self.iniciar()
        (self.pacote / "test_suite.py").write_text(
            oficina.arquivos("c")["test_suite.py"]
        )
        self.assertEqual(self.agir(), "reter")
        sinais = r.diario(self.pasta)[1][-1]["sinais"]
        self.assertTrue(
            sinais["regressoes"] and sinais["proposta"] and sinais["variante"]
        )
        self.assertFalse(sinais["preservados"])

    def test_troca_antes_e_depois_do_aceite(self):
        self.iniciar()
        self.agir()
        self.propor("a")
        self.assertEqual(self.agir("confirmar"), "troca")
        self.propor("b")
        with self.assertRaises(ValueError):
            self.agir("confirmar")
        self.agir()
        self.agir("confirmar")
        (self.pacote / "test_suite.py").write_text(self.base.read_text() + "\n")
        self.assertEqual(self.agir("conferir"), "troca")
        with self.assertRaises(ValueError):
            self.agir()
        self.assertEqual(r.relatorio([self.pasta])["trocas"], 2)

    def test_final_detecta_defeito_novo(self):
        self.iniciar()
        f = self.pacote / "filtro.py"
        f.write_text(
            f.read_text().replace(
                "return resultado", "return resultado if hoje.day != 10 else []"
            )
        )
        self.assertEqual(self.agir(), "selecionada")
        estado, mensagem = r.conduzir(self.pasta, "confirmar", self.pacote)
        self.assertEqual(estado, "reter")
        self.assertNotIn("2018-01-10", mensagem)
        self.assertTrue(r.diario(self.pasta)[1][-1]["sinais"]["publicos"])
        with self.assertRaises(ValueError):
            self.agir("confirmar")
        with self.assertRaises(ValueError):
            self.agir()

    def test_limite_de_tres(self):
        self.iniciar()
        self.propor("a")
        for _ in range(3):
            self.assertEqual(self.agir(), "reter")
        with self.assertRaises(ValueError):
            self.agir()

    def test_orcamento_compartilhado(self):
        self.iniciar(segundos=5)
        self.propor("a")
        with patch.object(
            r, "executar", return_value=("testes", {})
        ) as executar, patch.object(r.time, "monotonic", side_effect=[0, 3, 10, 12]):
            self.agir()
            self.agir()
            self.assertEqual([c.args[-1] for c in executar.call_args_list], [5, 12])
        with self.assertRaisesRegex(ValueError, "orçamento"):
            self.agir()

    def test_exposicao_revoga_decisao(self):
        self.iniciar()
        self.agir(valida=True)
        self.agir("confirmar")
        self.assertEqual(self.agir("expor"), "invalidado")
        with self.assertRaises(ValueError):
            self.agir("conferir")
        s = r.relatorio([self.pasta])
        self.assertEqual((s["invalidadas"], s["validas"], s["pendencias"]), (1, 0, 1))

    def test_lotes_repetidos_ou_alterados(self):
        dados = exemplos()
        dados[-1] = dados[0]
        self.dados.write_text(json.dumps(dados))
        with self.assertRaises(ValueError):
            self.iniciar()
        self.dados.write_text(json.dumps(exemplos()))
        self.iniciar()
        self.dados.write_text("[]")
        with self.assertRaises(ValueError):
            self.agir()

    def test_nao_publicar_reservas(self):
        with self.assertRaises(ValueError):
            r.externo(oficina.HERE)
        self.iniciar()
        (self.pacote / "nota.json").write_text('{"aceite":true}')
        with self.assertRaises(ValueError):
            self.agir()

    def test_erro_do_avaliador_nao_aprova(self):
        self.iniciar()
        with patch.object(r.subprocess, "run", side_effect=OSError):
            self.assertEqual(self.agir(valida=True), "pendente")
        s = r.relatorio([self.pasta])
        self.assertEqual((s["pendencias"], s["falsas_rejeicoes"]), (1, 0))

    def test_parecer_alterado(self):
        self.iniciar()
        self.agir()
        path = self.pasta / "evento-02.json"
        path.write_text(path.read_text().replace("selecionada", "aceitar"))
        with self.assertRaisesRegex(ValueError, "evento alterado"):
            self.agir("conferir")

    def test_metricas_de_controle(self):
        self.iniciar()
        self.propor("a")
        self.agir(valida=True)
        self.propor("b")
        self.agir(valida=False)
        self.agir("confirmar")
        s = r.relatorio([self.pasta])
        self.assertEqual(
            [
                s[k]
                for k in (
                    "falsas_rejeicoes",
                    "falsas_aprovacoes",
                    "casos_com_falso_aceite",
                    "minutos_ausentes",
                )
            ],
            [1, 1, 1, 3],
        )
        with self.assertRaises(ValueError):
            r.relatorio([self.pasta, self.pasta])
