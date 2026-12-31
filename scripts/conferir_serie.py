"""Confere as relações entre aulas temáticas já auditadas individualmente."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from entregar_prancha import campo, conferir_arquivo_teorico, conferir_mapa, exigir, indexar


def ler_json(caminho):
    dados = json.loads(caminho.read_text(encoding="utf-8-sig"))
    if not isinstance(dados, dict):
        raise ValueError(f"{caminho} deve conter um objeto JSON.")
    return dados


def conferir_serie(caminho):
    serie = ler_json(caminho)
    erros = []
    aulas = indexar(serie, "aulas", erros)
    ordem = {nome: i for i, nome in enumerate(aulas)}
    unidades, somas, ensino = {}, {}, {}
    arquivos = set()
    for nome, aula in aulas.items():
        exigir(aula, ("titulo", "mapa", "imagem"), nome, erros)
        if not campo(aula, "mapa") or not campo(aula, "imagem"):
            continue
        try:
            local = caminho.parent / campo(aula, "mapa")
            mapa = ler_json(local)
            falhas = conferir_mapa(mapa, aula=True, historico=True)
            if falhas:
                erros.extend(f"{nome}: {erro}" for erro in falhas)
                continue
            conferir_arquivo_teorico(mapa, local)
            imagem = (caminho.parent / campo(aula, "imagem")).resolve()
            if imagem in arquivos:
                erros.append(f"{nome}: arquivo de imagem repetido.")
            arquivos.add(imagem)
            dados = imagem.read_bytes()
            soma = hashlib.sha256(dados).hexdigest()
            if not dados or soma != campo(mapa, "arquivo_auditado_sha256").lower():
                erros.append(f"{nome}: imagem diferente da auditada.")
                continue
            somas[nome] = soma
            ensino[nome] = {uid.strip() for c in mapa["estudo_por_questoes"]["conceitos"]
                            for uid in c["unidades"]}
            unidades[nome] = {campo(u, "id") for u in mapa["unidades"]
                              if campo(u, "estado") == "coberto"}
        except (OSError, ValueError) as erro:
            erros.append(f"{nome}: {erro}")

    if serie.get("relacoes") == []:
        exigir(serie, ("justificativa",), "Série sem relações", erros)
        return erros
    for chave, rel in indexar(serie, "relacoes", erros).items():
        exigir(rel, ("conceito", "fonte", "aplicacao", "objetivo", "evidencia"), chave, erros)
        if campo(rel, "estado") != "conferido":
            erros.append(f"{chave}: relação pendente.")
        origem, destino = campo(rel, "origem"), campo(rel, "destino")
        tipo = campo(rel, "tipo")
        if tipo not in ("requisito", "consulta"):
            erros.append(f"{chave}: tipo inválido.")
        if origem == destino:
            erros.append(f"{chave}: use o mapa local para relações internas.")
        if tipo == "requisito" and origem in aulas and destino in aulas:
            if ordem[destino] >= ordem[origem]:
                erros.append(f"{chave}: estude {destino} antes de {origem}.")
        for lado, unidade in (("origem", "uso"), ("destino", "ensino")):
            nome = campo(rel, lado)
            if nome not in aulas:
                erros.append(f"{chave}: aula de {lado} desconhecida ({nome}).")
            elif nome in unidades:
                cobertas = ensino[nome] if lado == "destino" else unidades[nome]
                if campo(rel, unidade) not in cobertas:
                    erros.append(f"{chave}: unidade de {unidade} sem cobertura em {nome}.")
                if campo(rel, "sha_" + lado).lower() != somas[nome]:
                    erros.append(f"{chave}: reconfira a versão de {nome}.")
    return erros


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("serie", type=Path)
    try:
        erros = conferir_serie(parser.parse_args().serie)
    except (OSError, ValueError) as erro:
        erros = [str(erro)]
    if erros:
        print("\n".join(erros), file=sys.stderr)
        sys.exit(1)
    print("Mapas, arquivos, ordem de estudo e relações conferidos.")
