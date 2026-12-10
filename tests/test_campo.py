import json
from pathlib import Path
import unittest
from labs.campo.pares import analisar


class Pares(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(
            (Path(__file__).resolve().parents[1] / "labs/campo/pares.json").read_text()
        )

    def test_perdas_e_ausencias(self):
        r = analisar(self.d)
        self.assertEqual(r["condicoes"]["A"]["por_aceite"], 39)
        b = r["condicoes"]["B"]
        self.assertEqual(
            (b["aceitas"], b["seguidas"], b["minutos_conhecidos"]), (4, 3, 165)
        )
        self.assertIsNone(b["por_aceite"])
        self.assertEqual(
            list(r["pares"].values()),
            ["ganho", "ganho", "perda", "perda", "inconclusivo"],
        )

    def test_linha_perdida_permanece_no_plano(self):
        self.d["linhas"].pop()
        r = analisar(self.d)
        self.assertEqual(r["pares"]["exportacao"], "inconclusivo")
        self.assertEqual(r["condicoes"]["B"]["previstas"], 5)

    def test_critica_prevalece(self):
        self.d["linhas"][0]["critica"] = True
        self.assertEqual(analisar(self.d)["decisao"], "reter e investigar")

    def test_sem_aceite(self):
        for r in self.d["linhas"]:
            r.update(aceita=False, reaberta=False, posterior=0)
        self.assertIsNone(analisar(self.d)["condicoes"]["A"]["por_aceite"])

    def test_repeticao_nao_e_nova_tarefa(self):
        self.d["linhas"].append(self.d["linhas"][0])
        with self.assertRaises(ValueError):
            analisar(self.d)

    def test_janela_completa_e_empate(self):
        self.d["linhas"][-1].update(posterior=15, reaberta=False)
        r = analisar(self.d)
        self.assertEqual(r["pares"]["exportacao"], "empate")
        self.assertEqual(r["condicoes"]["B"]["por_aceite"], 45)
        self.assertEqual(r["decisao"], "submeter à revisão")
