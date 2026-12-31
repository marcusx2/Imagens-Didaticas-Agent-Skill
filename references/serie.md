# Planejamento integrado de aulas

## Reconheça a série

Ao começar qualquer aula temática e ao receber material novo, procure no pedido, no programa e nas aulas anteriores evidências de que os tópicos fazem parte de um percurso comum. Uma sequência prevista no projeto já basta, mesmo quando o pedido atual trata só da primeira imagem. Integre por padrão, inclusive sem questões. Respeite pedidos de aulas independentes ou sem remissões. Um edital amplo usado apenas como referência para uma aula avulsa não autoriza criar outras imagens. Se houver dúvida sobre a existência da série, ensine localmente e guarde possíveis relações para rever depois.

Para vários tópicos numa única imagem, faça a mesma análise entre blocos e use os localizadores internos. Preserve o número de arquivos solicitado. Ao apresentar um documento integral, mantenha toda a matéria na própria prancha e a hierarquia da fonte. Remissões externas servem apenas para aprofundamento nesse caso.

## Aulas com questões

Na primeira etapa leia as necessidades conceituais recebidas sem usar a distribuição das questões. Faça o teste de pertinência antes do roteiro e repita-o nas aplicações. Por exemplo, em compreensão, ensine a reconhecer a mesma informação em outras palavras. Reserve técnicas de paráfrase à aula de reescrita quando ela existir. Durante a segunda etapa, ligue cada nova reserva à evidência que a motivou. Registre pendências sem produzir outras aulas fora do pedido. Use o arquivo final para conferir vínculos entre imagens.

## Distribua os conceitos

1. Liste os tópicos conhecidos pelos nomes do programa e por códigos estáveis. Para cada necessidade revelada pela teoria, pelos exemplos ou por uma questão, pergunte o que o aluno precisa fazer aqui e em qual aula aprenderá a fazer isso em outros contextos. Descarte menções incidentais sem função didática.
2. Escolha o destino pelo objetivo de aprendizagem e pelo escopo das aulas. Ensine integralmente no próprio tópico o que lhe for central ou não tiver destino melhor. Se o conceito sustentar outra tarefa, reserve o ensino completo no tópico mais adequado. Preserve a classificação e o texto da questão. Registre separadamente cada uso do mesmo conceito.
3. Mantenha um registro compartilhado entre etapas. Para cada relação anote a origem, a evidência que motivou a decisão, o conceito, o destino, o que ensinar lá e a aplicação que ficará aqui. Considere cada reserva no inventário do destino antes do roteiro, mesmo com zero questões locais. Inclua ali a teoria pertinente, as variantes, os exemplos e os contrastes. Se o destino já estiver pronto, confira o bloco existente e registre a revisão pendente se faltar ensino. Reabra a aula dentro do escopo autorizado.
4. Ao encontrar informação melhor, atualize a decisão em todas as aulas afetadas. Se o destino desaparecer, redistribua a obrigação ou ensine na origem. Confira novamente os exemplos e as remissões nas duas pontas. Nunca dê uma reserva por atendida pela simples existência do tópico.

## Oriente a leitura

Cada aula precisa de um percurso interno mesmo quando pertence a uma série. Abra com a ideia central e a orientação de estudo. Insira a aplicação recebida de outra aula onde o leitor já tiver os fundamentos para entendê-la. Não transforme as reservas em uma sequência de apêndices soltos. Confira se as remissões permitem voltar ao raciocínio sem perder o ponto de partida. Quando a integração alterar uma explicação, revise também as transições em torno dela e os usos dependentes.

Na abertura, indique os pré-requisitos em ordem de estudo com código, nome e a habilidade que o leitor deve trazer. Separe consultas opcionais. Omita listas vazias. Perto do primeiro uso, recorde o critério essencial, identifique a pista no exemplo e mostre o efeito local. Indique onde estudar a explicação completa, com aula e bloco verificáveis. Use texto legível mesmo sem links. Só afirme que a explicação está disponível depois de conferi-la.

Uma aula futura pode ser planejada primeiro ou produzida depois. Se ainda faltar o destino, registre a pendência internamente e explique o suficiente na origem para o aluno avançar. Em entregas parciais, identifique material previsto como tal. Se duas aulas exigirem uma à outra, ensine a base em uma delas com exemplo independente e reveja a ordem. Permita consultas opcionais recíprocas somente quando o aprendizado funcionar sem elas.

**Exemplo de aplicação.** Uma aula de interpretação exige perceber quem lamenta uma notícia em “O bairro inteiro lamentou a perda”. Mostre que “bairro” representa os moradores e que essa leitura identifica quem sentiu a perda. Se a série tiver uma aula sobre figuras de linguagem, reserve nela a explicação da metonímia, incluindo a relação de proximidade entre lugar e habitantes e o contraste com a metáfora. Se reconhecer a figura pelo nome for dispensável para interpretar, indique essa aula como aprofundamento. Se a tarefa exigir distinguir as figuras, apresente a aula como pré-requisito. Sem destino melhor, ensine a distinção necessária ali mesmo.

## Confira a série

Antes de fechar a série, percorra a ordem de estudo como aluno. Confira nos arquivos finais a abertura, a primeira aplicação, o título e a região de destino. Resolva de novo a tarefa de origem com o que foi ensinado. Confira também o caminho inverso, partindo das reservas até os usos. Procure omissões, remissões desnecessárias, mudanças de nome e repetições que escondam o foco. Registre a evidência observada. Uma indicação sem explicação verificada mantém a relação pendente.

Use um JSON interno como o exemplo abaixo. A lista de aulas segue a ordem de estudo, que pode diferir da ordem de produção. Os caminhos são relativos ao JSON. Use os IDs de unidades dos mapas individuais. Registre a evidência da origem por identificador interno de questão ou por localização teórica. Use "requisito" ou "consulta". Mantenha "pendente" até conferir as duas imagens. Só então registre "conferido" e as somas dos dois arquivos naquele momento. Uma mudança de arquivo exige nova conferência das relações afetadas.

```json
{
  "aulas": [
    {"id":"A","titulo":"Figuras de linguagem","mapa":"A/mapa.json","imagem":"A/aula.svg"},
    {"id":"B","titulo":"Interpretação","mapa":"B/mapa.json","imagem":"B/aula.svg"}
  ],
  "relacoes": [
    {
      "id":"R1","conceito":"Metonímia","fonte":"Exemplo de leitura do programa, seção 2",
      "origem":"B","uso":"moradores","aplicacao":"Identificar quem lamentou a perda",
      "destino":"A","ensino":"lugar","objetivo":"Distinguir lugar por habitantes de comparação por semelhança",
      "tipo":"consulta","estado":"pendente"
    }
  ]
}
```

Para fechar cada relação, acrescente os campos `evidencia` com o resultado da releitura e `sha_origem` e `sha_destino` com os SHA-256 conferidos. Se não houver relações entre aulas, use uma lista vazia e explique a decisão em `justificativa`. Execute `python <pasta-da-skill>/scripts/conferir_serie.py serie.json` no fechamento. O [verificador](../scripts/conferir_serie.py) confere a estrutura, a ordem dos requisitos, as unidades e as versões. A avaliação do conteúdo e do que o aluno consegue fazer depende da revisão visual.
