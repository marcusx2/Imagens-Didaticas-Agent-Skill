"""Execute com python -m unittest discover -s scripts a partir da pasta da skill."""
import hashlib
import io
import json
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import gettempdir
from uuid import uuid4
from contextlib import contextmanager
from unittest.mock import patch

import entregar_prancha as entrega


@contextmanager
def arquivos_de_teste():
    prefixo = "prancha-" + uuid4().hex
    arquivos = [Path(gettempdir()) / (prefixo + nome) for nome in ("-mapa.json", "-origem.svg", "-final.svg")]
    try:
        yield arquivos
    finally:
        for arquivo in arquivos:
            arquivo.unlink(missing_ok=True)


def unidade(chave, requisitos):
    return dict(id=chave, topico="T", bloco="B", estado="coberto",
                localizador="1", pergunta="Como reconhecer " + chave + "?",
                resposta=chave, evidencia_planejada="exemplo", regiao=chave,
                evidencia_observada="exemplo anotado", pre_requisitos=requisitos)


def etapas(n):
    return dict(arquivo="teoria.svg", sha256=hashlib.sha256(b"teoria").hexdigest(),
                auditoria_teoria="A ação e seus participantes estão identificados.",
                regiao="Aplicações ao fim da aula", unidades_aplicacao=["plural"],
                revisadas=[str(i) for i in range(n)],
                aplicacoes=[dict(id="plural", questoes=["0"], distincao="Identificar o termo retomado.")],
                conferencia_final="Retomada do plural demonstrada no exemplo final.")


class DadosDeAula:
    def setUp(self):
        self.imagem = b'<svg xmlns="http://www.w3.org/2000/svg"><text>teste</text></svg>'
        self.mapa = dict(
            publico="Iniciantes", base_assumida="Leitura comum",
            topicos=[dict(id="T", titulo="Concordância", localizador="1", tipo="substantivo")],
            topicos_reconferidos=["T"], blocos=[dict(id="B", topico="T")],
            ordem_leitura=["objeto", "passiva", "plural"],
            unidades=[unidade("plural", ["passiva", "objeto"]), unidade("objeto", []),
                      unidade("passiva", ["objeto"])],
            arquivo_auditado_sha256=hashlib.sha256(self.imagem).hexdigest())

    def estudo(self):
        conceito = dict(id="c", nome="Passiva", fonte="Manual de teste", localizador="cap. 2",
                        aplicacao="Identificar o sujeito que recebe a ação.",
                        contraste="Em Lia leu a carta, o sujeito pratica a ação.",
                        criterio="Sujeito paciente", exemplo_explicado="A carta foi lida. A carta recebe a ação.",
                        teste_transferencia="No plural, as cartas foram lidas. A flexão acompanha o sujeito em B.",
                        unidades=["passiva", "plural"])
        estudo = dict(escopo="Vozes verbais", revisao_questoes="Registro de conferência",
                      quantidade_questoes=0, base_teorica=["c"],
                      calibracao="O exemplo no plural aprofunda a concordância da passiva.",
                      conceitos=[conceito], conceitos_reconferidos=["c"])
        self.mapa["estudo_por_questoes"] = estudo
        return estudo


