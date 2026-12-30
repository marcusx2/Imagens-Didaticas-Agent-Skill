import hashlib
import json
import unittest
from pathlib import Path
from tempfile import gettempdir
from uuid import uuid4

from conferir_serie import conferir_serie
from test_entregar_prancha import DadosDeAula


class TesteSerie(DadosDeAula, unittest.TestCase):
    def setUp(self):
        super().setUp()
        self.prefixo = uuid4().hex
        self.raiz = Path(gettempdir())
        for nome in ("A.json","B.json","A.svg","B.svg","serie.json"):
            self.addCleanup((self.raiz / (self.prefixo + nome)).unlink, missing_ok=True)
        self.rel = dict(id="R", origem="B", destino="A", conceito="Passiva",
                        fonte="Exemplo do capítulo 2", aplicacao="Ajustar o plural",
                        objetivo="Identificar o sujeito paciente", uso="plural",
                        ensino="passiva", tipo="requisito", estado="conferido",
                        evidencia="A flexão acompanha o sujeito em B.")
        self.serie = dict(aulas=[], relacoes=[self.rel])
        for nome, lado in (("A", "destino"), ("B", "origem")):
            dados = self.imagem.replace(b"teste", nome.encode())
            soma = hashlib.sha256(dados).hexdigest()
            self.rel["sha_" + lado] = soma
            self.estudo()["quantidade_questoes"] = int(nome == "B")
            self.mapa["arquivo_auditado_sha256"] = soma
            self.serie["aulas"].append(dict(id=nome, titulo=nome, mapa=self.prefixo + nome + ".json",
                                             imagem=self.prefixo + nome + ".svg"))
            (self.raiz / (self.prefixo + nome + ".json")).write_text(json.dumps(self.mapa), encoding="utf8")
            (self.raiz / (self.prefixo + nome + ".svg")).write_bytes(dados)

    def conferir(self):
        caminho = self.raiz / (self.prefixo + "serie.json")
        caminho.write_text(json.dumps(self.serie), encoding="utf8")
        return " ".join(conferir_serie(caminho))

    def test_reserva_sem_questao_no_destino(self):
        self.assertEqual(self.conferir(), "")

    def test_pendencia(self):
        self.rel["estado"] = "pendente"
        self.assertIn("pendente", self.conferir())

    def test_destino_inexistente(self):
        self.rel["destino"] = "C"
        self.assertIn("desconhecida", self.conferir())

    def test_relacao_sem_ensino_no_inventario(self):
        self.rel["ensino"] = "objeto"
        self.assertIn("sem cobertura", self.conferir())

    def test_aplicacao_inexistente(self):
        self.rel["uso"] = "ausente"
        self.assertIn("sem cobertura", self.conferir())

    def test_ciclo_e_consulta_opcional(self):
        volta = dict(self.rel, id="S", origem="A", destino="B",
                     sha_origem=self.rel["sha_destino"], sha_destino=self.rel["sha_origem"])
        self.serie["relacoes"].append(volta)
        self.assertIn("antes de", self.conferir())
        volta["tipo"] = "consulta"
        self.assertEqual(self.conferir(), "")

    def test_arquivo_modificado(self):
        (self.raiz / (self.prefixo + "A.svg")).write_bytes(b"nova")
        self.assertIn("diferente", self.conferir())

    def test_relacao_antiga(self):
        self.rel["sha_origem"] = "0"*64
        self.assertIn("reconfira", self.conferir())

    def test_sem_relacoes(self):
        self.serie["relacoes"] = []
        self.assertIn("justificativa", self.conferir())
        self.serie["justificativa"] = "Cada assunto tem base própria."
        self.assertEqual(self.conferir(), "")
