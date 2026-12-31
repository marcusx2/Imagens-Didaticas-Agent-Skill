# Aula temática com questões

Aplique quando houver exercícios, provas ou análises anteriores vinculadas ao tema. Entregue uma única imagem com uma aula e uma região final de aplicação. Respeite instruções explícitas de outro formato ou fluxo. A resolução avulsa, a apresentação integral de um documento e a aula sem amostra seguem seus próprios escopos. Se o pedido for só planejar, forneça o roteiro das duas etapas sem produzir imagens nem declarar uma auditoria.

## 1. Construa e confira a teoria

- Identifique tema, nível, programa, data e restrições de fontes. Se o tema só puder ser identificado pelos itens, leia o mínimo para delimitá-lo. Se já conhece os itens, separe os registros de cobrança e reconstrua o recorte pelas fontes. Adie o uso de alternativas, comentários, frequências e padrões, inclusive os herdados de outra aula.
- Pesquise termos técnicos, variantes e classificações pertinentes. Consulte fontes primárias para regras e edições, e materiais didáticos adequados ao público para comparar sequências de ensino. Refine a pesquisa quando faltar uma distinção ou houver divergência. Verifique o conteúdo das fontes, registre localizadores e justifique a seleção. Respeite limites de acesso e o uso exclusivo de material fornecido. Se faltarem fundamentos, identifique a limitação.
- Siga o [planejamento](planejamento.md). Em séries, considere as reservas conceituais sem usar os dados de incidência. Verifique o destino de cada conceito antes de lhe dedicar uma seção. Retome o mínimo que permite acompanhar o exemplo. Ensine integralmente o que pertence ao tema ou carece de destino melhor.
- Desenvolva uma explicação contínua, do significado ao reconhecimento e à aplicação. Mostre cada elemento no exemplo. Combine um caso condutor com variações de contexto. Ensine categorias pertinentes mesmo sem incidência. Inclua uma síntese ou aplicação integrada.
- Produza a aula teórica completa, renderize e confira a leitura e a transferência para casos novos. Preserve a imagem auditada, o inventário inicial, a avaliação e o SHA256 antes de consultar a análise das questões. A cópia é interna. Aproveite o trabalho já produzido na composição final. Uma lista de títulos ou uma área vazia reservada para a teoria não conclui a etapa.

## 2. Estude a cobrança e complemente a imagem

Use a aula pronta ao examinar cada item no escopo. Registre uma vez por ID a decisão, o raciocínio, a evidência, a dificuldade, a região que a resolve e eventuais pendências. Examine comando, enunciado, alternativas, apoio e imagens. Teste a resposta antes de consultar o gabarito e explique os distratores quando aplicável. Reutilize análises confiáveis do mesmo conteúdo e seleção, conferindo a correspondência com a nova aula. Diferencie reuso de resolução inédita. Revise apenas o que mudou, ficou inconclusivo ou não tem evidência suficiente. Se o usuário dispensar nova consulta, declare o alcance da conferência possível.

Agrupe itens pelo raciocínio exigido. Um exercício pode revelar mais de uma distinção e muitos exercícios podem ensinar uma só. Aplique estas decisões.

| Achado | Tratamento |
|---|---|
| Técnica ou armadilha específica | Ensine a reconhecer o indício, explique o erro e demonstre a decisão em exemplo próprio na região final. |
| Conceito fundamental ausente ou erro | Confirme em fonte teórica. Corrija no ponto em que o aluno precisa do conceito, registre a lacuna e a fonte, preserve a versão inicial e reconfira o trecho, suas dependências e o conjunto. |
| Detalhe de outro tópico | Registre a reserva na série, indique a consulta e mostre somente a aplicação necessária aqui. |
| Cenário isolado ou repetido | Extraia o princípio comum. Use outro contexto para testar sua aplicação, sem repetir a aula nem criar uma seção por item. |
| Conteúdo estranho ao recorte | Registre o motivo em separado. Só amplie o recorte por pedido do usuário. |

Dê um título à região final que reflita a evidência. Com um único caso, ensine a aplicação observada. Só atribua tendências a uma banca identificada com dados suficientes. Separe bancas, cobranças diretas, usos indiretos e exemplos autorais. Se exibir números, conte IDs distintos por conceito, indique a base, descreva sobreposições e diferencie incidência do conceito da frequência de uma armadilha. Sem evidência de padrão, não invente recorrência. Se nenhum item for utilizável, registre a limitação e entregue apenas a teoria quando o pedido permitir.

Exemplo de transferência. Se a aula ensinou a ler a quantidade de empréstimos, use uma pesquisa para mostrar por que contar respostas pode diferir de contar pessoas. Se a amostra contém apenas um pronome relativo, preserve na aula de pronomes o ensino dos demais tipos. Use a região final para demonstrar, em nova frase, como identificar o antecedente cobrado.

## Registro no mapa

Dentro de `estudo_por_questoes`, use `etapas` quando `quantidade_questoes` for positiva. O exemplo abaixo mostra duas questões agrupadas em uma aplicação. Use evidências reais do trabalho. Os valores ilustrativos, inclusive o resumo criptográfico, precisam ser substituídos.

```json
{
  "arquivo": "teoria.svg",
  "sha256": "SHA256 da imagem teórica inicial em hexadecimal",
  "auditoria_teoria": "O leitor distingue pessoas de registros no gráfico e no exemplo de retorno.",
  "revisadas": ["A1", "A2"],
  "regiao": "Aplicações de leitura de pesquisas",
  "unidades_aplicacao": ["amostra"],
  "aplicacoes": [
    {"id": "amostra", "questoes": ["A1", "A2"], "distincao": "Duas respostas podem vir de uma só pessoa."}
  ],
  "correcoes": [],
  "conferencia_final": "O diagrama distingue os respondentes das escolhas e o exemplo testa a contagem."
}
```

Guarde a cópia teórica ao lado do mapa, como arquivo local regular com nome próprio. Mantenha a lista inicial em `base_teorica`. Cada categoria inicial precisa de ensino antes das aplicações. Vincule as unidades da região final, cobertas e ao fim de `ordem_leitura`, aos IDs revisados. Itens repetitivos podem compartilhar uma unidade. Justifique no registro detalhado itens sem aplicação própria. Use IDs internos estáveis e únicos mesmo entre bancas. Não coloque IDs na imagem por padrão.

Para cada correção conceitual, acrescente a `correcoes` um objeto com `id` da unidade teórica afetada, `lacuna`, `fonte` e `revisao` descrevendo a nova conferência. Se o usuário exigir outro fluxo, substitua somente `etapas` por `orientacao_usuario` com a instrução expressa. Não use essa exceção para migrar mapas. Mapas históricos permanecem consultáveis na série. Para nova entrega, reconstrua os registros com evidências reais.

O exportador confere a estrutura, os vínculos e os arquivos. A ordem real do trabalho, a qualidade das fontes, a pertinência das correções e a suficiência pedagógica exigem conferência humana ou do agente.
