# O que precisa de atenção primeiro?

Uma oficina chamada `Gotas d'água` recebe uma inscrição válida e a aplicação retorna erro. Em outro cenário, uma equipe recebe um link para um relatório interno que deveria ficar restrito a uma pessoa. A prioridade depende do público, dos dados e do efeito em cada caso.

## 1. Falha de acesso à oficina

**Contexto.** O cadastro de teste inclui duas oficinas. O apelido `lia` existe nas duas, com passes distintos. Todo o exercício usa SQLite em memória, com registros fictícios e acesso local.

**Evidência.** A [versão anterior](../estudo/antes/app.py) insere o nome da oficina e o apelido no próprio texto SQL. O apóstrofo interrompe a delimitação de texto e a consulta falha. Uma entrada que mudasse a condição de busca também poderia alterar o registro selecionado. A verificação posterior do passe continua sendo outro controle. Não houve demonstração de acesso indevido.

**Impacto.** A disponibilidade de uma operação foi afetada. A seleção errada poderia comprometer a integridade da decisão de acesso. O efeito sobre confidencialidade dependeria dos registros expostos pela aplicação. Os dados fictícios limitam o impacto atual a 1.

**Probabilidade.** O erro é reproduzível. A probabilidade de dano a pessoas ou dados reais é baixa, valor 1, porque o exercício é individual e isolado.

**Severidade.** Neste recorte, 1 × 1 = 1, baixa. Na hipótese de entrada pública desprotegida com dados sensíveis, o mesmo defeito poderia receber 3 × 3 = 9, alta.

**Ação.** O [login revisado](../app.py) mantém os dois critérios de seleção e fornece os valores em um dicionário separado.

```python
consulta = (
    "SELECT sal, verificador FROM inscricoes "
    "WHERE oficina = :oficina AND apelido = :apelido"
)
valores = {"oficina": oficina, "apelido": apelido}
linha = db.execute(consulta, valores).fetchone()
```

**Verificação.** A inscrição correta passa após a mudança. Um passe da primeira oficina é recusado na segunda, mesmo com o mesmo apelido. Um apelido ausente ou um passe errado também é recusado. O [teste de parâmetros](../tests/test_oficinas.py) confere os dois nomes e o dicionário enviados ao driver.

**Risco residual.** A causa foi removida nesta consulta. Reutilizar uma busca sem considerar a oficina poderia criar um erro de autorização independente da injeção SQL. O teste com duas oficinas protege esse limite. Controles de sessão, tentativas e recuperação de conta ficam fora deste protótipo.

A fraqueza é [CWE-89](https://cwe.mitre.org/data/definitions/89.html). [T1190](https://attack.mitre.org/techniques/T1190/) é uma relação condicional com acesso inicial por uma aplicação pública. Não se observou essa técnica no laboratório.

## 2. Acesso ao relatório de erros

Neste exercício de mesa, o relatório contém informação interna com efeito limitado sobre o trabalho de uma equipe. O compartilhamento com pessoas além das previstas afeta a confidencialidade. Não há evidência de alteração dos registros ou indisponibilidade.

| Fase hipotética | Impacto | Probabilidade | Severidade |
| --- | --- | --- | --- |
| Grupo interno maior que o previsto | 2 | 2 | 4, média |
| Após confirmar acesso exclusivo da responsável | 2 | 1 | 2, baixa |

**Por que o impacto permanece igual?** O conteúdo histórico ainda existe. Restringir quem pode consultar o relatório reduz a chance de acesso indevido. Remover dados desnecessários dos próximos registros é outra decisão que pode diminuir o impacto futuro.

**Como verificar.** Em um ambiente próprio com registros fictícios, compare a visão de uma conta autorizada e a de outra fora do grupo. A primeira deve continuar a trabalhar e a segunda deve receber recusa. Confirme que cópias e links antigos também foram considerados. Se a responsável perder acesso, restaure a permissão mínima pelo canal administrativo aprovado. Os números posteriores são estimativas condicionais. Nenhuma permissão real foi modificada.

## 3. Quando ainda não cabe uma nota

Um servidor Ubuntu exposto, sem detalhes sobre propriedade, serviço ou dados, permanece pendente. O agente deve começar pela autorização e depois perguntar o que está acessível. A [matriz](../matriz.py) mantém o resultado pendente se qualquer um dos fatores for desconhecido. Nos [cenários](../casos.json), isso aparece como `null`. O cálculo só começa após a entrevista.

A [base de conhecimento](../agent/knowledge/fundamentos-de-risco.md) documenta a escala. O programa verifica a consistência dos valores. A escolha e a justificativa de cada valor dependem de julgamento humano.

## Controle de regressão

O comando `python -m tests.regressao` executa três rodadas dos testes do login. Primeiro verifica a implementação atual. Em seguida, troca temporariamente a função testada pela anterior, apenas em memória, e exige que o teste dos parâmetros detecte o problema. Por fim, confirma que a versão corrigida volta a passar. Nenhum arquivo é sobrescrito. O [código do controle](../tests/regressao.py) e o [registro das rodadas](../evidencias/06-regressao.txt) permitem conferir o procedimento.
