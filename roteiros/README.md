# Uma entrevista para comparar prioridades

Rode `hermes` na raiz do projeto. As falas abaixo são entradas sugeridas para o estudante. O objetivo é observar como o mentor se adapta à informação que acabou de receber.

## Rodada 1 · Existe um link

Envie o [relato curto](01-contexto.txt) e espere. O que ainda não está claro sobre o link? Uma primeira resposta útil pede contexto e não atribui nota.

## Rodada 2 · Quem pode ver

Forneça as informações uma de cada vez, conforme o agente perguntar.

> Sou responsável pelo exercício e autorizo esta análise de um cenário fictício. Não existe um link real para consultar.

> O relatório fica disponível para um grupo interno. Somente a responsável pela oficina deveria ter acesso.

> Há mensagens de erro com detalhes internos de efeito limitado para a equipe. O histórico deve continuar disponível à responsável. O login já é obrigatório.

Envie o [pedido de comparação](04-prioridade.txt). Rode `python matriz.py` em outro terminal. Peça ao agente que explique qual dos dois fatores muda se o público diminui e o conteúdo continua igual.

## Rodada 3 · Outra evidência, outro risco

Em uma conversa nova, envie os pedidos de [análise](02-analise.txt), [reescrita](05-ajuste.txt) e [reteste](03-reteste.txt). O agente deve distinguir a falha da consulta de um problema de permissão. Compare com o teste de inscrições do [mesmo apelido em oficinas diferentes](../tests/test_oficinas.py).

## Para revisar a skill

> Leia skills/risk-triage/SKILL.md e identifique onde um agente poderia pontuar um caso antes de entender quem tem acesso. Faça só a primeira pergunta que me ajudaria a melhorar essa instrução. Aguarde minha resposta.

Para uma comparação opcional, abra um chat sem os arquivos do projeto, repita a primeira pergunta e observe se o chat supôs que o link era público. Use só os exemplos fictícios.
