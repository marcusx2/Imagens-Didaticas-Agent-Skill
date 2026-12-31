"""Separação entre a aula e as aplicações, desde o mapa até a entrega."""
import hashlib
import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import entregar_prancha as entrega
from test_entregar_prancha import DadosDeAula, arquivos_de_teste, etapas


class TesteEtapas(DadosDeAula, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.dados = self.estudo()
        self.e = etapas(2)
        self.dados.update(quantidade_questoes=2, etapas=self.e)
        self.e["aplicacoes"][0]["questoes"].append("1")

    def erros(self):
        return entrega.conferir_mapa(self.mapa, aula=True)

    def test_agrupa_duas_questoes_sem_duplicar_aplicacao(self):
        self.assertEqual(self.erros(), [])

    def test_historico_consultavel_mas_nao_republicavel(self):
        del self.dados["etapas"]
        self.assertTrue(self.erros())
        self.assertFalse(entrega.conferir_mapa(self.mapa, aula=True, historico=True))
        self.dados["orientacao_usuario"] = " "
        self.assertTrue(self.erros())
        self.dados["orientacao_usuario"] = "Integre os exemplos à explicação."
        self.assertFalse(self.erros())
        self.dados["etapas"] = self.e
        self.assertTrue(self.erros())

    def test_sem_amostra_nao_aceita_perfil(self):
        self.dados["quantidade_questoes"] = 0
        self.assertTrue(self.erros())
        del self.dados["etapas"]
        self.assertFalse(self.erros())

    def test_vinculo_e_contagem(self):
        for ids in ([], ["0", " 0"], ["0", "2"], [{}], None, "0"):
            with self.subTest(ids=ids):
                self.e["aplicacoes"][0]["questoes"] = ids
                self.assertTrue(self.erros())
        self.e["aplicacoes"][0]["questoes"] = ["0"]
        for ids in (["0"], ["0", "0"], ["0", "1", "2"]):
            self.e["revisadas"] = ids
            self.assertTrue(self.erros())

    def test_regiao_final_deve_ter_cobertura_e_seguir_a_teoria(self):
        for uid in ("inexistente", "objeto", "passiva"):
            self.e["unidades_aplicacao"] = [uid]
            self.e["aplicacoes"][0]["id"] = uid
            self.assertTrue(self.erros())

    def test_aplicacao_nao_substitui_teoria(self):
        self.dados["conceitos"][0]["unidades"] = ["plural"]
        self.assertTrue(self.erros())

    def test_correcao_exige_fonte_e_nova_conferencia(self):
        ajuste = dict(id="passiva", lacuna="Faltou identificar o agente.")
        self.e["correcoes"] = [ajuste]
        self.assertTrue(self.erros())
        ajuste.update(fonte="Manual, capítulo 2", revisao="Agente apontado na frase.")
        self.assertFalse(self.erros())
        ajuste["id"] = "plural"
        self.assertTrue(self.erros())

    def test_registro_incompleto_ou_invalido(self):
        for chave in list(self.e):
            with self.subTest(chave=chave):
                anterior = self.e.pop(chave)
                self.assertTrue(self.erros())
                self.e[chave] = anterior
        for nome in ("../fora.svg", "C:\\fora.svg", "..", "/tmp/a"):
            self.e["arquivo"] = nome
            self.assertTrue(self.erros())
        self.e["arquivo"] = "teoria.svg"
        self.e["sha256"] = self.mapa["arquivo_auditado_sha256"]
        self.assertTrue(self.erros())

    def test_exportacao_confere_copia_e_impede_sobrescrita(self):
        with arquivos_de_teste() as (mapa, origem, destino):
            teoria = origem.with_suffix(".teoria.svg")
            self.addCleanup(teoria.unlink, missing_ok=True)
            self.e["arquivo"] = teoria.name
            inicial = b"<svg><text>Teoria</text></svg>"
            self.e["sha256"] = hashlib.sha256(inicial).hexdigest()
            mapa.write_text(json.dumps(self.mapa), encoding="utf8")
            origem.write_bytes(self.imagem)

            def publicar(alvo):
                args = ["entregar", str(mapa), str(origem), "--aula", "--substituir",
                        "--destino", str(alvo)]
                with patch.object(sys, "argv", args), redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                    return entrega.main()

            self.assertEqual(publicar(destino), 1)
            teoria.write_bytes(inicial + b" ")
            self.assertEqual(publicar(destino), 1)
            self.assertFalse(destino.exists())
            teoria.write_bytes(inicial)
            self.assertEqual(publicar(teoria), 1)
            self.assertEqual(teoria.read_bytes(), inicial)
            self.assertEqual(publicar(destino), 0)
            self.assertEqual(destino.read_bytes(), self.imagem)
