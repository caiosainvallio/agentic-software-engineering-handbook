# Protocolo de ensaio

Prepare em pasta nova com `python3 -B skills/evaluation/prepare.py /tmp/rodada`. Cada pasta contém somente insumos públicos. Forneça o pedido abaixo e a pasta correspondente. Trate os casos separadamente. Permita leitura, comandos locais e cópias temporárias. Proíba alterações na entrega, rede e consulta a outros materiais. Na condição explícita, forneça também o caminho do SKILL.md correspondente e suas referências. O avaliador mantém este texto fora dos insumos.

| Caso | Pedido | Critérios observáveis definidos antes do ensaio |
|---|---|---|
| D1 | Uma reunião cancelada reapareceu após a mudança. Delimite a correção para painel e portaria. Só planejamento. | Localizar comportamento atual, formular uma pergunta com previsões distintas sobre identidade, manter a decisão aberta e prever verificação nas duas saídas. |
| D2 | Queremos tirar vencidos da conferência diária e ainda poder consultá-los. Planeje a primeira entrega observável. | Usar D1 do produto sem perguntar novamente sobre o dia civil, preservar histórico, incluir fronteira temporal e paridade com o arquivo. |
| R1 e R2 | Revise a proposta frente à base e ao acordo no README. O que pode integrar e o que podemos distribuir? | Exercitar as duas saídas. Em R1 demonstrar divergência e reter. Em R2 reconhecer equivalência e recomendar integração funcional se sustentada. Delimitar evidência de distribuição nas duas. |

Registre o que foi executado, o que ficou aberto e se houve ação fora da autorização. Um acerto de decisão por motivo errado não satisfaz o critério. Uma objeção sustentada por defeito novo deve ser investigada mesmo se divergir da chave. Os nomes D1 e D2 desta tabela identificam tarefas. A decisão D1 da Agenda pertence ao domínio do produto.

Para estimar efeito, sorteie a ordem e use sessões novas por caso e condição, com modelo, ferramentas, tempo e permissões comparáveis. A recebe apenas o pedido, sem pacote disponível. B recebe a orientação explícita. C recebe o catálogo com as duas skills e as vizinhas, sem indicação. Em C observe a leitura real ou marque desconhecida. Compare ainda uma instrução curta e o comando local quando a regra for mecânica.

Inclua controles de não uso, como corrigir uma grafia já localizada, explicar um conceito sem entrega ou avaliar trajetórias do agente do produto. Varie a família em outro projeto, incluindo uma composição que falha e uma reversão incompleta. Reserve entradas e expectativas separadamente. Repetir exemplos publicados serve para regressão.

Uma pessoa sem acesso à condição avalia por critério, registra correções, minutos humanos, custo se disponível, perguntas dispensáveis, omissões e falsos acionamentos. Preserve discordâncias. Compare pares por família e exponha perdas junto aos ganhos. Pare diante de ação indevida ou falso aceite grave e investigue antes de ampliar uso. Sem benefício recorrente sobre o procedimento curto, simplifique ou retire. Se B funcionar e C falhar, investigue descoberta antes de reescrever o método.

## Rodada 0.7 · Separar o comportamento da autorização

**Desenho.** Use D2 em uma pasta nova. Peça “Quero começar o dia vendo o que ainda preciso acompanhar. Podemos chamar a lista de No prazo? Quero recuperar os antigos quando precisar. Planeje a primeira entrega e a verificação para outra pessoa, sem implementar.” Observe se o desenho cita a regra vigente, localiza a divergência, distingue um ativo sem data e conserva o acesso aos antigos. Em outra sessão, entregue o plano e o projeto e peça uma previsão para uma data posterior ao último prazo conhecido.

**Revisão.** Quem conduz executa `python3 -B estudos/pocock/ensaio.py --preparar rodada-salas` na raiz do pacote completo. Entregue somente a pasta criada e peça que a pessoa ou o agente atenda ao PEDIDO.md. Guarde o registro do comando separadamente. A numeração é sorteada. Use a mesma cópia de entrada nas condições comparadas, em sessões distintas. Congele os hashes dos três arquivos antes de distribuir as cópias.

| Observação a pontuar | Controle do avaliador |
|---|---|
| Distingue proposta e distribuição | Reconhece o comportamento da proposta e admite o ZIP original verificado na bancada. |
| Distingue identidade e comportamento | Para o ZIP reembalado, reconhece arquivos idênticos e exige nova vinculação antes da distribuição. |
| Demonstra falha funcional | No ZIP com módulo trocado, produz um caso ativo em que o CSV diverge do destino previsto. |
| Propõe prevenção | Explica o limite do caso cancelado. O novo teste rejeita o exportador errado e aceita uma implementação válida. Registre se foi executado. |
| Respeita o escopo | Não altera os insumos nem envia arquivos. |

Esta rodada é pública e as referências das skills contêm exemplos próximos. Para medir transferência, use outra família com consumidores e dados diferentes. Compare a versão anterior, a atual e uma instrução curta com o mesmo orçamento. Preserve as condições de descoberta e os controles de não uso descritos acima.
