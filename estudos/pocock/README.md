# O que a próxima entrega aprende com a revisão de hoje?

**Estudo editorial de 13 de dezembro de 2026** · Handbook 0.6, revisão `a4fef4a` · [NetworkChuck e Matt Pocock, How to Actually Code with AI](https://www.youtube.com/watch?v=mU8WKII1gpk). A análise da conversa usa as legendas em inglês do vídeo. O estudo partiu da edição 0.6. A edição 0.7 incorporou os quatro pontos abaixo ao livro, às duas skills e ao [ensaio de calibração](ensaio.py). As sugestões em inglês registram o desenho inicial. Os procedimentos vigentes estão nos pacotes.

**Recomendação.** Manter as duas skills. Experimentar uma mudança pequena na revisão e ligar os capítulos 15 e 24 por um exercício. Diante de um defeito que escapou aos testes, o revisor deve conseguir apontar qual verificação o teria descoberto antes e qual solução correta essa verificação precisa aceitar. O exemplo de Salas, abaixo, permite experimentar a ideia hoje.

> **Para quem vai fazer o L12 sem pistas** · A seção do ensaio revela parte da solução. Faça o desafio antes de prosseguir até ela.

## A conversa, pelo problema que Chuck tenta resolver

Chuck já consegue construir aplicações com IA. O que o incomoda é ver o agente tomar decisões que ele nem percebeu que estava delegando. Pocock mostra como trata isso num produto que usa todos os dias, seu editor de cursos. A palavra que repete é *care*. Na prática, significa assumir responsabilidade pelo que o produto vai se tornar e pelas condições em que outra pessoa vai alterá-lo.

| Trecho | O que acontece | O que vale levar para a equipe |
|---|---|---|
| [05:03 · Programação tática e estratégica](https://youtu.be/mU8WKII1gpk?t=303) | Resolver a tarefa de hoje é fácil de observar. O custo de uma escolha ruim de arquitetura pode aparecer meses depois. | Na revisão, pedir um exemplo de mudança futura que ficou mais fácil ou mais difícil. Medir isso quando outra pessoa assumir. |
| [12:35 · Teleprompter](https://youtu.be/mU8WKII1gpk?t=755) | Pocock pede ajuda para limpar uma tela confusa. O agente pesquisa o projeto e pergunta, entre outras coisas, se o roteiro ainda deve rolar automaticamente. Aos [20:00](https://youtu.be/mU8WKII1gpk?t=1200), ele distingue o glossário das razões históricas guardadas em decisões de arquitetura. | Investigar o que o código responde. Perguntar sobre a escolha que altera o comportamento. Registrar o termo quando surgir a dúvida e guardar o motivo de decisões caras de desfazer. |
| [25:18 · Contexto](https://youtu.be/mU8WKII1gpk?t=1518) e [34:35 · Execução](https://youtu.be/mU8WKII1gpk?t=2075) | Uma tarefa pequena pode seguir direto da conversa para a implementação. Para trabalho maior, Pocock guarda uma especificação, divide em tarefas e usa sessões e cópias de trabalho separadas. | A prova de que a passagem funcionou é outra sessão conseguir prever um caso novo com a especificação e o projeto. Testar também a combinação das mudanças. |
| [37:00 · Revisão](https://youtu.be/mU8WKII1gpk?t=2220) e [40:00 · Risco](https://youtu.be/mU8WKII1gpk?t=2400) | Ele separa o atendimento ao pedido do respeito aos padrões do projeto. A revisão humana considera quem seria atingido e o que restaria depois de reverter. Aos [42:00](https://youtu.be/mU8WKII1gpk?t=2520), pergunta como evitar repetir o mesmo comentário. | Um envio já recebido sobrevive à reversão do código. Distinguir integração, distribuição e uso efetivo. Transformar uma falha repetível em teste quando possível. |
| [44:52 · Confiança](https://youtu.be/mU8WKII1gpk?t=2692) e [55:00 · Testes](https://youtu.be/mU8WKII1gpk?t=3300) | Tipos, análise estática, testes rápidos e percursos reais dão retorno ao agente. Um módulo profundo esconde uma decisão complexa atrás de uma interface simples. [No relatório do editor](https://youtu.be/mU8WKII1gpk?t=4020), aparece lógica repetida em duas operações de curso. | Verificar se uma mudança interna preserva os testes da interface. Antes de unificar código parecido, descobrir se as duas regras devem evoluir juntas. |
| [1:08:15 · Aprender](https://youtu.be/mU8WKII1gpk?t=4095) e [1:14:11 · Operar](https://youtu.be/mU8WKII1gpk?t=4451) | A pergunta sobre qual linguagem estudar dá lugar a como entender uma decisão de projeto. Pocock usa um relatório real como material de aula. Ao falar de hospedagem e entrega, prefere rotinas de integração e implantação já automatizadas. | Pedir ao aprendiz que preveja uma consequência e a demonstre. Deixar tarefas mecânicas com comandos que a equipe consegue repetir. |
| [1:21:00 · Avaliar skills](https://youtu.be/mU8WKII1gpk?t=4860) e [1:26:38 · Código aberto](https://youtu.be/mU8WKII1gpk?t=5198) | Pocock recebe muitos relatos de usuários e tenta reproduzi-los em projetos pequenos. Com o aumento de contribuições de baixa qualidade, valoriza relatos precisos e reproduzíveis. | Usar relatos para selecionar casos. Guardar exemplos independentes para conferir se a correção funciona fora da ocorrência original. |
| [1:34:41 · Formação](https://youtu.be/mU8WKII1gpk?t=5681) e [1:44:39 · Fábricas](https://youtu.be/mU8WKII1gpk?t=6279) | Para quem começa, sugere demonstrar cuidado num produto utilizável. Ao automatizar etapas antes manuais, insiste em conservar formas de interromper o processo. | Mostrar uma entrega, uma falha descoberta e a mudança posterior. Antes de retirar uma intervenção humana, explicar quem detecta e contém o erro que ela evitava. |
| [1:49:00 · Editores](https://youtu.be/mU8WKII1gpk?t=6540) e [1:53:00 · Ensino](https://youtu.be/mU8WKII1gpk?t=6780) | Os dois comparam como produzem vídeos. Pocock extrai dúvidas da audiência, organiza objetivos de aula em cartões físicos e depois ensaia roteiros com agentes. [No fim](https://youtu.be/mU8WKII1gpk?t=7080), discutem por que é difícil verificar a qualidade de um curso. | Para o handbook, registrar onde o leitor errou uma previsão e observar se consegue aplicar a ideia em outro domínio. Um livro que compila ainda pode ensinar mal. |

## Onde as fontes externas mudam a interpretação

**Arquitetura.** A [distinção de John Ousterhout](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=working) é anterior aos agentes. A afirmação sobre as limitações estratégicas dos modelos é a interpretação de Pocock. Na [documentação da skill de arquitetura](https://www.aihero.dev/skills-improve-codebase-architecture) e no [exemplo de testes do Google](https://testing.googleblog.com/2015/01/testing-on-toilet-prefer-testing-public.html), a vantagem prática é preservar testes quando a implementação muda. Um algoritmo interno complexo ainda pode merecer testes próprios.

**Vocabulário.** A [entrevista com documentação](https://www.aihero.dev/skills-grill-with-docs) produz termos e decisões à medida que surgem. Martin Fowler explica tanto a [linguagem comum](https://martinfowler.com/bliki/UbiquitousLanguage.html) quanto os [limites de cada contexto](https://martinfowler.com/bliki/BoundedContext.html). Logo, um alias entre sistemas pode ser legítimo. Antes de renomear tudo, procurar uma entrada em que duas interpretações produzam efeitos diferentes.

**Contexto.** Pocock menciona 150 mil tokens como sinal pessoal de desconforto e relativiza o número na sequência. [Liu et al.](https://aclanthology.org/2024.tacl-1.9/) observaram sensibilidade à posição da informação. [LongPiBench](https://aclanthology.org/2025.findings-acl.28/) encontrou variação também com a distância entre informações relevantes. Essas tarefas diferem da manutenção deste repositório. O [L04](../../book/ambiente.qmd) oferece uma comparação local mais útil que fixar um limite universal.

**Revisão e autonomia.** As páginas de [revisão](https://www.aihero.dev/skills-code-review), [risco do PR](https://www.aihero.dev/skills-pr) e [retrospectiva](https://www.aihero.dev/skills-retro) detalham três decisões diferentes. A própria orientação de PR recomenda contestar a avaliação de risco do autor. Pocock contextualiza a revisão por amostragem no seu software pessoal. Aqui, o alcance e a reversibilidade orientam onde aprofundar a revisão. As permissões continuam a cargo do projeto.

**Avaliação.** A [Anthropic](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) descreve como transformar falhas em avaliações e combinar verificações com julgamento. O [SkillsBench v4](https://arxiv.org/abs/2602.12670v4) encontrou ganhos médios com skills selecionadas em tarefas controladas. O [ensaio local](../../skills/evaluation/results.md) chegou às mesmas decisões funcionais principais com e sem orientação. O ganho a investigar aqui é específico, na distinção entre a proposta revisada e o pacote distribuído.

## Prioridades para a edição 0.7

A [leitura dos cinco repositórios](../../book/leitura.qmd) já cobre a entrevista e a divisão em fatias de Pocock. Os [capítulos 16](../../book/coordenacao.qmd) e [17](../../book/integracao.qmd) já exigem uma justificativa para dividir o trabalho e uma prova da composição. Manteria essas escolhas. A oportunidade é fazer o resultado de uma revisão reaparecer no trabalho seguinte.

| Prioridade | Onde já existe uma base | Mudança proposta e critério de êxito |
|---|---|---|
| 1 · Prevenir a repetição | [Cap. 15](../../book/revisao.qmd), [ficha L07](../../labs/revisao/parecer.md) e [cap. 24](../../book/fabrica-local.qmd) | Acrescentar à ficha uma pergunta opcional. “Que verificação teria barrado esta falha antes do parecer e qual proposta correta ela ainda aceita?” Em L07, o caso histórico deve distinguir A de B. O teste de ordem deve distinguir C de B. Retomar a escolha no capítulo 24. |
| 2 · Calibrar a revisão | [Cap. 19](../../book/integridade.qmd) e [guia das skills](../../book/habilidades.qmd) | Depois do L12, apresentar os três pacotes abaixo sem revelar a montagem. Pedir parecer separado para a função, o ZIP e a exposição. O leitor precisa reconhecer tanto uma troca inofensiva para o comportamento quanto um defeito real. |
| 3 · Testar o vocabulário | [Cap. 4](../../book/produto.qmd) e [cap. 10](../../book/ambiente.qmd) | Pedir a outro leitor que encontre “Acompanhar” no [contrato da Agenda](../../agenda/CONTRATO.md), preveja o destino de um registro ativo sem data e confira tela e CSV. Ele precisa explicar por que “No prazo” excluiria esse registro. Manter a definição na fonte vigente. |
| 4 · Ensinar profundidade de módulo | [Cap. 8](../../book/fronteiras.qmd) e [ADR de Pedidos](../../pedidos/ADR-001.md) | No exemplo de `centavos(item)`, mudar a representação interna mantendo a interface. Verificar quais testes precisaram mudar e qual consumidor ainda interpreta unidades sozinho. Se o relatório tiver de conhecer a versão, a decisão continua exposta. |

### Como experimentar nas duas skills

**Primeiro, [software-delivery-review](../../skills/software-delivery-review/SKILL.md).** A skill já trata do risco, dos efeitos e da identidade do pacote. Testaria o trecho a seguir em [report.md](../../skills/software-delivery-review/references/report.md), só quando houver falha relevante ou recorrente. Manteria o parecer curto como padrão.

> When a material defect escaped an existing check, explain why it passed. Propose one change at the earliest point that can reliably catch it. Name a valid alternative that must still pass. Distinguish a violated project rule from a reviewer preference. Keep prevention separate from the current release decision.

**Depois, [software-change-design](../../skills/software-change-design/SKILL.md).** A [descoberta](../../skills/software-change-design/references/discovery.md) já pede um exemplo que separe interpretações. Testaria uma adição curta para assegurar que o vocabulário sobreviva à passagem de trabalho.

> When a term changes what a consumer sees, trace it from the user's wording to the governing rule and the output. Give one example that a near-synonym would misclassify. Reuse the project's existing definition or flag the unresolved choice. Keep local aliases when their meanings differ.

As duas propostas preservam o escopo do pedido. Uma revisão pode recomendar um teste. A edição do projeto depende da tarefa autorizada. Dispenso uma terceira skill de retrospectiva enquanto o procedimento couber no parecer e o teste puder morar no produto.

## Ensaio local · O que passou foi o que chegou à portaria?

No [ensaio inicial de R2](../../skills/evaluation/results.md), a pergunta sobre distribuição permitia duas leituras. Um parecer tratou da proposta disponível. Outro pediu o arquivo que seria distribuído. O estudo abaixo concretiza essa diferença com o [preparador existente](../../skills/evaluation/prepare.py) e o [verificador de Salas](../../labs/transferencia/check.py).

Rode na raiz do repositório com Python 3.11 ou posterior. O [script](ensaio.py) cria e extrai apenas ZIPs didáticos de confiança em uma pasta temporária. Em cada cópia executa os dois testes da proposta, sete grupos do laboratório e um exemplo reduzido em separado.

```sh
python3 -B estudos/pocock/ensaio.py
```

| Pacote | Mesmo ZIP de referência? | Mesmos arquivos extraídos? | Testes próprios | Grupos independentes |
|---|---|---|---|---|
| Original de R2 | Sim | Sim | 2/2 | 7/7 |
| R2 com um comentário no ZIP | Não | Sim | 2/2 | 7/7 |
| R2 com `agenda_salas.py` de R1 | Não | Não | 2/2 | 4/7 |

**Por que passou?** A [regressão da proposta](../../labs/transferencia/regressao.py) usa um encontro que mudou de dia e foi cancelado. Ele some das duas saídas. Mesmo um exportador que ignora o novo local pode acertar a ausência. Para verificar o destino, é preciso que o encontro continue ativo.

**Exemplo reduzido.** Uma única reunião da série A sai de 8 de março de 2027, sala Azul, para 9 de março, sala Verde. Nenhum cancelamento. Nas duas saídas a origem deve continuar em 8 de março. No pacote trocado, o painel mostra 9 de março na Verde e o CSV manda a portaria para 8 de março na Azul. Os dois controles entregam o resultado certo. Basta manter esse caso na suíte da aplicação, conferindo cada saída contra os valores esperados. A concordância entre as saídas, sozinha, permitiria que ambas errassem.

**Parecer.** R2 conserva a evidência de integração na amostra. O ZIP original corresponde ao objeto testado. O reembalado preserva os arquivos e o comportamento observado. Se a aprovação identificar bytes exatos, ele exige nova vinculação antes de distribuir. O trocado deve ser retido por erro funcional demonstrado. Nenhum dos resultados autoriza publicação.

**Limite.** A execução testa o poder de distinção do exemplo com propostas sintéticas conhecidas. Não mede o efeito das instruções sobre um agente, produtividade ou transferência para outra equipe.

## Como decidir se vale manter

Estender o [protocolo existente](../../skills/evaluation/protocol.md) com um pedido que identifique a proposta, o pacote, a política de distribuição e o destino simulado. Quem julga fica com o gabarito. Para o participante, preparar apenas os insumos e ocultar os nomes que revelam a condição. Os três exemplos públicos servem para calibrar. Reservar outra família, com defeito diferente, para testar transferência.

1. Comparar a skill atual, a mesma skill com a alteração proposta e uma instrução curta. Usar sessões novas, alternar a ordem e manter modelo, tempo, ferramentas e autoridade comparáveis. Testar cada skill separadamente.
2. Na revisão, contar falsos aceites, falsas recusas, decisões pendentes e minutos humanos. Conferir se a prevenção proposta detecta o defeito e preserva a alternativa válida. No desenho, verificar se outro leitor classifica um caso novo sem reabrir uma regra já decidida.
3. Manter a alteração apenas se houver benefício recorrente em outra família sem perda de segurança ou custo desproporcional. Se o teste local resolver o problema sozinho, manter o teste. Se a instrução curta empatar, preferir a versão curta.
