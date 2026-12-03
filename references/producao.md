# Produção

## Gere os blocos

1. Inicie a geração com o [mapa de cobertura conferido](planejamento.md#faça-o-mapa-de-cobertura) e as figuras planejadas. Dimensione cada bloco pelo que ele precisa ensinar. Para uma fonte extensa, gere e confira em lotes e mantenha o mapa de todo o escopo até a entrega.
2. Use **ImageGen** para criar ilustrações, textos, diagramas, faixas, símbolos e setas. Use código ou SVG para produzir a arte somente quando solicitado. Comece o prompt pela relação que a imagem precisa ensinar. Especifique o que torna visível o contexto comum e a contribuição de cada unidade, como um responsável associado a várias ações ou um documento que passa de uma etapa à seguinte. Identifique os estados, as entradas, as saídas e as condições das ligações que o leitor precisa seguir. Transfira do mapa os textos literais, com seus identificadores e remissões, e posicione-os junto dos elementos correspondentes. Se uma seção ocupar vários blocos, use seu título original como cabeçalho comum. Antes de gerar, confira se o prompt carrega o contexto compartilhado, um elemento que ensine cada unidade e os textos a preservar.
3. Em pranchas densas, gere cedo um piloto com um trecho do recorte que exercite a relação mais sujeita a se perder. O trecho pode ter contexto compartilhado entre vários itens, uma exceção, uma comparação ou uma passagem entre papéis. Compare cada unidade com a fonte, execute o [teste de ensino visual](auditoria.md#teste-o-ensino-visual) e confira a legibilidade no zoom de leitura. Se o contexto, a contribuição de um item ou a relação entre itens se perder, refaça ou subdivida o trecho com as mesmas unidades antes de reaproveitar o arranjo nos demais blocos.
4. Mantenha as convenções entre regiões. Quando uma legenda for necessária, combine cor com rótulo ou forma para distinguir estados. Em revisões, indique as características aprovadas que o gerador deve manter.

## Monte e confira

- Use uma ferramenta raster, inclusive via código, para recortar margens, alinhar e posicionar os blocos proporcionais. Use uma tela maior quando necessário para preservar os pixels dos blocos e o espaço entre regiões.
- Ajuste a quantidade e o tamanho dos blocos ao mapa, à ordem de leitura e à [proporção da prancha final](../SKILL.md#padrão-obrigatório-para-novos-materiais). Use a resolução física da tela de destino como piso para a nitidez. Redistribua os blocos e amplie a área útil quando necessário, preservando as relações, os textos e as proporções dos elementos. Se o volume de um bloco exceder a capacidade do ImageGen, subdivida-o na geração e reúna as partes na montagem raster.
- Aplique a [conferência de cobertura e arte](auditoria.md#confira-fonte-cobertura-e-arte) à prancha montada como parte da produção de qualquer imagem nova. Em uma correção localizada, confira as unidades afetadas e os encaixes.
- Use os achados de cobertura para voltar ao bloco que precisa de mais explicação ou espaço. Corrija divergências de redação literal com uma geração localizada ou componha o texto exato durante a montagem, junto do elemento que ele identifica. Depois, confira novamente os itens corrigidos e os vizinhos. Examine as setas até o destino, a nitidez no zoom de leitura, a ordem de leitura, as margens e os encaixes no arquivo que será entregue.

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
