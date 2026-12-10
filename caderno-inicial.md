# Engenharia de software com agentes

**Caderno de estudos 01 · O que faz de um processo de desenvolvimento uma fábrica de software agêntica?**

10 de dezembro de 2026 · Estudo inicial, com um laboratório em Python.

Imagine pedir ao Codex que corrija o filtro de editais vencidos. Ele encontra a função, escreve testes, faz a alteração e entrega tudo verde. Na manhã seguinte, alguém percebe que um edital ainda aberto desapareceu do painel. O código comparava dias em UTC. A equipe encerrava o expediente pelo horário de Brasília.

Onde falhou o desenvolvimento? Talvez ninguém tenha definido o que significa “hoje”. Talvez a regra estivesse num chat antigo. Talvez o agente tenha escrito o teste com a mesma interpretação errada usada no código. **Cada diagnóstico pede uma intervenção diferente.** Entender como distinguir essas falhas e evitar que se repitam é a proposta desta linha de estudo.

O exemplo é fictício. [Dá para reproduzir o falso sucesso em menos de um minuto](laboratorio/README.md).

## A terceira linha de trabalho

| Trabalho | Pergunta central | O que se consegue verificar |
|---|---|---|
| `vallio-work-agents` | Em que ambiente e com qual contexto o agente trabalha? | A sessão abre no projeto, perfil e ferramenta esperados, com isolamento entre empresas. |
| [Agent Engineering Handbook](https://caiosainvallio.github.io/agent-engineering-handbook/) | Como projetar, avaliar e operar um sistema que toma decisões com um modelo? | O agente do produto age dentro da autoridade recebida e produz o efeito esperado. |
| **Engenharia de software com agentes** | Como uma equipe transforma uma necessidade em uma mudança confiável, usando agentes ao longo da entrega? | A mudança resolve o problema, preserva os contratos existentes e pode ser operada e revertida. |

Um produto inteiramente determinístico serve para estudar a terceira pergunta. Se o produto também usar IA, precisaremos de duas avaliações. Uma mede o comportamento do produto. A outra mede a qualidade e o custo do processo que o modificou.

## Por onde começar

1. [O que mudou na engenharia de software](fundamentos.md) acompanha uma alteração da descoberta à operação e compara os modelos da OpenAI, Stripe e StrongDM.
2. [Leitura crítica dos cinco repositórios](repositorios.md) indica os arquivos mais úteis e onde as abordagens se sobrepõem.
3. [Laboratório de aceite](laboratorio/README.md) mostra duas implementações que passam nos mesmos testes locais e divergem no uso real simulado.
4. [Programa de estudo e primeiro piloto](programa.md) propõe seis encontros, um projeto de continuidade e uma forma de medir se vale mudar o fluxo atual.

## Hipótese de partida

Quando produzir uma implementação fica barato, o tempo pode passar a se concentrar em esclarecer a demanda, preparar o ambiente, esperar a integração e descobrir se o resultado está correto. Isso varia por projeto. Uma equipe com testes lentos e outra que refaz funcionalidades por ambiguidade têm problemas diferentes.

Eu usaria **engenharia de software com agentes** como nome do campo e **fábrica de software agêntica** como um dos modelos de organização a investigar. Assim conseguimos estudar tanto o trabalho interativo de uma pessoa com um agente quanto a execução autônoma de uma fila de demandas.

O primeiro investimento que eu testaria é a capacidade de verificar uma entrega fora da conversa que a produziu. O plano de adoção seletiva do ECC já propõe medir esforço, retomada e consumo. Aqui acrescentamos a pergunta de produto que dá sentido a essas medições. **Quem consegue demonstrar que a mudança merece entrar na próxima versão?**
