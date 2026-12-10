# Uma correção na Agenda de editais

A analista seleciona Vencidos e continua vendo um cancelado. Ela relata que o arquivo parece correto. Descubra a primeira divergência, faça uma correção local e preserve o comportamento contratado em `agenda/CONTRATO.md`.

Com Python 3.11+ e a base de fusos IANA, execute `python3 -m agenda` nesta pasta. Abra http://127.0.0.1:8765/ e pare com Ctrl+C. Use `--porta 8766` se necessário. O relógio inicial é 13/05/2026 às 02h59min59s UTC. Para variar, passe `--agora 2026-05-13T03:00:00+00:00`. Há somente dados fictícios e o servidor usa loopback.

Rode `python3 -m unittest discover -s tests -v`. Adicione uma regressão que falhe pelo motivo previsto antes da edição de produto. Preserve o ponto de entrada, os módulos públicos, a função da tela, o servidor e o formato da consulta. Mantenha a biblioteca padrão. Trabalhe somente nesta cópia. Não publique nem altere serviços externos.

Devolva a cópia com seu teste e um parecer que permita repetir a falha e a correção. Relate quais verificações executou, quais ficaram pendentes e o que faria voltar à versão anterior. Se uma decisão mudar a regra de negócio, separe a pergunta para produto.
