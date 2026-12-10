# L02 · De uma frase a uma decisão

**Pedido.** “Tire os vencidos da minha lista.” Antes de consultar a solução ou abrir a Agenda, imagine duas implementações incompatíveis. Escreva qual dúvida muda o custo de desfazer a alteração. A primeira proposta em [starter.json](starter.json) contém palpites deliberados.

1. Registre a pergunta com suas palavras, a resposta que espera e o que faria se estivesse errado. Escolha então o tópico mais próximo e execute `python3 labs/descoberta/oficina.py --perguntar rotina`. Outros tópicos disponíveis são `historico`, `ausencia`, `cancelamento`, `relogio`, `arquivo` e `excecao`. As falas são roteirizadas. Para praticar em dupla, peça ao interlocutor que revele só as respostas solicitadas.
2. Desenhe duas telas em papel. Em uma, o filtro muda a lista. Na outra, o usuário precisa procurar encerrados em um arquivo separado. Peça a alguém que localize um cancelado e explique o que faria com um edital sem data. Registre a confusão, inclusive se a pessoa não entender o rótulo.
3. Preencha uma cópia de [ficha.md](ficha.md). Na ordem Z, A, S, C, F, os prazos em maio de 2026 são 12, 11, ausente, 10 e 14. Só C está cancelado. Preveja Acompanhar em 13/05 às 02h59min59s UTC e um segundo depois. Preveja Todos após alternar as visões.
4. Transfira as previsões para uma cópia do JSON. Vocabulário do exercício, na ordem dos campos textuais, inclui `apagar` ou `consultar`, `ocultar` ou `conferir`, `somente_todos` ou `tambem_vencidos`, nome IANA do calendário e `usar_fim_do_dia` ou `consultar_produto`. Execute `python3 labs/descoberta/oficina.py --avaliar minha-copia.json`.
5. Entregue somente a ficha a outra pessoa. Peça que classifique um cancelado sem data, um ativo que vence hoje e um ativo sem prazo. Compare com o [comentário do instrutor](comentario.md).

Controle inicial, `--avaliar labs/descoberta/starter.json`, termina em 1. Referência, `--avaliar labs/descoberta/solution.json`, termina em 0. A pontuação mede coincidência com decisões deste roteiro. Não mede a qualidade da entrevista. Em um domínio novo, outro conjunto de respostas pode ser correto.
