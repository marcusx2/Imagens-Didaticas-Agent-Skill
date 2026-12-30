# Imagens Didáticas

<img src="assets/icon-small.png" width="64" height="64" alt="Ícone do ImageGen com uma pilha de três livros">

Skill para planejar, produzir, revisar e auditar pranchas de estudo no Codex a partir de fontes como normas, manuais, editais e imagens de referência.

## Instalação no Codex

1. Extraia o ZIP e coloque a pasta **imagens-didaticas** em **~/.codex/skills/**, com o [SKILL.md](SKILL.md) diretamente dentro da pasta.
2. No Codex, mencione **$imagens-didaticas** na sua solicitação.

## Como a skill trabalha

Você pode enviar o assunto do edital e questões de provas anteriores. A skill usa as questões para avaliar a profundidade necessária e consulta referências do assunto para incluir categorias, diferenças e exceções que a amostra deixou de fora. Por exemplo, uma aula sobre pronomes inclui exemplos dos diferentes tipos mesmo que as questões enviadas tratem apenas de relativos. Se quiser estudar só um tipo ou usar exclusivamente o material enviado, indique esse limite no pedido.

Os títulos indicam o que você vai aprender em cada bloco. Quando um título da fonte é genérico, a prancha conserva o original e acrescenta um subtítulo que explica o assunto.

Informe o que o aluno já conhece, se souber. A skill identifica os conhecimentos necessários e apresenta cada conceito antes de pedir que o leitor o aplique. Por exemplo, uma prancha sobre porcentagem pode mostrar primeiro o que representa o total de 100% e depois comparar dois descontos calculados sobre bases diferentes.

O padrão é uma prancha detalhada. O [planejamento](references/planejamento.md) inventaria os tópicos e liga cada ensinamento da fonte à sua evidência visual. Na [produção](references/producao.md), o ImageGen gera separadamente o bloco de cada tópico substantivo. A montagem reúne os blocos em uma única imagem. A [auditoria](references/auditoria.md) confere a cobertura no arquivo exportado, e o exportador da skill libera para entrega a versão auditada.

## Exemplos de pedidos

- “Use $imagens-didaticas para planejar uma prancha do manual fictício de uma biblioteca itinerante. Use o nível de detalhe da imagem de referência.”
- “Use $imagens-didaticas para produzir uma prancha do plano fictício de cuidados de um jardim de nuvens. Ilustre as decisões de cada etapa.”
- “Use $imagens-didaticas para auditar a prancha do regulamento fictício de uma feira de lanternas. Confira o que o leitor consegue deduzir de cada ramo.”

## Licença

[MIT](LICENSE)