class TesteEntrega(DadosDeAula, unittest.TestCase):
    def erro(self, trecho):
        self.assertIn(trecho, "\n".join(entrega.conferir_mapa(self.mapa)))

    def test_ordem_visual_independente_do_inventario(self):
        self.assertEqual(entrega.conferir_mapa(self.mapa), [])

    def test_conceito_explicado_tarde(self):
        self.mapa["ordem_leitura"] = ["passiva", "objeto", "plural"]
        self.erro("ensine objeto antes")

    def test_ciclos(self):
        for anterior in ("objeto", "plural"):
            with self.subTest(anterior=anterior):
                self.mapa["unidades"][1]["pre_requisitos"] = [anterior]
                self.erro("antes desta aplicação")

    def test_ordem_incompleta_ou_malformada(self):
        for ordem in [None, [], ["objeto"], ["objeto", "passiva", "plural", "plural"],
                      ["objeto", "passiva", "plural", {}], "objeto"]:
            with self.subTest(ordem=ordem):
                self.mapa["ordem_leitura"] = ordem
                self.erro("ordem_leitura")

    def test_dependencias_invalidas(self):
        for valor in [None, "objeto", [["objeto"]], ["objeto", " objeto "], ["inexistente"]]:
            with self.subTest(valor=valor):
                self.mapa["unidades"][2]["pre_requisitos"] = valor
                self.assertTrue(entrega.conferir_mapa(self.mapa))

    def test_exclusao_justificada_nao_ensina(self):
        self.mapa["unidades"][1].update(estado="excluído com justificativa", justificativa="fora")
        self.mapa["ordem_leitura"].remove("objeto")
        self.erro("pré-requisito sem cobertura")

    def test_migracao_explicita(self):
        for chave in ["base_assumida", "publico", "ordem_leitura"]:
            del self.mapa[chave]
            self.erro(chave)
        self.setUp()
        del self.mapa["unidades"][0]["pre_requisitos"]
        self.erro("declare pre_requisitos")

    def test_nao_libera_unidade_parcial(self):
        self.mapa["unidades"][1]["estado"] = "parcial"
        self.erro("pendência de cobertura")

    def test_teoria_sem_questao_propria(self):
        self.estudo().update(quantidade_questoes=0, revisao_questoes="Sem amostra.",
                             calibracao="A concordância decorre do capítulo de referência.")
        self.assertEqual(entrega.conferir_mapa(self.mapa, aula=True), [])

    def test_amostra_nao_altera_requisitos_de_ensino(self):
        for n in (0, 1, 4000):
            with self.subTest(n=n):
                estudo = self.estudo()
                estudo["quantidade_questoes"] = n
                if n:
                    estudo["etapas"] = etapas(n)
                self.assertEqual(entrega.conferir_mapa(self.mapa, aula=True), [])
                estudo["conceitos"][0]["aplicacao"] = ""
                self.erro("aplicacao")
                estudo["base_teorica"] = []
                self.erro("base_teorica")

    def test_contagem_exige_inteiro_nao_negativo(self):
        for valor in (-1, True, False, 0.5, "1", None):
            with self.subTest(valor=valor):
                self.estudo()["quantidade_questoes"] = valor
                self.erro("quantidade_questoes")

    def test_base_inicial_valida_e_sem_duplicatas(self):
        for ids in (None, [], ["c", " c"], [""], "c", [{}]):
            with self.subTest(ids=ids):
                self.estudo()["base_teorica"] = ids
                self.erro("base_teorica")

    def test_modo_aula_exige_inventario_sem_afetar_documentos(self):
        self.assertEqual(entrega.conferir_mapa(self.mapa), [])
        erros = entrega.conferir_mapa(self.mapa, aula=True)
        self.assertIn("estudo_por_questoes", " ".join(erros))

    def test_amostra_so_de_relativos_nao_limita_a_aula_de_pronomes(self):
        estudo = self.estudo()
        tipos = ["relativo", "interrogativo"]
        self.mapa["topicos"][0]["titulo"] = "Pronomes"
        self.mapa["ordem_leitura"] = tipos.copy()
        self.mapa["unidades"] = [unidade(tipo, []) for tipo in tipos]
        estudo.update(escopo="Contraste entre relativos e interrogativos", base_teorica=tipos.copy(),
                      calibracao="Preservar ambos os usos de que para permitir a distinção.",
                      revisao_questoes="A amostra contém apenas relativos.",
                      conceitos_reconferidos=tipos.copy(), conceitos=[])
        for tipo, criterio, exemplo, transferencia in [
            ("relativo", "Retoma um antecedente", "O livro que li. Que retoma livro.",
             "A carta que chegou. Que retoma carta e é sujeito de chegou."),
            ("interrogativo", "Introduz uma pergunta sobre identidade",
             "Que livro sumiu? Que pergunta qual livro.",
             "Ignoro que livro sumiu. Que mantém a pergunta na forma indireta.")]:
            estudo["conceitos"].append(dict(id=tipo, nome=tipo, fonte="Manual de teste",
                aplicacao="Repor o nome ou identificar a pergunta.",
                contraste="O relativo retoma um nome e o interrogativo pede identificação.",
                localizador="Pronomes", criterio=criterio, exemplo_explicado=exemplo,
                teste_transferencia=transferencia, unidades=[tipo]))
        estudo.update(quantidade_questoes=1, etapas=etapas(1))
        self.mapa["unidades"].append(unidade("aplicacao", tipos.copy()))
        self.mapa["ordem_leitura"].append("aplicacao")
        estudo["etapas"]["unidades_aplicacao"] = ["aplicacao"]
        estudo["etapas"]["aplicacoes"][0].update(id="aplicacao", distincao="Retomar o antecedente do relativo.")
        self.assertEqual(entrega.conferir_mapa(self.mapa), [])
        extra = estudo["conceitos"].pop()
        self.erro("interrogativo: falta no inventário teórico")
        estudo["conceitos_reconferidos"].remove("interrogativo")
        self.erro("interrogativo: a base teórica perdeu uma categoria")
        estudo["conceitos"].append(extra)
        estudo["conceitos_reconferidos"].append("interrogativo")
        # Também é válido descobrir uma categoria durante a calibração.
        estudo["base_teorica"] = ["relativo"]
        self.assertEqual(entrega.conferir_mapa(self.mapa, aula=True), [])
        extra["exemplo_explicado"] = ""
        self.erro("exemplo_explicado")

    def test_categoria_descoberta_na_auditoria(self):
        self.estudo()["conceitos_reconferidos"].append("reflexiva")
        self.erro("reflexiva: falta no inventário teórico")

    def test_reconferencia_teorica_independente(self):
        estudo = self.estudo()
        for lista in ([], None, ["c", " c"], [None], "c", [{}], ["outra"]):
            with self.subTest(lista=lista):
                estudo["conceitos_reconferidos"] = lista
                self.assertTrue(entrega.conferir_mapa(self.mapa))

    def test_categoria_so_nomeada_nao_basta(self):
        for campo in ("fonte", "localizador", "criterio", "aplicacao", "contraste",
                      "exemplo_explicado", "teste_transferencia"):
            with self.subTest(campo=campo):
                self.estudo()["conceitos"][0][campo] = " "
                self.erro(campo)

    def test_exige_unidade_real_coberta(self):
        for ids in ([], ["outra"], ["passiva", "passiva"], [{}], "passiva"):
            with self.subTest(ids=ids):
                self.estudo()["conceitos"][0]["unidades"] = ids
                self.erro("Conceito c")
        self.estudo()
        self.mapa["unidades"][0].update(estado="excluído com justificativa", justificativa="fora")
        self.mapa["ordem_leitura"].remove("plural")
        self.erro("unidade sem cobertura (plural)")

    def test_escopo_e_amostra(self):
        for valor in (None, [], {}, False):
            self.mapa["estudo_por_questoes"] = valor
            self.assertTrue(entrega.conferir_mapa(self.mapa))
        for chave in ("escopo", "revisao_questoes", "conceitos", "base_teorica",
                      "quantidade_questoes", "calibracao"):
            del self.estudo()[chave]
            self.erro(chave)

    def test_exporta_somente_apos_conferencia(self):
        with arquivos_de_teste() as (mapa, origem, destino):
            origem.write_bytes(self.imagem)
            def executar():
                mapa.write_text(json.dumps(self.mapa), encoding="utf8")
                args = ["entregar_prancha.py", str(mapa), str(origem), "--aula", "--destino", str(destino)]
                with patch.object(sys, "argv", args), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                    return entrega.main()
            self.assertEqual(executar(), 1)
            self.assertFalse(destino.exists())
            self.estudo()["conceitos_reconferidos"].append("omitido")
            self.assertEqual(executar(), 1)
            self.assertFalse(destino.exists())
            self.estudo()
            self.mapa["ordem_leitura"].reverse()
            self.assertEqual(executar(), 1)
            self.assertFalse(destino.exists())
            self.mapa["ordem_leitura"].reverse()
            origem.write_bytes(self.imagem + b" ")
            self.assertEqual(executar(), 1)
            self.assertFalse(destino.exists())
            origem.write_bytes(self.imagem)
            self.assertEqual(executar(), 0)
            self.assertEqual(destino.read_bytes(), self.imagem)
            self.assertEqual(executar(), 1)
            self.assertEqual(destino.read_bytes(), self.imagem)

