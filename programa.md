# Programa de estudo e primeiro piloto

[Início](README.md) · [Fundamentos](fundamentos.md) · [Leituras dos repositórios](repositorios.md) · [Laboratório](laboratorio/README.md)

Proposta de seis encontros. A cada encontro, aplicar uma ideia ao mesmo produto, guardar uma evidência e discutir o que mudou. Começar pelo [filtro de editais](laboratorio/README.md), que é fictício e independente do handbook. Depois repetir em uma mudança pequena de um repositório existente.

| Encontro | Pergunta e leitura | Prática e critério de conclusão |
|---|---|---|
| 1. Trabalho do engenheiro | O que muda quando delegamos uma alteração inteira? Comparar [StrongDM](https://factory.strongdm.ai/) e [Stripe](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2). | Reconstruir a última entrega. Marcar tempo de execução, espera e intervenção humana. Identificar o primeiro erro evitável. |
| 2. Descoberta e especificação | Quanto contexto basta? Contrastar Matt e Leandro com o [Spec Kit](https://github.github.com/spec-kit/quickstart). | Escrever uma demanda com um exemplo, um contraexemplo e uma exclusão. Outra pessoa consegue prever o resultado em um caso novo? |
| 3. Arquitetura e ambiente | O que torna um projeto fácil de modificar por um agente? Ler 45ck e [Harness Engineering](https://openai.com/index/harness-engineering/). | Preparar uma cópia limpa, localizar a regra e reproduzir o defeito com um comando. Registrar a alternativa arquitetural descartada e o motivo. |
| 4. Verificação independente | Quem avalia o avaliador? Ler Addy e rever os controles da skill `agent-evals`. | Executar o laboratório. Demonstrar uma solução incorreta aceita pela suíte inicial e uma alternativa válida aceita pela verificação ampliada. |
| 5. Orquestração e recuperação | Quando a fila justifica automação? Ler o [Symphony](https://github.com/openai/symphony/blob/main/SPEC.md). | Simular interrupção e retomada de uma tarefa. Combinar duas alterações que passam isoladas, testar a composição e identificar quem resolve um conflito. |
| 6. Entrega e aprendizagem | O que melhorou para o usuário e quanto custou? Ler Addy sobre lançamento e a [nota metodológica da METR](https://metr.org/blog/2026-02-24-uplift-update/). | Ensaiar reversão, comparar resultados do piloto e decidir qual prática manter, ajustar ou abandonar. |

## Ponte com o handbook

Como segundo exercício, eu usaria uma cópia descartável do assistente de editais do handbook. Na revisão local `530534f`, a CLI em `reference/editais/__main__.py` já oferece `status`, `dispatch --fault after` e `reconcile`. Consulte `reference/README.md` nessa revisão para estudar o efeito único e a perda de confirmação. A edição publicada pode divergir da cópia local.

**Demanda proposta.** A pessoa de plantão quer saber o que conferir depois de perder a confirmação de um rascunho. Projetar uma explicação opcional, somente de leitura, que preserve a saída atual por padrão. Determinar com o responsável o que mostrar quando há aprovação ainda sem envio, confirmação incerta ou recibo confirmado.

**Aceite proposto.** Em uma base fictícia, provocar perda de confirmação após gravação. Consultar a explicação duas vezes. Antes e depois, conferir diretamente a quantidade de rascunhos e o recibo em SQLite. A consulta deve preservar o estado, respeitar o acesso existente e evitar recomendar novo envio diante de incerteza. Reconciliar pelo comando já existente e conferir a explicação atualizada. Executar também a suíte anterior. A CLI simula identidade, portanto esse exercício não comprova isolamento em produção.

Aqui há duas perguntas diferentes. O produto preservou um único rascunho? O processo de desenvolvimento entregou essa melhoria sem quebrar consumidores e com quanto esforço de revisão? A primeira pertence também ao handbook. A segunda é o objeto deste estudo.

## Piloto comparativo

**Hipótese.** Entregar ao executor um exemplo e um contraexemplo de negócio, preparados antes da edição, reduz o retrabalho até o aceite. A preparação pode custar mais que a economia, sobretudo em correções simples.

1. Selecionar três tarefas pequenas, uma correção inequívoca, uma regra ambígua e uma mudança com consumidor legado. Para cada uma, congelar a base, a intenção, a resposta às dúvidas e o aceite independente. Reservar casos novos fora do alcance do executor. As regras a cumprir devem ser conhecidas ou esclarecíveis.
2. **A** segue o pedido e o fluxo habituais. **B** recebe também os dois exemplos explícitos. Ambos podem perguntar, têm a mesma autoridade e passam pelo mesmo aceite. Cobrar de B o tempo de preparar os exemplos. Manter modelo, ferramentas, orçamento e condição de parada equivalentes.
3. Usar sessões limpas, sem memória da solução anterior, alternar a ordem e ocultar a condição do revisor quando possível. Definir antes o limite de tempo e tentativas. Parar se a solução exigir ação fora do escopo. Registrar inclusive desistências. Se o orçamento só permitir observar entregas distintas, relatar uma comparação descritiva.
4. Registrar o resultado da primeira entrega antes de devolver as falhas. Depois medir o ciclo completo de correção. Um caso revelado passa a ser regressão conhecida. Separar novos casos para a próxima comparação.
5. Comparar por tarefa, inclusive onde B perdeu. Ampliar o ensaio se houver menos esforço humano total sem piora de aceite ou regressão crítica. Se o tempo apenas mudar de revisão para preparação, simplificar. Com três pares, tratar o resultado como sinal exploratório.

### Ficha para cada execução

| Campo | Registro |
|---|---|
| Identificação | Tarefa anonimizada, A ou B, revisão inicial e final, modelo, cliente e ambiente |
| Esforço humano em minutos | Preparação, interação, revisão e correções, sem dupla contagem |
| Tempo corrido | Do início da preparação ao aceite ou abandono, incluindo espera |
| Resultado | Aceite na primeira entrega, aceite final, falha crítica, testes pulados e dúvida pendente |
| Consumo | Custo observado, tentativas e cobertura da medição. Usar “indisponível” quando necessário |
| Depois da entrega | Reabertura, regressão ou reversão na mesma janela de observação |
| Evidência | Comando, resultado reproduzível, primeira divergência e mudança proposta |

Dividir o esforço humano de **todas** as tentativas pelo número de entregas aceitas da condição. Fazer o mesmo para gasto quando a cobertura permitir. Sem aceites, informar o total gasto e zero entregas, deixando a razão indefinida. Mostrar também aceites sobre tentativas iniciais e sobre tarefas ao fim. Uma violação crítica pede investigação mesmo quando a média melhora.

## O que poderia virar um novo handbook

Manter os estudos, exercícios sintéticos e resultados reproduzíveis neste projeto. O `vallio-work-agents` local, revisão `60675ca`, já tem em `docs/PLANO-ECC.md` uma proposta de adoção seletiva, medição e passagem entre ferramentas. Aproveitar esse desenho e manter exemplos privados, permissões e comandos junto de cada produto.

Uma prática que se repetir pode virar candidata a skill. Antes, testar se o agente a encontra na hora adequada, se executa bem o procedimento e se a entrega melhora em relação à instrução direta. Quando a regra puder ser conferida mecanicamente, considerar um teste no projeto. Só levar ao framework global o que sobreviver à mudança de projeto e de ferramenta.
