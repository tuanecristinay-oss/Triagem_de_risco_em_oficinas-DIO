# O que muda a prioridade de um incidente potencial

Uma **vulnerabilidade** é uma fraqueza, como deixar um relatório de diagnóstico aberto a qualquer pessoa. Uma **ameaça** pode ser um visitante que consulta esse relatório sem permissão. O **risco** depende da chance de dano e de quais pessoas, dados ou atividades estariam em jogo.

A tríade CIA ajuda a perguntar o que se perderia. **Confidencialidade** protege o acesso à informação. **Integridade** protege a correção dos registros e das decisões. **Disponibilidade** protege o acesso ao serviço quando ele é necessário. Um log público pode violar a primeira mesmo que o sistema continue funcionando.

## Matriz didática de triagem

Use o maior impacto plausível entre as três propriedades. Estime a probabilidade de dano no cenário descrito, separada da facilidade de reproduzir um defeito no laboratório.

| Valor | Impacto | Probabilidade |
| --- | --- | --- |
| 1 | Baixo. Dados fictícios ou efeito individual reversível | Baixa. Acesso controlado e isolado |
| 2 | Médio. Trabalho de equipe prejudicado ou dados internos limitados | Média. Grupo restrito com acesso ou controle parcial |
| 3 | Alto. Informação sensível exposta ou interrupção essencial | Alta. Acesso aberto e sem controle eficaz |

Multiplique impacto por probabilidade. O produto 1 ou 2 indica severidade **baixa**, 3 ou 4 **média**, 6 ou 9 **alta**. Se faltar um dos fatores, a severidade fica **pendente**. Não use zero como substituto. A escala é uma escolha deste projeto e não equivale a CVSS. A revisão de uma falha corrigida deve separar o encerramento da falha do risco de ela voltar.

## Boas práticas em cada caso

- **Login.** Passe valores por parâmetros. Uma string montada com dados de entrada pode mudar a sintaxe SQL. [CWE-89](https://cwe.mitre.org/data/definitions/89.html) identifica a fraqueza. [T1190 – Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/) só é uma relação possível se a exploração de um serviço público servir para acesso inicial. Um laboratório local não demonstra esse evento.
- **Driver do laboratório.** [SQLite no Python](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries) aceita o formato nomeado com marcadores como `:campo` no SQL e um dicionário com a chave `campo`, sem os dois-pontos. Um marcador `%s` de outros drivers não funciona neste exemplo. Cada condição da consulta exige o seu próprio valor.
- **Dados.** Use um verificador de senha com sal individual e comparação segura. Não guarde senhas, tokens ou dados pessoais desnecessários nos registros de eventos. Restrinja acesso e defina retenção.
- **Serviço exposto.** Confirme a finalidade, os usuários previstos, as permissões, as atualizações e o plano de recuperação. Uma exposição planejada não prova uma falha. Antes de restringir acesso, garanta uma via autorizada de recuperação.

## Para aprofundar

[Critérios de risco da OWASP](https://owasp.org/www-community/OWASP_Risk_Rating_Methodology) · [Logs seguros](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) · [Consultas parametrizadas](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html) · [Senhas](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
