# Produção

Em uma [série de aulas](serie.md#oriente-a-leitura), inclua no roteiro as orientações de abertura e as referências junto aos exemplos. Confira o texto visível dos códigos, nomes e blocos após montar cada imagem. Exporte e valide cada aula com seu próprio mapa. Mantenha as reservas pendentes até a conferência conjunta.

## Gere e confira os blocos

Organize a leitura do exemplo conhecido até a regra e sua aplicação. Mostre a pista decisiva no próprio exemplo e, se houver confusão provável, contraste dois casos que difiram nessa pista. Apresente o significado e a função de símbolos e abreviações antes de depender deles. Uma legenda ao lado funciona quando o percurso começa por ela. Em colunas ou ramificações, posicione a explicação comum antes da divisão ou repita o mínimo em cada entrada independente. No piloto, teste uma passagem entre fundamento e aplicação.

1. Parta de um [mapa de cobertura conferido](planejamento.md#use-um-mapa-de-cobertura). Vincule cada imagem de trabalho ao identificador do seu bloco. Em fontes extensas, organize a produção em lotes de imagens separadas e mantenha o mapa de todo o escopo e a continuidade do caso.
2. Peça ao **ImageGen uma imagem completa por bloco**, com o título do tópico e a numeração da fonte, quando houver. Nos blocos de continuação, repita esse localizador e indique a ordem de leitura. Comece o prompt com o que o leitor deve conseguir explicar. Especifique, por unidade, quem ou o que aparece, em que estado, o que muda e quais ligações e condições precisam estar visíveis. Inclua os textos exatos junto dos objetos, setas, células ou marcas que eles identificam. Se uma cena compartilhar várias unidades do tópico, inclua o contexto comum e a evidência distinta de cada uma. Oriente o ImageGen a manter convenções de símbolos e cores entre blocos e a distinguir condições com rótulos ou formas.
3. Em pranchas densas, monte primeiro um piloto de um trecho que contenha uma dificuldade real, como uma enumeração com condição compartilhada, uma exceção ou uma passagem de responsabilidade. Use os rótulos e a composição pretendidos e confira no zoom de leitura. Aplique o [teste de ensino visual](auditoria.md#teste-o-ensino-visual) a cada unidade do piloto, inclusive às alternativas. Se alguma resposta depender do texto corrido ou se os detalhes perderem legibilidade, corrija ou subdivida o trecho e teste novamente antes de repetir a abordagem.
4. Confira o bloco gerado contra o roteiro. Inclua o título e o eventual subtítulo nessa conferência. Ao subdividir o conteúdo, identifique o aprendizado de cada parte além de indicar a sequência. Se um rótulo, valor, objeto ou ligação divergir, peça uma correção localizada no ImageGen. Se a densidade estiver impedindo a geração fiel, subdivida o bloco preservando as unidades e gere as partes no ImageGen. Faça cada parte trazer o contexto necessário à leitura e mantenha na mesma composição as condições e ligações que precisam ser lidas juntas.

## Monte e revise

- Reúna os blocos em uma única tela na ordem da fonte ou do percurso solicitado. Preserve a identidade visual de cada tópico e a hierarquia dos cabeçalhos. Conserve resolução, proporções, ordem de leitura e respiro. Use áreas proporcionais à complexidade e gere no ImageGen os cabeçalhos de grupo e as faixas necessários.
- Abra a prancha montada. Registre no mapa o que foi observado. Corrija unidades parciais ou ausentes nos blocos correspondentes com o ImageGen, monte a nova versão e confira os encaixes com as regiões vizinhas.

## Exporte e entregue

- Exporte um **arquivo de conferência na área de trabalho** a partir da montagem. Use JPG a partir do PNG mestre por padrão e siga o formato solicitado.
- Para compatibilidade com Firefox, exporte **JPEG sequencial** (*baseline*, marcador SOF0), sRGB, 8 bits por canal, alta qualidade e sem modo progressivo. Para **PNG**, use imagem estática em sRGB, 8 bits por canal, sem entrelaçamento no IHDR. Preserve o alfa quando necessário. Teste a abertura no navegador quando solicitado.
- Aplique o [critério de entrega](auditoria.md#decida-se-a-prancha-está-pronta) ao arquivo de conferência. Confira dimensões, codificação e legibilidade no zoom de leitura e registre sua soma SHA‑256 no mapa após a auditoria. Se alterar o arquivo, confira novamente as regiões afetadas e atualize a soma.
- Para uma entrega final, execute o [exportador](../scripts/entregar_prancha.py) com o mapa, o arquivo auditado e o caminho final. O exportador verifica os vínculos e estados do mapa, confere a soma e grava uma cópia idêntica. Se apontar pendências, resolva-as no mapa ou na arte conforme a causa e repita a conferência. Use `--destino` na entrega final. Sem essa opção, o script roda a verificação sem gravar. Use `--substituir` quando o usuário tiver pedido substituir o arquivo existente.

  Para aulas sobre um tema, use sempre `--aula`, inclusive na verificação sem gravação e quando não houver questões. Omita essa opção em trabalhos de outro tipo, como a apresentação fiel de um documento.

  ```text
  python <pasta-da-skill>/scripts/entregar_prancha.py mapa.json prancha-conferida.jpg --aula --destino prancha-final.jpg
  ```

- Entregue o mapa quando solicitado. Preserve a versão entregue, o mestre, os blocos usados e o mapa. Mantenha o original fornecido separado de qualquer revisão, salvo pedido de substituição. Limpe temporários descartados dentro do projeto ativo, com os caminhos conferidos.

## Prepare o mapa para a entrega

Para toda aula temática, inclua o objeto `estudo_por_questoes`, mesmo com zero exercícios. O nome do campo foi mantido para reutilizar os mapas existentes. Complete mapas anteriores pela releitura das fontes, sem preencher lacunas com dados presumidos. O exportador exige o objeto com `--aula` e sempre o verifica quando presente. Mapas de outros trabalhos continuam válidos sem esse objeto. O script não reconhece o tipo de pedido sozinho nem pode avaliar se uma explicação ensina o conceito.

- `escopo` registra o assunto, os limites do pedido e a referência ao programa quando disponível. Em `base_teorica`, liste os IDs das categorias pertinentes identificadas nas referências antes da calibração. Preserve essa lista para comparar com o inventário final. Se houver erro no recorte inicial, documente a correção e refaça a análise da base.
- `quantidade_questoes` é o número inteiro de questões examinadas. Em `revisao_questoes`, descreva o resultado ou indique o registro detalhado. Com zero, declare a ausência de amostra. Se havia itens obrigatórios inacessíveis, registre a pendência e não declare a revisão concluída.
- Em `calibracao`, justifique o que manteve, acrescentou, aprofundou ou reduziu e o efeito sobre a aprendizagem. Sem amostra, explique as decisões pelo programa, pelo público e pela teoria. A quantidade nunca altera os requisitos de aprovação.
- `conceitos` lista uma entrada por categoria pertinente, inclusive sem questão associada. Informe `id`, `nome`, `fonte`, `localizador`, `criterio`, `aplicacao`, `contraste`, `exemplo_explicado`, `teste_transferencia` e `unidades`. O último campo é uma lista de IDs de unidades cobertas na imagem. Os demais são textos. Em `aplicacao`, descreva como usar o critério. Em `contraste`, explique o que distingue um caso próximo. Em `teste_transferencia`, registre o que foi variado, a resposta justificada e a região que permite chegar a ela. Não registre um exercício fictício como cobrança real.
- `conceitos_reconferidos` lista os IDs recuperados na segunda leitura teórica independente. Atribua IDs novos aos conceitos descobertos nessa leitura e corrija o inventário e a imagem antes de aprovar.

Na composição, dimensione cada categoria pelo que o aluno deve conseguir distinguir. Pode haver vários exemplos na mesma tabela, desde que cada categoria tenha sua própria explicação legível.

Use um JSON UTF-8. Na primeira passagem pelo corpo da fonte, preencha `topicos` e `unidades`. No roteiro, preencha `blocos` e relacione cada unidade ao seu bloco. Use a numeração ou o título da fonte para formar IDs de tópico que possam ser reencontrados. Distinga as fontes no ID quando seus localizadores coincidirem. Em revisão localizada, o inventário abrange o recorte da intervenção e a auditoria confere também seus encaixes.

- `publico` e `base_assumida` são textos curtos sobre o leitor e os conhecimentos que ele traz. Registre a hipótese adotada quando o nível for desconhecido.
- `ordem_leitura` lista uma vez cada ID de unidade coberta, na sequência em que a arte ensina o conteúdo. Confira a sequência após a montagem. A ordem do inventário continua sendo a da fonte.
- Em cada unidade coberta, `pre_requisitos` lista os IDs das unidades que precisam ser compreendidas antes dela. Use `[]` somente após conferir que a base assumida basta. Mesmo dentro de um bloco, separe o ensino do conceito e a aplicação em unidades distintas. Exemplo de vínculos para três unidades na ordem `["objeto", "passiva", "flexao"]` — a primeira recebe `[]`, a segunda recebe `["objeto"]` e a terceira recebe `["passiva"]`.
- Para aproveitar mapas anteriores, mantenha os IDs e complete os campos após uma nova leitura visual. Evite preencher as listas em massa. O exportador verifica a sequência declarada. A auditoria visual identifica omissões, ambiguidade entre colunas e explicações insuficientes.
- `topicos`: `id`, `titulo` literal, `localizador` da fonte e `tipo` (`substantivo`, `agrupador` ou `excluido`). Use `pai` com o ID do tópico superior quando houver. Registre `justificativa` para exclusões. Preserve a ordem da fonte.
- `blocos`: `id` e `topico` com o ID do tópico substantivo. Faixas de ligação e cabeçalhos de grupo entram na montagem como elementos auxiliares.
- `unidades`: `id`, `topico`, `localizador`, `pergunta`, `resposta`, `bloco` e `evidencia_planejada`. Na auditoria, preencha `estado` com os termos definidos em [Auditoria](auditoria.md#confira-fidelidade-leitura-e-evidência). Para uma unidade coberta, registre `regiao` e `evidencia_observada` no arquivo exportado. Para uma exclusão autorizada, registre `justificativa` e dispense o bloco e a evidência planejada.
- `topicos_reconferidos`: lista de IDs levantados na segunda passagem pelo corpo da fonte, com IDs novos para os tópicos encontrados nessa passagem. Registre a lista antes de confrontá-la com `topicos`. Inclua os agrupadores e as exclusões conferidas.
- `arquivo_auditado_sha256`: soma de 64 caracteres hexadecimais do arquivo de conferência. A soma identifica a versão efetivamente auditada. Em PowerShell, obtenha o valor com `(Get-FileHash -Algorithm SHA256 -LiteralPath "prancha-conferida.jpg").Hash`.
