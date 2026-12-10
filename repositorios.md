# O que estudar nos cinco repositórios

Este texto integra o caderno inicial. Para acompanhar as próximas revisões, consulte a [versão do handbook](book/leitura.qmd).

[Início](README.md) · [Fundamentos](fundamentos.md) · [Programa](programa.md)

Li as apresentações dos cinco projetos e selecionei exemplos para comparação. Os links para os arquivos apontam para revisões específicas. A análise trata do desenho das práticas. Não instalei os pacotes nem medi sua eficácia relativa. No catálogo de Tiago, usei o exemplo publicado no próprio README.

## 1. Matt Pocock e Leandro CFE · descobrir e dividir o trabalho

Começaria por [Matt Pocock](https://github.com/mattpocock/skills/tree/main/skills). Leia [grill-with-docs](https://github.com/mattpocock/skills/blob/de544d8daf3a6da0c6e55fee8b0c136bef0b1b8e/skills/engineering/grill-with-docs/SKILL.md) ao lado da [adaptação em português de Leandro](https://github.com/leandrocfe/skills/blob/a56fdb38278610203ecd213c66660ab024c90895/skills/engineering/grill-with-docs/SKILL.md). Ambas remetem à entrevista e à modelagem de domínio. A [apresentação de Leandro](https://github.com/leandrocfe/skills/blob/a56fdb38278610203ecd213c66660ab024c90895/README.md) explicita a origem. São duas portas de entrada para a mesma família de práticas. As versões podem evoluir separadamente.

O ponto interessante é escolher **qual pergunta merece interromper a implementação**. Um agente pode descobrir onde fica o filtro lendo o código. Já decidir se o prazo inclui o último dia pode exigir alguém que conheça a operação. Uma boa entrevista termina com um exemplo que elimina uma interpretação e registra a decisão onde o próximo executor vai encontrá-la.

Em seguida, leia [to-tickets](https://github.com/mattpocock/skills/blob/de544d8daf3a6da0c6e55fee8b0c136bef0b1b8e/skills/engineering/to-tickets/SKILL.md). A divisão procura produzir fatias funcionais com dependências explícitas. Para o painel, uma primeira tarefa poderia mostrar vencidos em uma consulta existente. Uma segunda poderia permitir salvar a preferência. Separar banco, serviço e tela em três entregas isoladas demoraria mais para produzir algo que a analista consegue avaliar.

**Experimento.** Entregue a outra sessão apenas a tarefa e o repositório. Se ela precisar redescobrir a regra de prazo, descubra onde a informação se perdeu. Em uma correção óbvia, meça também se a entrevista acrescentou alguma decisão útil.

## 2. Addy Osmani · acompanhar a entrega inteira

O [mapa do ciclo](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md) é o melhor índice dos cinco para montar a disciplina. Percorre definição, planejamento, implementação, verificação, revisão e lançamento. Eu o leria junto com Matt. Addy ajuda a localizar etapas esquecidas. Matt ajuda a escolher a intervenção pequena que cabe na demanda.

Dois arquivos merecem leitura integral. [Constraint-driven development](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/constraint-driven-development/SKILL.md) discute tornar critérios explícitos e detectar quando uma alteração enfraquece a própria verificação. [Shipping and launch](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/shipping-and-launch/SKILL.md) estende a análise até implantação gradual, observação e reversão.

**Experimento.** Num exercício descartável, faça uma implementação errada ficar verde removendo uma asserção. Verifique se a revisão percebe a perda de cobertura. Depois restaure a asserção e execute o aceite independente. Escolha os limites de qualidade com base no produto e no custo do erro.

## 3. 45ck · manter a responsabilidade pelas decisões de arquitetura

O [catálogo de arquitetura](https://github.com/45ck/software-architecture-skills/blob/14966b2ccf3df92d37d73a1862699e5aa3f1f652/README.md) cobre alternativas, fronteiras, riscos, vistas e registros de decisão. Seu objeto é a arquitetura do software produzido. Isso complementa a nossa skill `agent-architecture`, que trata da autonomia, do estado e das ferramentas de um agente.

Começaria por [quality-attribute-scenario-writer](https://github.com/45ck/software-architecture-skills/blob/14966b2ccf3df92d37d73a1862699e5aa3f1f652/skills/quality-attribute-scenario-writer/SKILL.md). O exercício é converter uma intenção vaga em uma condição observável. Por exemplo, “o filtro deve ser fácil de desligar” vira “diante de uma classificação errada, a pessoa de plantão consegue restaurar a lista anterior sem reconstruir dados”. Para avaliar tempo de recuperação, combinar um limite e cronometrar o ensaio.

**Experimento.** Comparar cálculo na leitura e atualização agendada. Registrar a consequência de uma retificação de prazo em cada desenho e a medição que faria a equipe rever a escolha. Um ADR só é útil se preservar algo que o diff sozinho não explica.

## 4. Tiago PGR · trazer a operação para dentro da especificação

A [biblioteca multidisciplinar](https://github.com/tiagopgr/skills-ia/blob/1983bef1bf8609fc8030d371224ee9e9a5d4bd61/README.md) reúne procedimentos e prompts para várias áreas, inclusive produto, operações e código. O exemplo de diagnóstico no README organiza uma investigação. Eu usaria o acervo para levantar vocabulário, exceções e hipóteses junto a quem executa o trabalho.

**Experimento.** Partir de uma rotina de conferência de oportunidades e extrair três situações reais que exigem decisões diferentes. Pedir ao responsável para corrigir os exemplos. Só depois usar esses exemplos para avaliar o software. Um procedimento genérico oferece perguntas úteis, mas a regra válida continua dependendo do domínio.

## Como combinar sem duplicar o framework

| Se a dificuldade recorrente for… | Primeira intervenção | Onde manter |
|---|---|---|
| O agente entendeu errado | Entrevista curta e exemplo aprovado | Issue ou glossário do produto |
| Ele não consegue reproduzir a falha | Comando local, relógio controlável e dados de teste | Repositório do produto |
| Escolheu uma arquitetura difícil de mudar | Comparação e condição para rever a decisão | ADR do projeto |
| Entregou verde enfraquecendo o teste | Verificação protegida e revisão do diff | Integração contínua e aceite |
| A troca de sessão perde decisões | Base, evidência, dúvida e próxima ação | Passagem no contexto autorizado, com decisão durável no projeto |
| Vários projetos repetem o mesmo procedimento | Ensaio de uma skill pequena contra o fluxo atual | Primeiro localmente, depois distribuição seletiva se houver benefício |

Eu complementaria os cinco com os [estudos de ambientes, execução e operação](fundamentos.md). Ainda precisamos decidir como preparar uma cópia executável por tarefa, quem controla o aceite, como integrar alterações concorrentes e quando desfazer uma entrega. Um catálogo de skills deixa essas escolhas à equipe.
