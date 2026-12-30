#!/usr/bin/env python3
"""Confere o mapa de cobertura e disponibiliza a imagem auditada."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile


def campo(dados, nome):
    valor = dados.get(nome)
    return valor.strip() if isinstance(valor, str) else ""


def exigir(dados, campos, referencia, erros):
    faltantes = [nome for nome in campos if not campo(dados, nome)]
    if faltantes:
        erros.append(f"{referencia}: preencha {', '.join(faltantes)}.")


def indexar(mapa, lista, erros):
    registros = mapa.get(lista)
    if not isinstance(registros, list) or not registros:
        erros.append(f"Preencha a lista {lista}.")
        return {}

    indice = {}
    for posicao, registro in enumerate(registros, 1):
        identificador = campo(registro, "id") if isinstance(registro, dict) else ""
        if not identificador:
            erros.append(f"{lista}[{posicao}]: informe um ID.")
        elif identificador in indice:
            erros.append(f"{lista}: ID repetido {identificador}.")
        else:
            indice[identificador] = registro
    return indice


def conferir_topicos_reconferidos(mapa, topicos, erros):
    lista = mapa.get("topicos_reconferidos")
    if not isinstance(lista, list) or not lista or any(
        not isinstance(item, str) or not item.strip() for item in lista
    ):
        erros.append("Registre os IDs da segunda leitura da fonte em topicos_reconferidos.")
        return

    reconferidos = {item.strip() for item in lista}
    if len(reconferidos) != len(lista):
        erros.append("A lista topicos_reconferidos contém IDs repetidos.")
    for identificador in sorted(reconferidos - topicos.keys()):
        erros.append(f"Tópico {identificador}: consta da segunda leitura e falta no inventário.")
    for identificador in sorted(topicos.keys() - reconferidos):
        erros.append(f"Tópico {identificador}: falta na segunda leitura da fonte.")


def conferir_aprendizagem(mapa, unidades, erros):
    """Valida a sequência declarada. A leitura da arte é uma etapa humana."""
    exigir(mapa, ("publico", "base_assumida"), "Perfil de leitura", erros)
    ordem = mapa.get("ordem_leitura")
    if not isinstance(ordem, list) or not ordem:
        erros.append("Informe ordem_leitura com as unidades na ordem visual auditada.")
        return

    cobertas = {k for k, u in unidades.items() if campo(u, "estado") == "coberto"}
    posicoes = {}
    for posicao, item in enumerate(ordem, 1):
        chave = item.strip() if isinstance(item, str) else ""
        if chave not in cobertas:
            erros.append(f"ordem_leitura[{posicao}]: ID sem unidade coberta ({chave}).")
        elif chave in posicoes:
            erros.append(f"ordem_leitura: unidade repetida ({chave}).")
        else:
            posicoes[chave] = posicao

    for chave in sorted(cobertas):
        if chave not in posicoes:
            erros.append(f"Unidade {chave}: falta em ordem_leitura.")
        requisitos = unidades[chave].get("pre_requisitos")
        if not isinstance(requisitos, list):
            erros.append(f"Unidade {chave}: declare pre_requisitos após verificar o primeiro uso.")
            continue
        vistos = set()
        for item in requisitos:
            anterior = item.strip() if isinstance(item, str) else ""
            if anterior not in cobertas:
                erros.append(f"Unidade {chave}: pré-requisito sem cobertura ({anterior}).")
            elif anterior in vistos:
                erros.append(f"Unidade {chave}: pré-requisito repetido ({anterior}).")
            elif chave in posicoes and anterior in posicoes and posicoes[anterior] >= posicoes[chave]:
                erros.append(f"Unidade {chave}: ensine {anterior} antes desta aplicação.")
            vistos.add(anterior)


def ids_conceituais(estudo, nome, erros):
    lista = estudo.get(nome)
    if not isinstance(lista, list) or not lista or any(
        not isinstance(item, str) or not item.strip() for item in lista
    ):
        erros.append(f"Informe uma lista não vazia de IDs em {nome}.")
        return None
    ids = {item.strip() for item in lista}
    if len(ids) != len(lista):
        erros.append(f"Há IDs repetidos em {nome}.")
    return ids


def conferir_abrangencia(mapa, unidades, erros, *, aula=False):
    """Confere o inventário declarado. Não infere categorias de enunciados."""
    if "estudo_por_questoes" not in mapa:
        if aula:
            erros.append("Aula temática: inclua estudo_por_questoes mesmo sem exercícios.")
        return
    estudo = mapa["estudo_por_questoes"]
    if not isinstance(estudo, dict):
        erros.append("estudo_por_questoes deve ser um objeto.")
        return
    exigir(estudo, ("escopo", "revisao_questoes", "calibracao"), "Aula temática", erros)
    quantidade = estudo.get("quantidade_questoes")
    if type(quantidade) is not int or quantidade < 0:
        erros.append("Informe quantidade_questoes como inteiro não negativo.")
    conceitos = indexar(estudo, "conceitos", erros)
    # A calibração pode revelar novas categorias sem apagar as já previstas.
    base = ids_conceituais(estudo, "base_teorica", erros)
    if base is not None:
        for chave in sorted(base - conceitos.keys()):
            erros.append(f"Conceito {chave}: a base teórica perdeu uma categoria na calibração.")
    revistos = ids_conceituais(estudo, "conceitos_reconferidos", erros)
    if revistos is not None:
        for chave in sorted(revistos - conceitos.keys()):
            erros.append(f"Conceito {chave}: falta no inventário teórico.")
        for chave in sorted(conceitos.keys() - revistos):
            erros.append(f"Conceito {chave}: falta na segunda leitura teórica.")

    for chave, conceito in conceitos.items():
        ref = f"Conceito {chave}"
        exigir(conceito, ("nome", "fonte", "localizador", "criterio",
                          "aplicacao", "contraste", "exemplo_explicado", "teste_transferencia"), ref, erros)
        ids = conceito.get("unidades")
        if not isinstance(ids, list) or not ids:
            erros.append(f"{ref}: indique as unidades que ensinam o conceito.")
            continue
        vistos = set()
        for item in ids:
            uid = item.strip() if isinstance(item, str) else ""
            if uid in vistos:
                erros.append(f"{ref}: unidade repetida ({uid}).")
            elif uid not in unidades or campo(unidades[uid], "estado") != "coberto":
                erros.append(f"{ref}: unidade sem cobertura ({uid}).")
            vistos.add(uid)


def conferir_mapa(mapa, *, aula=False):
    if not isinstance(mapa, dict):
        return ["O mapa precisa ser um objeto JSON."]

    erros = []
    topicos = indexar(mapa, "topicos", erros)
    blocos = indexar(mapa, "blocos", erros)
    unidades = indexar(mapa, "unidades", erros)
    conferir_topicos_reconferidos(mapa, topicos, erros)
    conferir_aprendizagem(mapa, unidades, erros)
    conferir_abrangencia(mapa, unidades, erros, aula=aula)
    substantivos = set()

    for identificador, topico in topicos.items():
        referencia = f"Tópico {identificador}"
        exigir(topico, ("titulo", "localizador"), referencia, erros)
        tipo = campo(topico, "tipo")
        if tipo == "substantivo":
            substantivos.add(identificador)
        elif tipo == "excluido":
            exigir(topico, ("justificativa",), referencia, erros)
        elif tipo != "agrupador":
            erros.append(f"{referencia}: tipo de tópico inválido.")
        pai = campo(topico, "pai")
        if pai and (pai not in topicos or pai == identificador):
            erros.append(f"{referencia}: tópico superior inválido ({pai}).")

    if not substantivos:
        erros.append("Registre pelo menos um tópico substantivo.")

    topicos_com_bloco = set()
    for identificador, bloco in blocos.items():
        topico = campo(bloco, "topico")
        if topico not in substantivos:
            erros.append(f"Bloco {identificador}: vincule a um tópico substantivo.")
        else:
            topicos_com_bloco.add(topico)
    for identificador in sorted(substantivos - topicos_com_bloco):
        erros.append(f"Tópico {identificador}: falta um bloco próprio.")

    blocos_cobertos = set()
    for identificador, unidade in unidades.items():
        localizador = campo(unidade, "localizador")
        referencia = f"Unidade {identificador} ({localizador})" if localizador else f"Unidade {identificador}"
        exigir(unidade, ("localizador", "pergunta", "resposta"), referencia, erros)
        topico = campo(unidade, "topico")
        if topico not in topicos:
            erros.append(f"{referencia}: tópico sem entrada no inventário.")

        estado = campo(unidade, "estado")
        if estado == "excluído com justificativa":
            exigir(unidade, ("justificativa",), referencia, erros)
            continue
        if estado != "coberto":
            erros.append(f"{referencia}: pendência de cobertura ({estado or 'sem estado'}).")
            continue

        exigir(unidade, ("evidencia_planejada", "regiao", "evidencia_observada"), referencia, erros)
        bloco = campo(unidade, "bloco")
        if bloco not in blocos or campo(blocos[bloco], "topico") != topico:
            erros.append(f"{referencia}: vincule a um bloco do próprio tópico.")
        else:
            blocos_cobertos.add(bloco)

    for identificador in sorted(blocos.keys() - blocos_cobertos):
        erros.append(f"Bloco {identificador}: falta uma unidade coberta vinculada.")

    if not re.fullmatch(r"[0-9a-fA-F]{64}", campo(mapa, "arquivo_auditado_sha256")):
        erros.append("Registre a soma SHA-256 do arquivo auditado.")
    return erros


def gravar(conteudo, destino, substituir):
    if substituir:
        arquivo = NamedTemporaryFile(dir=destino.parent, delete=False)
        temporario = Path(arquivo.name)
        try:
            with arquivo:
                arquivo.write(conteudo)
            temporario.replace(destino)
        finally:
            temporario.unlink(missing_ok=True)
        return

    arquivo = destino.open("xb")
    try:
        with arquivo:
            arquivo.write(conteudo)
    except OSError:
        destino.unlink(missing_ok=True)
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mapa", type=Path, help="Mapa de cobertura em JSON")
    parser.add_argument("imagem", type=Path, help="Imagem de conferência auditada")
    parser.add_argument("--destino", type=Path, help="Caminho da entrega final")
    parser.add_argument("--substituir", action="store_true", help="Substitui o destino autorizado")
    parser.add_argument("--aula", action="store_true", help="Exige o inventário teórico de uma aula temática")
    args = parser.parse_args()
    if args.substituir and args.destino is None:
        parser.error("--substituir requer --destino.")

    try:
        mapa = json.loads(args.mapa.read_text(encoding="utf-8-sig"))
        erros = conferir_mapa(mapa, aula=args.aula)
        if erros:
            print("\n".join(erros), file=sys.stderr)
            return 1

        conteudo = args.imagem.read_bytes()
        esperado = campo(mapa, "arquivo_auditado_sha256").lower()
        if not conteudo or hashlib.sha256(conteudo).hexdigest() != esperado:
            raise ValueError("A imagem difere da versão auditada. Confira-a novamente.")

        if args.destino is not None:
            if not args.imagem.suffix or args.imagem.suffix.lower() != args.destino.suffix.lower():
                raise ValueError("Use no destino a mesma extensão do arquivo auditado.")
            if args.imagem.resolve() == args.destino.resolve():
                raise ValueError("Use um destino distinto do arquivo de conferência.")
            gravar(conteudo, args.destino, args.substituir)
            print(f"Arquivo auditado entregue em {args.destino}")
        else:
            print("Mapa coerente e arquivo auditado confirmado.")
    except (OSError, ValueError) as erro:
        print(erro, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
