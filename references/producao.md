# Produção

## Gere os blocos

1. Inicie a geração somente com o [mapa de cobertura conferido](planejamento.md#faça-o-mapa-de-cobertura). Dimensione cada bloco pelas entradas que ele precisa ensinar. Preserve a unidade da prancha na montagem e varie o espaço entre os assuntos conforme a densidade. Para uma fonte extensa, gere e confira em lotes, mantendo o mapa de todo o escopo até a entrega.
2. Use **ImageGen** para criar ilustrações, textos, diagramas, faixas, símbolos e setas. Use código ou SVG para produzir essa arte somente quando solicitado. Para cada bloco, leve ao prompt as entradas que ele atende, seus identificadores e os elementos visuais que ensinam cada item. Especifique inscrições, condições e destinos das setas. Diferencie rótulos e exemplos didáticos dos trechos que exigem redação literal.
3. Em pranchas densas, teste cedo um trecho denso do mapa com as unidades reais que precisam aparecer, como subitens, condições ou comparações. Compare a arte gerada com cada entrada desse trecho para verificar explicação, localização e legibilidade. Um teste com conteúdo previamente abreviado verifica apenas a versão abreviada. Quando a arte perder conteúdo ou leitura, amplie a área, subdivida o trecho ou refaça o bloco com as mesmas unidades antes de aplicar o arranjo aos demais.
4. Mantenha as convenções entre regiões. Quando uma legenda for necessária, combine cor com rótulo ou forma para distinguir estados. Em revisões, indique as características aprovadas que o gerador deve manter.

## Monte e confira

- Use uma ferramenta raster, inclusive via código, para recortar margens, alinhar e posicionar os blocos proporcionais. Use uma tela maior quando necessário para preservar os pixels dos blocos e o espaço entre regiões.
- Ajuste a quantidade e o tamanho dos blocos ao mapa, à ordem de leitura e à [proporção da prancha final](../SKILL.md#padrão-obrigatório-para-novos-materiais). Use a resolução física da tela de destino como piso para a nitidez. Redistribua os blocos e amplie a área útil quando necessário, preservando as relações, os textos e as proporções dos elementos. Se o volume de um bloco exceder a capacidade do ImageGen, subdivida-o na geração e reúna as partes na montagem raster.
- Aplique a [conferência de cobertura e arte](auditoria.md#confira-fonte-cobertura-e-arte) à prancha montada como parte da produção de qualquer imagem nova. Em uma correção localizada, confira as unidades afetadas e os encaixes.
- Use os achados de cobertura para voltar ao bloco que precisa de mais explicação ou espaço. Depois, confira novamente os itens corrigidos e os vizinhos. Examine as setas até o destino, a nitidez no zoom de leitura, a ordem de leitura, as margens e os encaixes no arquivo que será entregue.

## Exporte e confirme a entrega

- Gere o JPG final a partir do PNG mestre por padrão. Aplique o fator de escala pedido, preservando a proporção. Respeite o formato explícito e a solicitação de adiar a exportação, quando houver.
- Abra o arquivo entregue na resolução nativa. Confira dimensões, codificação e nitidez e inspecione regiões densas, encaixes, cortes e deformações. Se houver redução de escala, confira se os itens continuam legíveis.
- Entregue a prancha como concluída somente se cumprir o [critério de conclusão](auditoria.md#decida-se-a-prancha-está-pronta). Use o mapa como registro de trabalho e apresente-o quando o usuário pedir.

## Compatibilidade com Firefox

- **JPG.** Exporte como JPEG sequencial (*baseline*), com sRGB em 8 bits por canal e alta qualidade. Desative a opção progressiva e confirme o marcador **SOF0** quando houver inspeção de cabeçalho.
- **PNG.** Exporte como PNG estático, em sRGB com 8 bits por canal. Desative o entrelaçamento, que corresponde ao valor **0** no campo *Interlace method* do cabeçalho **IHDR**. Preserve o alfa quando a imagem depender de transparência.
- Confira o arquivo entregue. Teste a abertura no navegador quando solicitado.

## Mantenha os arquivos do projeto

- Trabalhe em uma cópia ao revisar um original fornecido, salvo pedido de substituição. Preserve a última versão validada até conferir a nova. Conserve a entrega atual, o mestre, os blocos em uso e os registros e referências necessários à próxima revisão.
- Depois da conferência, limpe tentativas descartadas, versões substituídas e temporários sem função. Verifique os caminhos resolvidos e limite a limpeza aos arquivos de trabalho gerados para o projeto ativo. Preserve originais, arquivos de outros projetos, caches compartilhados e versões que o usuário pediu para guardar.
