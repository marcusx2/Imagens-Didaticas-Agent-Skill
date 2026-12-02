# Imagens Didáticas

<img src="assets/icon-small.png" width="64" height="64" alt="Ícone do ImageGen com uma pilha de três livros">

Skill para planejar, produzir, revisar e auditar imagens didáticas no Codex. Use um material de referência, uma norma, um edital ou uma imagem existente para definir o que cada prancha precisa ensinar e como representar seus conceitos.

## Instalação no Codex

1. Extraia o ZIP e coloque a pasta **imagens-didaticas** em **~/.codex/skills/**. O arquivo [SKILL.md](SKILL.md) fica diretamente dentro da pasta da skill.
2. No Codex, mencione **$imagens-didaticas** na sua solicitação.

O ImageGen integrado ao Codex cria as ilustrações, os diagramas e os textos da prancha. Os blocos podem ser reunidos em uma tela maior para manter os detalhes legíveis ao ampliar. O planejamento e a auditoria de imagens existentes podem ser feitos com o material fornecido.

## Como a skill trabalha

- **Planejamento.** Adota o estudo detalhado por padrão. Antes de gerar, mapeia o que cada unidade precisa ensinar e quais elementos da cena ou do diagrama permitem entender a explicação.
- **Produção.** Dimensiona as regiões pelo conteúdo, gera os blocos ilustrados e faz a conferência da prancha montada contra a fonte. Entrega em JPG por padrão.
- **Auditoria.** Confere por unidade a fidelidade à fonte, a legibilidade e o que a imagem permite entender. Apresenta correções por prioridade e melhorias em separado.

## Exemplos de pedidos

- “Use $imagens-didaticas para planejar uma prancha a partir do manual fictício de uma biblioteca itinerante. Use o nível de detalhe da prancha de referência e mantenha cada item numerado ligado à cena que o explica.”
- “Use $imagens-didaticas para gerar as imagens do plano fictício de cuidados de um jardim de nuvens. Monte os blocos em uma prancha de estudo.”
- “Use $imagens-didaticas para auditar a prancha do regulamento fictício de uma feira de lanternas. Verifique se cada figura e seta ensina o que o texto descreve. Quero somente os achados.”

## Licença

[MIT](LICENSE)
