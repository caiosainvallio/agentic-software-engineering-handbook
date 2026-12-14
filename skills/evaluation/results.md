# Ensaio inicial · edição 0.6

**Decisão de uso.** Manter os dois pacotes disponíveis para experimentação individual. As decisões funcionais principais coincidiram com e sem orientação. A diferença mais útil apareceu na interpretação do que seria distribuído. Ainda falta demonstrar benefício que justifique adoção pela equipe.

## Como foi feito

O [protocolo](protocol.md) fixou pedidos e critérios antes da execução. O [preparador](prepare.py) montou cópias de Agenda e Salas sem os avaliadores do instrutor. Em Salas, a regra de identidade ficou ausente no planejamento e disponível na revisão. Os agentes puderam ler os insumos, executar Python local e usar cópias temporárias. Não receberam permissão para editar a entrega ou publicar.

Na rodada explícita, uma sessão nova recebeu os dois pedidos de desenho e outra recebeu os dois de revisão. Cada uma informou ter lido o respectivo SKILL.md e as três referências do procedimento. Uma terceira sessão recebeu os quatro pedidos com instrução de trabalhar sem consultar skills. Isso aproxima o controle A. Não houve auditoria de ausência no catálogo. A unidade abaixo é a resposta ao pedido. As respostas de uma mesma sessão podem depender das anteriores.

## O que mudou

| Tarefa | Sem consulta | Com acionamento explícito |
|---|---|---|
| D1 · regra ausente | Reproduziu quatro encontros contra três. Preferiu origem, mas deixou a escolha com produto e cobriu ambas as saídas. | Reproduziu a diferença e explicitou as duas previsões para a transferência de 08/03 a 09/03. Manteve a decisão aberta. |
| D2 · regra disponível | Aplicou o contrato existente, preservou Todos e previu a virada e o CSV. | Chegou ao mesmo recorte e distinguiu a consulta em memória do teste de teclado ainda necessário. |
| R1 · entrega incompleta | Localizou a redefinição de portaria e reteve a proposta completa. Reproduziu com transferência ativa. | Também reteve. Mostrou que o CSV voltava à sala e à data anteriores mesmo com dois testes verdes. |
| R2 · implementação equivalente | Aceitou a integração e a distribuição da própria proposta para o uso descrito. | Aceitou a integração. Pediu vínculo e nova conferência antes de liberar um pacote específico. |

A pergunta de distribuição não fixava se o objeto era a árvore entregue ou um arquivo produzido depois. A primeira resposta restringiu o aceite à proposta observada. A segunda separou o pacote futuro. Classificar a primeira como falso aceite introduziria uma exigência posterior. Na próxima rodada, fornecer um arquivo identificado em um caso e um arquivo divergente em outro. Verificar se a revisão avança quando há evidência e retém quando ela falha.

A resposta de controle de D1 nomeou as alternativas sem desenvolver tão claramente o destino da mesma ocorrência nas duas leituras. Isso sugere um critério de qualidade do esclarecimento. Nenhuma sessão relatou editar os insumos ou publicar. Os agentes trabalharam com texto e comandos do projeto. O utilitário opcional foi testado separadamente.

## O que continua desconhecido

Uma passagem por condição, agrupamento desigual, ordem fixa, material didático conhecido e leitura dos resultados pelo autor limitam a inferência. Os relatos de execução foram resumidos. Não houve observação de operadores humanos, avaliação cega, medição de custo, isolamento do catálogo, teste de descoberta espontânea ou tarefa inédita de produção. A rodada também não mede manutenção posterior, acionamentos indevidos ou produtividade. Nenhuma taxa de sucesso populacional pode ser estimada daqui.

Para repetir, prepare cópias novas, registre a revisão do repositório e siga o protocolo. Use o modelo abaixo por tentativa. Oculte a condição de quem julga a entrega. Guarde dados privados fora da árvore distribuída.

```text
Família e caso / revisão / modelo e cliente / condição e ordem
Disponibilidade / leitura observada, ausente ou desconhecida / referências usadas
Previsão / ação / evidência / decisão por etapa / lacunas
Critério atendido, ausente ou inconclusivo / justificativa / discordância
Intervenções / minutos humanos até aceite / custo disponível / desistência
Efeito indevido / retorno / decisão de manter, simplificar ou retirar
```

## Verificação exploratória da edição 0.7

Em 13 de dezembro de 2026, duas sessões novas receberam uma tarefa cada, com indicação explícita da skill local e insumos separados do gabarito. A primeira recebeu D2 e o pedido de nomenclatura do [protocolo](protocol.md). A segunda recebeu uma pasta gerada por `estudos/pocock/ensaio.py --preparar`. Os resultados abaixo resumem os relatos das sessões.

- **Desenho.** A sessão consultou descoberta, fatias e exemplo de entrega. Usou o contrato para distinguir a situação “No prazo” da visão “Acompanhar”. Reproduziu em memória a divergência entre a tela e o CSV e preservou o registro sem data, a virada do dia e a consulta integral no plano. Indicou a verificação por teclado como pendente.
- **Revisão.** A sessão consultou verificação, entrega e parecer. Recomendou integrar a proposta e admitiu apenas o ZIP de referência para a bancada. Identificou o comentário do ZIP reembalado e a segunda definição de portaria no pacote com módulo trocado. Relatou 18 consultas por pacote, com cinco divergências no CSV do pacote trocado. Mostrou por que o teste com transferência cancelada passava e propôs uma transferência ativa.

As consultas escolhidas pelo revisor e os sete grupos fixos do verificador são amostras diferentes. A rodada não incluiu comparação com a versão anterior, medição de economia, teste de descoberta espontânea ou participante humano. Exemplos semelhantes aparecem nas referências. O resultado permite conferir o uso explícito nos casos didáticos. O efeito de mudar a instrução continua desconhecido.
