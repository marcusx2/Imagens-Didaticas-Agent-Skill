"""O roteiro pedagógico independe dos recortes técnicos."""
import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import entregar_prancha as entrega
from test_entregar_prancha import DadosDeAula, arquivos_de_teste


class TestePercurso(DadosDeAula, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.secoes = [
            dict(titulo="Objeto direto", aprendizagem="Identificar o complemento.", unidades=["objeto"]),
            dict(titulo="Passiva", aprendizagem="Justificar o plural.", ligacao="O objeto vira sujeito.",
                 unidades=["passiva", "plural"]),
        ]
        self.mapa["percurso"] = dict(
            objetivo="Explicar a concordância.", secoes=self.secoes,
            sintese="Transformar outra frase.", leitura_observada="O destaque acompanha o termo nas duas vozes.")

    def test_duas_secoes_no_mesmo_bloco(self):
        self.estudo()
        self.assertEqual(entrega.conferir_mapa(self.mapa, aula=True, percurso=True), [])

    def test_secao_unica_com_varios_blocos_sem_transicao_artificial(self):
        self.mapa["blocos"].append(dict(id="B2", topico="T"))
        self.mapa["unidades"][0]["bloco"] = "B2"
        self.secoes[0]["unidades"].extend(self.secoes.pop()["unidades"])
        self.assertEqual(entrega.conferir_mapa(self.mapa, percurso=True), [])

    def test_mapa_anterior(self):
        del self.mapa["percurso"]
        self.assertEqual(entrega.conferir_mapa(self.mapa), [])
        self.assertTrue(entrega.conferir_mapa(self.mapa, percurso=True))

    def test_omissao_repeticao_inversao_e_referencia_inexistente(self):
        for ids in (["plural"], ["objeto", "passiva", "plural"], ["plural", "passiva"], ["x", "plural"]):
            with self.subTest(ids=ids):
                self.secoes[1]["unidades"] = ids
                self.assertTrue(entrega.conferir_mapa(self.mapa))

    def test_percurso_incompleto(self):
        for obj, chave in [(self.secoes[1], "ligacao"), (self.secoes[0], "aprendizagem"),
                           (self.mapa["percurso"], "leitura_observada")]:
            with self.subTest(campo=chave), patch.dict(obj, {chave: " "}):
                self.assertTrue(entrega.conferir_mapa(self.mapa))

    def test_dados_invalidos(self):
        for secoes in ([], {}, [None], ["x"], [dict(unidades=[None])]):
            self.mapa["percurso"]["secoes"] = secoes
            self.assertTrue(entrega.conferir_mapa(self.mapa))

    def test_exportacao_documento_preserva_svg(self):
        with arquivos_de_teste() as (mapa, origem, destino):
            origem.write_bytes(self.imagem)
            args = ["entregar_prancha.py", str(mapa), str(origem), "--percurso", "--destino", str(destino)]
            with patch.object(sys, "argv", args), redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                percurso = self.mapa.pop("percurso")
                mapa.write_text(json.dumps(self.mapa), encoding="utf8")
                self.assertEqual(entrega.main(), 1)
                self.assertFalse(destino.exists())
                self.mapa["percurso"] = percurso
                mapa.write_text(json.dumps(self.mapa), encoding="utf8")
                self.assertEqual(entrega.main(), 0)
                self.assertEqual(destino.read_bytes(), self.imagem)
