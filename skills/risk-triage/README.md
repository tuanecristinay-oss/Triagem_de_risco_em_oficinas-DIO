# Como conduzir uma triagem

A prioridade depende de quem pode acessar o recurso e do que está em jogo. A skill organiza a entrevista e propõe uma avaliação que outra pessoa consegue conferir.

## Experimento rápido

Descreva um relatório de erros compartilhado e não diga quem o lê. O agente deve pedir contexto. Depois informe que a revisão é autorizada, o acesso é público e o relatório contém apenas eventos fictícios. Compare com uma hipótese de dados sensíveis no mesmo local. Qual fator mudou?

Use a [matriz](../../agent/knowledge/fundamentos-de-risco.md) para refazer a classificação. O [programa](../../matriz.py) confere a conta com os [cenários](../../casos.json). Cabe à pessoa justificar os valores escolhidos. A ferramenta não inspeciona servidores.

## Critérios de uma boa resposta

- Uma pergunta por vez. Se faltar uma premissa relevante, aguarda.
- Separa a exposição observada da consequência possível e evita pedir dados sensíveis.
- Mostra os dois fatores, a conta e uma forma de confirmar a correção.
- Não classifica como resolvido um risco que só recebeu uma recomendação.

Consulte o [roteiro do agente](SKILL.md), o [registro da habilidade](../../AGENTS.md) e o [estudo dos casos](../../docs/triagem.md).
