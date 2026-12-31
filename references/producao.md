# Produção

Em uma [série de aulas](serie.md#oriente-a-leitura), inclua no roteiro as orientações de abertura e as referências junto aos exemplos. Confira o texto visível dos códigos, nomes e blocos após montar cada imagem. Exporte e valide cada aula com seu próprio mapa. Mantenha as reservas pendentes até a conferência conjunta.

## Componha a aula inteira

Parta do [percurso](planejamento.md#construa-o-percurso-da-aula) e do mapa. Defina a abertura, as relações principais e o fechamento. Reserve o maior destaque para a ideia central. Varie a apresentação conforme o ensino exigir. Use parágrafos para explicações, categorias paralelas em listas ou tabelas, exemplos anotados para análises, fluxos para decisões. Preserve espaços que indiquem agrupamento. Evite uma grade uniforme de cartões que dê o mesmo peso a regras, ressalvas e comentários.

Em pranchas densas, monte um piloto que atravesse uma transição importante, como a passagem de uma regra para sua exceção. Confira se a conclusão anterior prepara o que vem depois. Teste uma região de detalhe no zoom de leitura e o conjunto reduzido para verificar a hierarquia. Corrija o modelo antes de multiplicá-lo.

## Produção em alta resolução com ImageGen

1. Planeje uma tela única no tamanho final. Divida-a em tantas regiões de geração quanto forem necessárias para manter textos, figuras e detalhes nítidos na escala de leitura. Calcule a área de cada região na montagem. Se uma geração única perder resolução, faça várias gerações separadas em escala suficiente. Ampliar uma imagem de baixa resolução não recupera detalhes.
2. Fixe uma referência comum de tipografia, tamanhos, cores, margens, fundo, alinhamentos e símbolos. Planeje os encaixes em áreas de respiro. Mantenha juntas as condições e as saídas que dependem delas. Se uma explicação passar de uma região para outra, combine previamente o término e a retomada. Não corte palavras, setas ou exemplos a meio. Evite repetir cabeçalhos e criar bordas só para disfarçar emendas.
3. Gere **cada região separadamente no ImageGen**, com todos os seus elementos, inclusive texto, cabeçalhos, símbolos e rótulos. Informe composição global, posição, vizinhança, conteúdo exato, escala e o que deve ser reconhecido ou comparado. Uma região pode reunir vários conceitos relacionados. Uma seção extensa pode usar várias regiões. Registre as correspondências na área de trabalho.
4. Confira texto, acentos, valores, relações e escala contra o roteiro. Corrija ou regenere a região no ImageGen se necessário. Se a densidade impedir a fidelidade, divida novamente. Use ferramentas de montagem para alinhar e reunir as partes no PNG mestre sem deformação nem perda de detalhe. Inspecione as junções montadas em busca de saltos de estilo, cortes, lacunas, duplicações ou mudanças de escala. Refaça as partes afetadas até que a leitura seja contínua.

## Produção vetorial nativa

Quando o usuário pedir SVG, componha diretamente no sistema de coordenadas do arquivo. Use texto selecionável, formas e diagramas editáveis, com grupos identificáveis e dimensões ou viewBox coerentes. Evite dependências externas e não encapsule uma imagem rasterizada como substituta da arte vetorial. A produção pode ocorrer em uma única composição. Não exija ImageGen, PNG mestre nem conversão para JPG. Valide o XML, renderize o SVG e confira quebras, fontes, acentos, cortes, sobreposições, links internos quando houver e leitura nas junções. Use renderizações auxiliares só para conferência.

## Monte e revise

Abra a composição completa no formato de entrega. Confira o percurso, inclusive entre colunas, e cada explicação no zoom de leitura. Registre as evidências no mapa. Após alterações, confira também os trechos vizinhos, as remissões e as conclusões dependentes. Use a mesma técnica de produção para corrigir as partes afetadas.

## Exporte e entregue

- Exporte um **arquivo de conferência na área de trabalho** a partir da montagem. Na produção raster, use JPG a partir do PNG mestre por padrão. Respeite o formato solicitado.
- Para compatibilidade com Firefox, exporte **JPEG sequencial** (*baseline*, marcador SOF0), sRGB, 8 bits por canal, alta qualidade e sem modo progressivo. Para **PNG**, use imagem estática em sRGB, 8 bits por canal, sem entrelaçamento no IHDR. Preserve o alfa quando necessário. Teste a abertura no navegador quando solicitado.
- Aplique o [critério de entrega](auditoria.md#decida-se-a-prancha-está-pronta) ao arquivo de conferência. Confira dimensões, codificação e legibilidade no zoom de leitura e registre sua soma SHA‑256 no mapa após a auditoria. Se alterar o arquivo, confira novamente as regiões afetadas e atualize a soma.
- Em aulas e documentos integrais, informe `--percurso` na verificação e na entrega. Em qualquer entrega final, execute o [exportador](../scripts/entregar_prancha.py) com o mapa, o arquivo auditado e o caminho final. O exportador verifica os vínculos e estados do mapa, confere a soma e grava uma cópia idêntica. Se apontar pendências, resolva-as no mapa ou na arte conforme a causa e repita a conferência. Use `--destino` na entrega final. Sem essa opção, o script roda a verificação sem gravar. Use `--substituir` quando o usuário tiver pedido substituir o arquivo existente.

  Para aulas sobre um tema, use sempre `--aula`, inclusive na verificação sem gravação e quando não houver questões. Omita essa opção em trabalhos de outro tipo, como a apresentação fiel de um documento.

  ```text
  python <pasta-da-skill>/scripts/entregar_prancha.py mapa.json prancha-conferida.jpg --aula --percurso --destino prancha-final.jpg
  ```

- Entregue o mapa quando solicitado. Preserve a versão entregue, o mestre, os blocos usados e o mapa. Mantenha o original fornecido separado de qualquer revisão, salvo pedido de substituição. Limpe temporários descartados dentro do projeto ativo, com os caminhos conferidos.

## Prepare o mapa para a entrega

Em [aulas com questões](etapas.md#registro-no-mapa), produza e preserve a primeira imagem internamente. Depois acrescente a região de aplicação como continuação visual da aula, com título próprio, leitura inequívoca e exemplos de outros contextos. Mantenha uma entrega única no formato solicitado. A divisão em duas etapas pedagógicas independe das regiões técnicas do ImageGen e também se aplica ao SVG.

Para toda aula temática, inclua o objeto `estudo_por_questoes`, mesmo com zero exercícios. O nome do campo foi mantido para reutilizar os mapas existentes. Complete mapas anteriores pela releitura das fontes, sem preencher lacunas com dados presumidos. O exportador exige o objeto com `--aula` e sempre o verifica quando presente. Mapas de outros trabalhos continuam válidos sem esse objeto. O script não reconhece o tipo de pedido sozinho nem pode avaliar se uma explicação ensina o conceito.

- `escopo` registra o assunto, os limites do pedido e a referência ao programa quando disponível. Em `base_teorica`, liste os IDs das categorias pertinentes identificadas nas referências antes da calibração. Preserve essa lista para comparar com o inventário final. Se houver erro no recorte inicial, documente a correção e refaça a análise da base.
- `quantidade_questoes` é o número inteiro de questões distintas examinadas e pertinentes à aula. Em `revisao_questoes`, descreva o resultado ou indique o registro detalhado. Com zero, declare a ausência de amostra. Se havia itens obrigatórios inacessíveis, registre a pendência e não declare a revisão concluída.
- Em `calibracao`, justifique o que manteve, acrescentou, aprofundou ou reduziu e o efeito sobre a aprendizagem. Sem amostra, explique as decisões pelo programa, pelo público e pela teoria. A quantidade nunca reduz os requisitos de ensino. Registre separadamente exclusões e pendências.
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


## Registre o percurso

No mapa de aulas e documentos integrais, inclua o objeto `percurso`. Mantenha o inventário e os vínculos originais. Use `--aula --percurso` para aula temática e apenas `--percurso` para documento integral. Mapas antigos podem ser consultados sem essa opção. Para nova entrega, reconstitua a sequência da leitura real.

```json
{
  "percurso": {
    "objetivo": "Explicar por que o verbo muda de número na transformação para a passiva.",
    "secoes": [
      {"titulo": "Objeto direto na voz ativa", "aprendizagem": "Localizar o termo que completa o verbo sem preposição obrigatória.", "unidades": ["objeto"]},
      {"titulo": "Sujeito e flexão na voz passiva", "ligacao": "O objeto já identificado passa a sujeito na transformação.", "aprendizagem": "Justificar a flexão a partir do novo sujeito.", "unidades": ["passiva", "flexao"]}
    ],
    "sintese": "Aplicar a transformação a um novo par de frases no singular e no plural.",
    "leitura_observada": "A comparação final retoma o objeto da primeira frase e destaca a mudança de número no auxiliar e no particípio da passiva."
  }
}
```

Registre `ligacao` a partir da segunda seção. Em seções paralelas, indique o critério comum. Não é obrigatório exibir esses campos como caixas ou títulos na arte. Liste cada unidade no ponto em que foi ensinada, uma única vez, mesmo que reapareça na síntese. A concatenação das listas deve reproduzir `ordem_leitura`. Em uma aula curta, uma seção pode bastar. Preencha `leitura_observada` só após auditar a imagem inteira. O exportador confere estrutura e ordem declaradas, sem avaliar clareza ou substituir a leitura.
