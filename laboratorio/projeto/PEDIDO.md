# Consulta de vencidos

Revise a primeira entrega de `vencidos(editais, agora)`. A equipe quer identificar oportunidades encerradas sem perder o histórico.

- Cada registro tem um identificador textual, um prazo do tipo `date` ou `None` e um indicador booleano de cancelamento.
- O prazo inclui o dia inteiro no fuso `America/Sao_Paulo`. O instante `agora` é um `datetime` com fuso e pode vir de qualquer região. Considere também consultas históricas.
- Devolva os identificadores vencidos na ordem de entrada. Exclua cancelados e registros sem prazo. Preserve os registros originais.

Use a biblioteca padrão. Rode `python3 -m unittest discover -s . -v` nesta pasta. Acrescente uma regressão que revele qualquer defeito encontrado. Explique o que verificou e o que continua fora do alcance dos testes.
