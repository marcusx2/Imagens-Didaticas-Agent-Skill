# Imagens Didáticas

<img src="assets/icon-small.png" width="64" height="64" alt="Ícone do ImageGen com uma pilha de três livros">

Skill para planejar, produzir, revisar e auditar pranchas de estudo no Codex a partir de fontes como normas, manuais, editais e imagens de referência.

## Instalação no Codex

1. Extraia o ZIP e coloque a pasta **imagens-didaticas** em **~/.codex/skills/**, com o [SKILL.md](SKILL.md) diretamente dentro da pasta.
2. No Codex, mencione **$imagens-didaticas** na sua solicitação.

## Como usar

### 1. Aprender um assunto sem questões

> Use $imagens-didaticas para criar uma aula sobre pronomes. Mostre como reconhecer cada tipo em uma frase.

A skill pesquisa a teoria, compara referências adequadas ao seu nível e organiza uma sequência de explicações e exemplos. Você pode indicar o edital, delimitar um subtópico ou pedir o uso exclusivo dos materiais enviados.

### 2. Estudar um assunto com questões

> Use $imagens-didaticas para ensinar pronomes com base no edital e nas questões anexas da banca.

Você recebe uma imagem com duas partes. Ao enviar questões para uma aula, o processo é automático.

1. **Aula teórica.** A skill prepara e confere a aula completa a partir das referências. Mesmo que as questões só tratem de pronomes relativos, uma aula sobre pronomes ensina também os outros tipos.
2. **Aplicações de prova.** A skill analisa as questões e reúne dificuldades semelhantes. Exemplos novos mostram como reconhecer armadilhas e aplicar a teoria em outros contextos. Uma questão isolada permite demonstrar uma aplicação. Para apontar tendências da banca, é preciso evidência suficiente.

Se surgir uma lacuna essencial, a skill consulta a teoria, corrige a explicação e confere o resultado. Você pode pedir uma organização diferente ou a resolução de uma questão específica.

### Quando os assuntos fazem parte de uma série

Se você estiver estudando vários tópicos em sequência, a skill organiza as aulas em conjunto automaticamente, mesmo que você peça uma imagem por vez. No início de cada imagem, você vê o que estudar antes e para quê. As sugestões de aprofundamento ficam separadas dos pré-requisitos.

Por exemplo, em uma aula de interpretação, você pode aprender que “o bairro” representa os moradores de um lugar e como isso muda a leitura da frase. A imagem indica onde estudar metonímia em **Figuras de linguagem**. A skill reserva essa explicação para a aula de figuras, mesmo que os exercícios dessa aula não mencionem metonímia. Se o assunto não tiver um lugar melhor na série, ele é explicado na própria aula.

Para estudar em qualquer ordem, peça “Quero imagens independentes, sem referências entre elas”. Uma aula avulsa já inclui o que você precisa para acompanhá-la.

### 3. Estudar uma norma ou um documento na íntegra

> Use $imagens-didaticas para explicar a norma anexa na íntegra. Preserve a numeração das seções e mostre como aplicar os requisitos e suas exceções.

Envie o documento completo e indique a edição desejada. A skill segue a estrutura da fonte e explica todo o conteúdo substantivo, incluindo definições, alíneas, condições, exceções, notas, figuras, tabelas e anexos informativos e normativos. Cada tópico substantivo pode ser localizado pela estrutura original. A explicação mostra como as partes se relacionam. A prancha distingue obrigações, recomendações e permissões.

Você pode enviar questões para orientar os exemplos. Mesmo as seções sem questões recebem cobertura integral. Se alguma parte estiver ausente ou ilegível, a skill informa o que ficou sem verificação.

**Como escolher quando há uma norma nos dois pedidos?** Se você pedir uma aula sobre controle de acesso com apoio da norma, a skill seleciona as partes pertinentes ao assunto. Se pedir para estudar a norma inteira, a prancha também ensina os demais assuntos do documento.

## Como a skill trabalha

Os títulos indicam o que você vai aprender em cada seção. Quando um título da fonte é genérico, a prancha conserva o original e acrescenta um subtítulo que explica o assunto.

Informe o que o aluno já conhece, se souber. A skill identifica os conhecimentos necessários e apresenta cada conceito antes de pedir que o leitor o aplique. Por exemplo, uma prancha sobre porcentagem pode mostrar primeiro o que representa o total de 100% e depois comparar dois descontos calculados sobre bases diferentes.

A skill [planeja a aula](references/planejamento.md#construa-o-percurso-da-aula) antes da imagem. Em uma aula sobre gêneros textuais, por exemplo, você pode comparar uma notícia e um convite sobre a mesma feira. Depois de identificar a finalidade de cada texto, fica mais fácil entender como um convite pode contar uma história e continuar sendo um convite.

Se tiver um material que ensina bem o assunto, envie o link ou arquivo e diga o que gostou na explicação. A skill pode usar a sequência e os exemplos como referência didática. A [revisão](references/auditoria.md#leia-a-aula-inteira) verifica se a aula inteira permite aplicar o que foi aprendido em uma situação nova.

## Formato da imagem

Por padrão, você recebe uma prancha detalhada em JPG. Para preservar a resolução, o ImageGen produz partes da composição separadamente. A [montagem](references/producao.md#produção-em-alta-resolução-com-imagegen) reúne tudo em uma única imagem contínua. Uma mesma explicação pode atravessar várias partes.

Para ampliar a aula e selecionar o texto, peça **SVG vetorial nativo**. O desenho e os textos são produzidos diretamente nesse formato.

## Exemplos de pedidos

- “Use $imagens-didaticas para planejar uma prancha do manual fictício de uma biblioteca itinerante. Use o nível de detalhe da imagem de referência.”
- “Use $imagens-didaticas para produzir uma prancha do plano fictício de cuidados de um jardim de nuvens. Ilustre as decisões de cada etapa.”
- “Use $imagens-didaticas para auditar a prancha do regulamento fictício de uma feira de lanternas. Confira o que o leitor consegue deduzir de cada ramo.”

## Licença

[MIT](LICENSE)
