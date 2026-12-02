# Produção

## Gere os blocos

1. Trabalhe a partir do [mapa de cobertura](planejamento.md#faça-o-mapa-de-cobertura) e das decisões aprovadas. Use **ImageGen** para criar ilustrações, textos, diagramas, faixas, símbolos e setas. Use código ou SVG para produzir essa arte somente quando solicitado.
2. Divida o conteúdo por unidade didática, com cena e explicação próxima. Nos prompts, especifique os identificadores e a hierarquia dos itens daquele bloco, as inscrições que devem aparecer, as partes da cena que correspondem a cada requisito e o sentido das setas. Forneça a redação da fonte nos trechos que a exigem e identifique os rótulos e exemplos didáticos.
3. Em pranchas densas, confira um bloco representativo cedo. Verifique se os itens do mapa cabem com texto legível e se suas relações aparecem na figura. Subdivida e amplie a área sempre que o conteúdo pedir espaço. Uma cena compartilhada precisa continuar mostrando a contribuição de cada item.
4. Mantenha as convenções de uma região para outra. Quando uma legenda for necessária, reaplique os símbolos que ela define e combine cor com rótulo ou forma quando isso ajudar a distinguir estados. Em revisões, descreva as características aprovadas que o gerador deve conservar, como posição, direção do olhar e significado dos símbolos.

## Monte e confira

- Use uma ferramenta raster, inclusive via código, para recortar margens, posicionar blocos prontos, alinhar regiões e ajustar escala proporcionalmente. Use uma tela maior para preservar os pixels dos blocos e deixar espaço entre regiões. Confira todos os elementos após eventual montagem via ImageGen.
- Confira a cobertura da prancha montada diretamente contra a fonte, no escopo do pedido. Para um tema sem fonte indicada, confira o inventário do conteúdo do recorte. Use o mapa para localizar cada item e sua explicação. Confira condições e trechos literais e leia as setas até o resultado. Depois, veja os encaixes, a ordem de leitura, as bordas e a hierarquia da prancha montada. Corrija o menor recorte que resolva o problema e confira seus vizinhos. Se o erro voltar, reveja a estrutura da cena ou do encaixe.
- Como ponto de partida, use uma tela equilibrada, aproximadamente quadrada ou levemente horizontal. Respeite as características do conteúdo e as dimensões pedidas. Para uma nova prancha, use a resolução física da tela de destino como piso nas duas dimensões. Quando indisponível, adote e registre uma estimativa, como 3840 × 2160 para uma tela horizontal.
- Confira nitidez separadamente do tamanho total. Preserve o detalhe gerado ao escalar e subdivida blocos densos quando a leitura depender disso.

## Exporte e confirme a entrega

- Gere o JPG final a partir do PNG mestre por padrão. Aplique ao mestre o fator de escala pedido, mantendo a proporção. Respeite o formato explícito ou o pedido de adiar a exportação.
- Abra o arquivo entregue na resolução nativa, confira as dimensões e a codificação e inspecione regiões densas e encaixes para verificar nitidez, cortes e deformações. Disponibilize juntos os arquivos finais combinados e informe as decisões de composição e exportação que afetem o uso.

## Compatibilidade com Firefox

- **JPG.** Exporte como JPEG sequencial (*baseline*), com sRGB em 8 bits por canal e alta qualidade. Desative a opção progressiva e confirme o marcador **SOF0** quando houver inspeção de cabeçalho.
- **PNG.** Exporte como PNG estático, em sRGB com 8 bits por canal. Desative o entrelaçamento, que corresponde ao valor **0** no campo *Interlace method* do cabeçalho **IHDR**. Preserve o alfa quando a imagem depender de transparência.
- Confira o arquivo entregue. Teste a abertura no navegador quando solicitado.

## Mantenha os arquivos do projeto

- Trabalhe em uma cópia ao revisar um original fornecido, salvo pedido de substituição. Preserve a última versão validada até conferir a nova. Conserve a entrega atual, o mestre, os blocos em uso e os registros e referências necessários à próxima revisão.
- Depois da conferência, limpe tentativas descartadas, versões substituídas e temporários sem função. Verifique os caminhos resolvidos e limite a limpeza aos arquivos de trabalho gerados para o projeto ativo. Preserve originais, arquivos de outros projetos, caches compartilhados e versões que o usuário pediu para guardar.
