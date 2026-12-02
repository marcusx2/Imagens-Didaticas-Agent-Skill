# Produção

## Gere os blocos

1. Comece com o [mapa de cobertura conferido](planejamento.md#faça-o-mapa-de-cobertura). Dimensione cada bloco pelas entradas que ele precisa ensinar. Preserve a unidade da prancha na montagem e varie o espaço entre os assuntos conforme a densidade.
2. Use **ImageGen** para criar ilustrações, textos, diagramas, faixas, símbolos e setas. Use código ou SVG para produzir essa arte somente quando solicitado. Para cada bloco, leve ao prompt as entradas que ele atende, seus identificadores e os elementos visuais que ensinam cada item. Especifique inscrições, condições e destinos das setas. Diferencie rótulos e exemplos didáticos dos trechos que exigem redação literal.
3. Em pranchas densas, teste cedo um bloco que concentre os tipos de dificuldade do recorte, como subitens, condições ou comparações. Confira no bloco que saiu do ImageGen se os itens são localizáveis, legíveis e explicados. Se houver perda de conteúdo ou leitura, subdivida ou amplie a área antes de repetir o arranjo nos demais blocos.
4. Mantenha as convenções entre regiões. Quando uma legenda for necessária, combine cor com rótulo ou forma para distinguir estados. Em revisões, indique as características aprovadas que o gerador deve manter.

## Monte e confira

- Use uma ferramenta raster, inclusive via código, para recortar margens, alinhar e posicionar os blocos proporcionais. Use uma tela maior quando necessário para preservar os pixels dos blocos e o espaço entre regiões.
- Prefira uma composição equilibrada que acomode a hierarquia e a ordem de leitura. Ajuste proporção, quantidade e tamanho dos blocos ao conteúdo. Use a resolução física da tela de destino como piso para uma nova prancha. Se ela for desconhecida, registre uma estimativa, como 3840 × 2160 para uma tela horizontal.
- Faça a [conferência de cobertura e arte](auditoria.md#confira-fonte-cobertura-e-arte) sobre a prancha montada. Em uma prancha nova detalhada, faça a leitura independente prevista nessa referência como parte da produção, mesmo que o usuário tenha solicitado somente a imagem. Em uma correção localizada, confira as unidades afetadas e os encaixes.
- Use os achados de cobertura para voltar ao bloco que precisa de mais explicação ou espaço. Depois, confira novamente os itens corrigidos e os vizinhos. Examine as setas até o destino, a nitidez no zoom de leitura, a ordem de leitura, as margens e os encaixes no arquivo que será entregue.

## Exporte e confirme a entrega

- Gere o JPG final a partir do PNG mestre por padrão. Aplique o fator de escala pedido, preservando a proporção. Respeite o formato explícito e a solicitação de adiar a exportação, quando houver.
- Abra o arquivo entregue na resolução nativa. Confira dimensões, codificação e nitidez e inspecione regiões densas, encaixes, cortes e deformações. Se houver redução de escala, confira se os itens continuam legíveis.
- Declare a cobertura concluída quando todas as unidades abrangidas estiverem cobertas no nível de detalhe pedido e as exclusões forem compatíveis com o recorte. Quando uma limitação concreta impedir a conclusão, informe o trecho pendente e o motivo. Use o mapa como registro de trabalho e apresente-o quando o pedido o exigir.

## Compatibilidade com Firefox

- **JPG.** Exporte como JPEG sequencial (*baseline*), com sRGB em 8 bits por canal e alta qualidade. Desative a opção progressiva e confirme o marcador **SOF0** quando houver inspeção de cabeçalho.
- **PNG.** Exporte como PNG estático, em sRGB com 8 bits por canal. Desative o entrelaçamento, que corresponde ao valor **0** no campo *Interlace method* do cabeçalho **IHDR**. Preserve o alfa quando a imagem depender de transparência.
- Confira o arquivo entregue. Teste a abertura no navegador quando solicitado.

## Mantenha os arquivos do projeto

- Trabalhe em uma cópia ao revisar um original fornecido, salvo pedido de substituição. Preserve a última versão validada até conferir a nova. Conserve a entrega atual, o mestre, os blocos em uso e os registros e referências necessários à próxima revisão.
- Depois da conferência, limpe tentativas descartadas, versões substituídas e temporários sem função. Verifique os caminhos resolvidos e limite a limpeza aos arquivos de trabalho gerados para o projeto ativo. Preserve originais, arquivos de outros projetos, caches compartilhados e versões que o usuário pediu para guardar.
