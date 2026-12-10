# O que mudou na engenharia de software

[Início](README.md) · [Repositórios](repositorios.md) · [Laboratório](laboratorio/README.md) · [Programa](programa.md)

## 1. Da assistência à delegação

Com autocompletar, o desenvolvedor costuma decidir a próxima edição e avaliar a sugestão imediatamente. Quando delega uma tarefa inteira, ele pode voltar depois de dezenas de decisões sobre arquivos, modelos de dados, compatibilidade e testes. A oportunidade é trabalhar em outro problema nesse intervalo. O risco é descobrir tarde uma interpretação errada que se propagou por toda a implementação.

Chamaremos de **fábrica** um arranjo repetível em que pessoas definem objetivos e limites, agentes executam parte do desenvolvimento, ferramentas verificam o resultado e a equipe usa o que aconteceu para melhorar a próxima entrega. É uma definição de trabalho. A [StrongDM](https://factory.strongdm.ai/) emprega o termo num sentido mais exigente, com desenvolvimento não interativo e sem revisão humana do código.

Há continuidade com práticas conhecidas. Uma história com exemplos de aceite, um teste de regressão, uma decisão de arquitetura e uma implantação gradual já tinham valor. O que muda é que o próprio executor pode consultar esses artefatos, observar uma falha e tentar de novo sem esperar por outra instrução. Isso torna decisiva a qualidade do sinal que orienta a próxima tentativa.

**Exemplo econômico hipotético.** Uma alteração consome 90 minutos de implementação, 15 de revisão e 15 de correção. O agente reduz a implementação para 15 minutos, mas a revisão sobe para 45 e a correção para 60. A implementação ficou seis vezes mais rápida e a entrega continua levando duas horas em sequência. Se os 15 minutos de execução foram autônomos, o esforço humano ainda pode ter caído. Por isso convém medir relógio e atenção separadamente.

## 2. Cinco ideias que costumam aparecer juntas

| Ideia | Decisão que resolve | Exemplo no filtro de editais |
|---|---|---|
| Desenvolvimento orientado por especificação (*spec-driven development*) | Que comportamento queremos contratar? | Um edital vence quando termina o dia indicado em São Paulo. |
| Engenharia de contexto | Que informação o executor precisa encontrar nesta tarefa? | A definição de prazo, quem consome a função e como rodar o teste. |
| Engenharia do ambiente de execução (*harness engineering*) | Como o agente observa, modifica e verifica o sistema por conta própria? | Relógio controlável, dados fictícios e um comando que reproduz a falha. |
| Orquestração | Quem inicia, interrompe, retoma e integra cada trabalho? | Uma issue por alteração independente, com base identificada e limite de tentativas. |
| Avaliação e entrega contínua | Que evidência autoriza avançar e como detectar regressão depois? | Cenários na virada do dia, comparação com o comportamento anterior e reversão preparada. |

Uma **skill** ensina um procedimento sob demanda. Uma regra de integração executa uma verificação a cada mudança. Uma permissão limita o que a sessão consegue fazer. Colocar “não publique” em uma skill comunica intenção. Retirar a credencial de publicação do ambiente limita o efeito possível.

No `vallio-work-agents`, *harness* também designa o cliente escolhido para a sessão, como Codex, Claude Code ou Pi. Na literatura de engenharia do ambiente, o termo pode incluir ferramentas, testes, restrições e mecanismos de retorno que cercam o agente. É possível manter o mesmo cliente e transformar profundamente esse ambiente.

## 3. Uma mudança de ponta a ponta

Pedido inicial fictício de uma analista que acompanha editais.

> Tire os vencidos da minha lista. Ontem perdi tempo conferindo oportunidades encerradas.

**Descoberta.** Apagar registros, ocultá-los na lista padrão e oferecer um filtro são soluções diferentes. Perguntar se a analista precisa consultar o histórico muda a decisão técnica. Suponha que sim. Escolhemos oferecer uma consulta de vencidos e preservar o histórico. Ainda precisamos validar depois se isso reduz o tempo de conferência.

**Especificação.** Para a primeira entrega, o prazo é uma data civil de São Paulo, inclusiva. Sem data, o item fica fora da lista de vencidos. Cancelados ficam de fora. Às 00h30 UTC de 13 de maio de 2026 ainda é dia 12 em São Paulo. Um edital com prazo dia 12 continua aberto. Essa frase já permite rejeitar uma implementação plausível. O relógio chega como argumento para que o teste seja reproduzível.

**Arquitetura.** Uma opção é calcular a situação na leitura. Outra é gravá-la diariamente com um processo agendado. A primeira evita estados desatualizados e simplifica a reversão. A segunda pode baratear consultas volumosas, mas exige recuperação de execuções perdidas e tratamento de retificações. Para uma lista pequena, calcular na leitura. Reabrir a decisão se medições mostrarem que a consulta excede o orçamento de latência do produto. Isso cabe em um registro curto de decisão arquitetural (ADR).

**Implementação.** Entregar uma primeira fatia que recebe registros e um instante e devolve os identificadores corretos. Fazer um exemplo falhar, corrigir e conferir os consumidores existentes. Se houver interface, conectar o filtro e verificar a jornada da analista. O laboratório termina na função. Uma função correta sozinha ainda deixa em aberto a utilidade da tela.

**Revisão.** O autor pode explorar livremente os testes de desenvolvimento. O responsável pelo aceite prepara também casos independentes, incluindo a meia-noite local. Conferir o diff contra a base, os testes removidos ou pulados e os efeitos fora do escopo. Um segundo modelo com o mesmo pressuposto errado pode concordar com o primeiro. Um horário calculado de forma independente fornece outra evidência.

**Entrega.** Em um produto real, oferecer primeiro o filtro a um grupo pequeno. Comparar os itens que mudaram de classificação com exemplos conferidos pela equipe, especialmente na virada do dia. Se um edital ainda aberto sumir, desativar o filtro e preservar os registros. A responsável pelo produto verifica se o tempo de conferência caiu. O responsável pela operação acompanha erros e pode reverter. Essas etapas são propostas para o exemplo.

**Aprendizado.** Se a regressão escapou porque faltava o caso de meia-noite, adicionar o teste. Se os projetos usam sentidos diferentes para “vencido”, registrar a definição junto ao produto. Se várias equipes repetem a mesma investigação, experimentar uma skill. Cada intervenção atua numa causa distinta.

## 4. Quatro modelos para comparar

| Referência | O que vale observar | Pergunta para trazer ao projeto |
|---|---|---|
| [GitHub Spec Kit](https://github.github.com/spec-kit/quickstart) | Separa especificação, plano técnico, tarefas e implementação. | Quanto precisamos escrever para que uma segunda sessão preserve a decisão? |
| [OpenAI, Harness Engineering](https://openai.com/index/harness-engineering/) | A equipe tornou a aplicação executável por cópia de trabalho, expôs sinais de execução e tornou regras arquiteturais verificáveis. | Um agente recém-chegado consegue observar o defeito e verificar a correção? |
| [Stripe, Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2) | Alterna etapas programadas com trechos em que o agente decide como implementar ou corrigir. | Por que pedir ao modelo que decida se deve rodar uma checagem obrigatória? |
| [StrongDM, Software Factory](https://factory.strongdm.ai/) | Leva a autonomia mais longe. Usa cenários de usuário separados da implementação e simula serviços externos para exercitar trajetórias. | Se ninguém lesse o código, quais falhas ainda seriam detectadas? Quanto custaria cobrir o restante? |

Para estudar a passagem de uma tarefa para uma fila, leia também a [especificação do Symphony](https://github.com/openai/symphony/blob/main/SPEC.md). Ela trata de acompanhar issues, isolar diretórios, limitar concorrência e recuperar trabalho. Vale desenhar o que acontece se duas mudanças passam separadamente e falham juntas. O teste decisivo roda sobre a combinação que será entregue.

Os relatos das empresas mostram mecanismos possíveis em ambientes específicos. O Spec Kit e o Symphony descrevem formas de organizar o trabalho. Nenhuma dessas fontes estabelece qual arranjo melhora a produtividade local. A [METR explica por que revisou seu experimento](https://metr.org/blog/2026-02-24-uplift-update/), inclusive pela seleção de quem aceita trabalhar sem IA e pela dificuldade de medir tempo com tarefas simultâneas.

## 5. Autonomia é uma decisão por atividade

Um agente pode investigar sozinho por uma hora e ainda precisar de uma pessoa para decidir o significado de “vencido”. Pode abrir uma proposta de alteração sem autoridade para integrar ou publicar. A equipe pode automatizar uma atualização reversível com testes fortes e manter revisão especializada numa migração de dados.

| Situação | Delegação inicial razoável | Quando interromper |
|---|---|---|
| Regressão reproduzível, local e reversível | Reproduzir, corrigir e apresentar evidência | O teste contradiz o contrato ou a correção exige ampliar o escopo. |
| Regra de negócio ambígua | Investigar o código e apresentar exemplos que separam interpretações | A escolha altera quem vê um resultado ou quem recebe um efeito. |
| Mudança transversal de arquitetura | Mapear consumidores, comparar opções e testar uma fatia | Há quebra de compatibilidade sem plano de migração. |
| Efeito externo ou difícil de desfazer | Preparar simulação, revisão e recuperação | Falta autoridade, a confirmação é incerta ou a reversão não foi demonstrada. |

Para uma tarefa curta, uma sessão pode resolver tudo. A fila autônoma começa a fazer sentido quando há demanda recorrente, critérios verificáveis, isolamento e capacidade de integrar o volume produzido. Se a fila de revisão já cresce, abrir mais sessões pode aumentar o tempo de entrega.

**Pergunta de estudo.** Escolha a última alteração que você precisou corrigir pessoalmente. Qual foi a primeira decisão errada? Que informação, ferramenta ou teste teria permitido ao agente percebê-la antes de chamar você? Essa resposta é um bom ponto de partida para o [piloto](programa.md).
