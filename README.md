# DIO Agent | Triagem de risco em oficinas

**Tuane** · Análise de risco · Segurança de dados · Python

O relatório de erros de uma oficina ficou acessível por um link. Quem consegue abrir o relatório? Que dados aparecem nele? Essas respostas mudam a prioridade. A proposta deste mentor é descobrir o contexto antes de sugerir qualquer ação.

[Conhecer os casos](docs/triagem.md) · [Conferir as evidências](evidencias/README.md) · [Entender a entrevista](skills/risk-triage/README.md)

## Um mesmo problema pode ter duas prioridades

A melhoria deste projeto é um formato de triagem comparável. O agente registra evidência, impacto, probabilidade, severidade, ação, verificação e risco residual. A escala usa valores de 1 a 3. A pontuação resulta de impacto × probabilidade e fica pendente se faltar informação.

| Situação didática | Conta | Severidade |
| --- | --- | --- |
| Login frágil em um banco individual de demonstração | 1 × 1 = 1 | Baixa |
| Mesmo defeito se o serviço fosse público com dados sensíveis | 3 × 3 = 9 | Alta |
| Relatório interno acessível a um grupo maior que o previsto | 2 × 2 = 4 | Média |
| Relatório se o acesso fosse limitado à responsável | 2 × 1 = 2 | Baixa |
| Ubuntu sem detalhes do serviço e dos dados | Faltam dados | Pendente |

O [programa da matriz](matriz.py) calcula os resultados a partir de [cinco cenários justificados](casos.json). Os valores são didáticos. A estimativa de um controle futuro só pode ser confirmada após verificação. O [estudo dos casos](docs/triagem.md) explica as escolhas.

## O laboratório de login

O nome `Gotas d'água` é suficiente para revelar um problema na [consulta anterior](estudo/antes/app.py). A [versão corrigida](app.py) usa dois parâmetros nomeados, `:oficina` e `:apelido`. O mesmo apelido aparece em duas oficinas, cada uma com um passe próprio. Isso permite testar se o acesso continua restrito à inscrição certa.

![Saída local com a revisão do login e a triagem dos cinco casos](evidencias/04-laboratorio.png)

Abra o projeto no VS Code. Na pasta que contém [AGENTS.md](AGENTS.md), use Python 3.11 ou superior. Não há dependências externas para esta parte. Se o Windows usar o inicializador do Python, troque `python` por `py -3`.

```bash
python app.py
python -m estudo.comparar
python matriz.py
python -m unittest discover -s tests -v
python -m tests.regressao
```

O [cadastro](estudo/cadastro.py) é criado em memória com dados fictícios. A [comparação](estudo/comparar.py) mostra a falha e o reteste. São **12 testes** entre [oficinas](tests/test_oficinas.py) e [matriz](tests/test_matriz.py), incluindo as nove combinações de valores, dados ausentes e entradas inválidas. O último comando testa o grupo de login novamente. Ele verifica se os testes detectam a consulta antiga antes de repetir a versão corrigida.

## Como a especialização funciona

O ponto de partida é o [DIO Agent](https://github.com/digitalinnovationone/dio-agent/tree/5f5e11d95583d0eabcd883b214ef0e51bfb8889c). O agente recebe instruções em Markdown, sem treinamento adicional do modelo.

| Skill | Como ajuda | Arquivos |
| --- | --- | --- |
| Triagem de risco | Faz uma entrevista curta, justifica a prioridade e reavalia o controle | [Roteiro](skills/risk-triage/SKILL.md) e [explicação](skills/risk-triage/README.md) |

A [persona](agent/persona.md) orienta a conversa para quem pode ser afetado. A [base de conhecimento](agent/knowledge/fundamentos-de-risco.md) define vulnerabilidade, ameaça, risco, confidencialidade, integridade, disponibilidade e controles. A [tabela do agente](AGENTS.md) inclui a nova habilidade ao lado das seis originais.

## Uma conversa com o Hermes

1. Instale a [linha de comando do Hermes](https://hermesagent.com/docs/getting-started/installation) e configure um modelo com `hermes setup` se necessário.
2. Abra o terminal na raiz do projeto e execute `hermes`. Comece com a [pergunta sobre o relatório](roteiros/01-contexto.txt). O agente deve pedir autorização e contexto. Evite enviar links reais ou dados de pessoas.
3. Continue com os dados do [caso de prioridade](roteiros/04-prioridade.txt). Observe o que muda quando o grupo de leitura diminui e o conteúdo permanece igual.
4. Para revisar o código, abra outra conversa e use [análise inicial](roteiros/02-analise.txt), [reescrita](roteiros/05-ajuste.txt) e [reteste](roteiros/03-reteste.txt).

### Como a entrevista mudou

![O agente pergunta quem pode abrir o link antes de classificar o risco](evidencias/01-contexto.png)

No [primeiro ensaio](evidencias/09-ensaio-inicial.txt), o modelo supôs que o link era público e tentou calcular uma pontuação sem dados suficientes. Ao separar a entrevista do parecer, a resposta passou a pedir o público do relatório. A autorização ainda deve ser confirmada. A [revisão da sessão](evidencias/README.md) explica por que a classificação exige uma conferência em Python.

### Repetir o ensaio registrado

O [auxiliar de demonstração](demonstrar.py) inclui os arquivos do exercício em cada consulta ao Hermes. Essa opção ajuda quando o modelo deixa de abrir algum arquivo. Cada comando abaixo é uma sessão independente. A prévia é local. As demais consultas usam o provedor escolhido, que pode receber o conteúdo e cobrar pelo uso.

```bash
python demonstrar.py contexto --previa
python demonstrar.py contexto
python demonstrar.py prioridade
python demonstrar.py analise
python demonstrar.py ajuste
python demonstrar.py reteste
```

As respostas reais e as observações sobre os limites do modelo estão nas [evidências](evidencias/README.md). A matriz e o SQLite funcionam sem acesso a um servidor.

O [roteiro da entrevista](roteiros/README.md) mostra como fornecer os dados aos poucos e pedir a revisão da própria skill.
