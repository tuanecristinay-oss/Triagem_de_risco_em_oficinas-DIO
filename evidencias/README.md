# Evidências da triagem

A entrevista e a avaliação de cenários foram executadas em consultas independentes. A [análise dos casos](../docs/triagem.md) confronta a opinião do modelo com os dados disponíveis. As transcrições incluem erros do modelo para que seja possível revisar cada decisão.

## O que precisou ser corrigido

**Uma premissa inventada.** No [ensaio inicial](09-ensaio-inicial.txt), o modelo supôs que um link era público. O enunciado só informava a existência do link. Também tentou pontuar o caso sem dados suficientes e escreveu uma multiplicação incorreta. A pergunta sobre o conteúdo apareceu tarde demais. A saída foi preservada para comparação e não deve ser usada como parecer técnico.

**Uma entrevista por etapas.** A instrução de abertura passou a pedir uma única pergunta e uma pausa. Na [nova sessão](01-contexto.txt), o mentor perguntou quem podia acessar o link e aguardou, sem comandos ou classificação. Cumpriu o objetivo de pedir contexto, mas escolheu o público antes da autorização. A permissão ainda precisa ser confirmada antes de qualquer orientação operacional. O programa da matriz, de forma independente, mantém o resultado pendente se faltar um fator.

**Uma conta conferida em Python.** No [caso já contextualizado](08-prioridade.txt), a pontuação caiu de 4 para 2. O modelo acertou os totais, mas disse que o impacto caiu. O conteúdo histórico não mudou. Pelas premissas dos [cenários](../casos.json), o impacto ficou em 2 e a probabilidade passou de 2 para 1. A diferença importa para decidir o próximo controle.

**O laboratório tem duas oficinas.** O [diagnóstico do modelo](02-analise.txt) acertou a concatenação e a CWE, mas presumiu uma única oficina e superestimou a exposição. O [cadastro de teste](../estudo/cadastro.py) contém duas oficinas. Também há um erro na conta do agente. Dois fatores médios dariam 2 × 2 = 4. No laboratório descrito, com acesso individual e apenas dados fictícios, a avaliação fundamentada é 1 × 1 = 1, baixa. A referência a T1190 só faz sentido para a hipótese de exploração de uma aplicação pública com objetivo de acesso inicial.

**A sintaxe depende do driver.** Em uma tentativa de reescrita o agente sugeriu marcadores `%s`, incompatíveis com o `sqlite3` deste laboratório. A base de conhecimento e o pedido de ajuste foram refinados para identificar o driver. A escolha do projeto é usar `:oficina` e `:apelido` com um dicionário cujas chaves aparecem sem dois-pontos. O [login implementado](../app.py) foi testado com o banco em memória. Após revisão, a [nova função proposta pelo agente](03-ajuste.txt) também foi testada em uma cópia temporária do projeto. Os sete testes de login passaram com essa versão.

**Um teste mais preciso.** No [reteste](07-reteste.txt), o modelo reconheceu os parâmetros nomeados, mas sugeriu o nome genérico `"Oficina"`. O cadastro real de demonstração usa `Gotas d'água` e `Aquarela`. A [suíte](../tests/test_oficinas.py) usa a constante correta, exige sucesso na oficina original e recusa na outra com o mesmo passe. Assim o teste consegue distinguir dois logins recusados de uma correção efetiva.

## Capturas e transcrições

| Etapa | Tela do terminal | Texto acessível |
| --- | --- | --- |
| Entrevista com o contexto incompleto | [Imagem](01-contexto.png) | [Transcrição](01-contexto.txt) |
| Diagnóstico da consulta inicial | [Imagem](02-analise.png) | [Transcrição](02-analise.txt) |
| Reescrita sugerida pelo agente | [Imagem](03-ajuste.png) | [Transcrição](03-ajuste.txt) |
| Login e cenários da matriz | [Imagem](04-laboratorio.png) | [Transcrição](04-laboratorio.txt) |
| Suíte completa | [Imagem](05-testes.png) | [Transcrição](05-testes.txt) |
| Regressão do login em memória | [Imagem](06-regressao.png) | [Transcrição](06-regressao.txt) |
| Revisão da implementação final | [Imagem](07-reteste.png) | [Transcrição](07-reteste.txt) |
| Antes e depois do controle de acesso | [Imagem](08-prioridade.png) | [Transcrição](08-prioridade.txt) |
| Primeira tentativa com erro de triagem | [Imagem](09-ensaio-inicial.png) | [Transcrição](09-ensaio-inicial.txt) |

![Primeira pergunta do agente na entrevista revisada](01-contexto.png)

## Confirmação local

Os 12 testes passaram nas séries 3.11, 3.12, 3.13 e 3.14 do Python. Sete verificam o login e cinco a matriz. O teste de regressão repete apenas o grupo de login. Com a função anterior em memória, a asserção dos parâmetros falhou e ocorreram três erros. Ao restaurar a implementação revisada, os sete voltaram a passar. Os cenários de infraestrutura são hipotéticos.

## Como estes registros foram obtidos

Sessões independentes em 18/12/2026, no terminal Linux de um ambiente de teste. Foram usados [Hermes Agent 0.21.0](https://github.com/NousResearch/hermes-agent/releases/tag/v2026.8.31), [Qwen3-4B-Instruct-2507](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF) em execução local com llama.cpp e Python 3.12.16. A especialização foi feita sem novo treinamento do modelo. A versão 0.21.0 foi escolhida porque permitiu rodar a CLI diretamente neste ambiente. O serviço auxiliar da versão 1.0.7 não pôde ser iniciado neste ambiente.

A leitura da configuração também foi checada sem inferência. Nas versões 0.21.0 e 1.0.7 do Hermes, a função `build_context_files_prompt` encontrou o conteúdo integral de `AGENTS.md` na pasta correta. Os sete arquivos de skill da tabela foram localizados e os campos YAML `name` e `description` foram validados. Essa verificação confirma o contexto disponível para o modelo. A decisão de segui-lo é observada separadamente nas conversas.

As imagens mostram a reprodução, em um emulador de terminal, das sessões reais registradas em um pseudoterminal Bash. O texto correspondente preserva as respostas e retira os códigos visuais do terminal. O registro é do ambiente de testes, sem captura da área de trabalho de quem publica o projeto.

O [auxiliar](../demonstrar.py) usa o [modo de consulta única do Hermes](https://hermesagent.com/docs/reference/cli-commands) a partir da raiz. Ele verifica a referência da skill em [AGENTS.md](../AGENTS.md) e inclui o conteúdo da persona, do guia, do roteiro e, quando necessário, do código. A opção `--previa` permite conferir o texto enviado. Os pedidos foram refinados ao longo dos ensaios. Os registros selecionados preservam o texto recebido em cada etapa. O programa não cria nem corrige a resposta do modelo. Os exemplos documentam a execução com os arquivos fornecidos explicitamente. A seleção espontânea da habilidade pode variar com o modelo e o harness.

As verificações do Python são independentes da IA. Elas usam um banco descartável e dados de demonstração. O conteúdo enviado a um provedor diferente deve ser revisto antes de qualquer sessão.
