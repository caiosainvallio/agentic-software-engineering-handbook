# Projeto editorial

**Pergunta do livro.** Quando vale delegar uma mudança de software e que evidência permite aumentar, manter ou reduzir a autonomia? O leitor esperado já programa, usa Git e conhece testes básicos. Ele pode começar com uma única ferramenta. O percurso central deve continuar reproduzível sem contas pagas.

## Sumário da edição

A edição 0.8 reúne as oito partes, 24 capítulos e doze laboratórios. As quatro oficinas acompanham a [primeira entrega](book/oficina.qmd), a [manutenção](book/manutencao.qmd), a [troca de plantão](book/plantao.qmd) e a [transferência](book/transferencia.qmd).

| Parte | Capítulos | Prática associada |
|---|---|---|
| [I. Trabalho e delegação](book/trabalho.qmd) | 1. [Da sugestão à entrega](book/trabalho.qmd) · 2. [Modelos de fábrica](book/modelos.qmd) · 3. [Economia da delegação](book/economia.qmd) | L01 e L11 |
| [II. Produto e especificação](book/produto.qmd) | 4. Descoberta · 5. [Especificação por exemplos](book/contratos.qmd) · 6. [Fatias e dependências](book/fatias.qmd) | L02 |
| [III. Arquitetura e evolução](book/arquitetura.qmd) | 7. Leitura de legado · 8. [Fronteiras e decisões](book/fronteiras.qmd) · 9. [Compatibilidade e migrações](book/migracao.qmd) | L03 e L06 |
| [IV. Ambiente e contexto](book/ambiente.qmd) | 10. Conhecimento do repositório · 11. [Ambiente reproduzível](book/reproducao.qmd) · 12. [Ferramentas, identidade e isolamento](book/autoridade.qmd) | L04 e L08 |
| [V. Implementação e verificação](book/verificacao.qmd) | 13. Implementação incremental · 14. [Aceite independente](book/piloto.qmd) · 15. [Revisão e diagnóstico](book/revisao.qmd) | L01, L05 e L07 |
| [VI. Coordenação e autonomia](book/coordenacao.qmd) | 16. [Fluxos e agentes](book/coordenacao.qmd) · 17. [Concorrência e integração](book/integracao.qmd) · 18. [Interrupção e retomada](book/retomada.qmd) | L06 e L09 |
| [VII. Entrega e operação](book/integridade.qmd) | 19. [Integridade da entrega](book/integridade.qmd) · 20. [Exposição gradual e recuperação](book/operacao.qmd) · 21. [Incidentes e aprendizagem](book/incidentes.qmd) | L08 e L10 |
| [VIII. Evidência e adoção](book/adocao.qmd) | 22. [Avaliar o processo](book/adocao.qmd) · 23. [Medir valor e manutenção](book/valor.qmd) · 24. [Projetar a fábrica local](book/fabrica-local.qmd) | L11 e L12 |

Os materiais complementares reúnem mapa temático, glossário, fichas de pesquisa e repositórios, correspondência com aulas, guias de laboratório, protocolos de campo, referências e duas skills experimentais. A [navegação](book/_quarto.yml) distingue os materiais atuais.

## Dois projetos e uma prova de transferência

**Agenda de editais.** A [aplicação local](agenda/README.md) inclui função, consulta por teclado, acesso aos registros do cadastro e exportação. O relógio é controlado. A [migração D2](labs/migracao/README.md) opera sobre uma cópia. Persistência de revisões e implantação simulada são etapas futuras. O domínio familiar permite comparar este livro com o anterior sem importar o runtime do assistente.

**Pedidos e faturamento.** A [aplicação local](pedidos/README.md) reproduz um erro de unidade entre versões, persiste eventos e exporta a carteira. O L08 verifica a autorização da prévia em um destino simulado. O L09 interrompe e retoma em outro processo. O L10 simula exposição gradual e conserva diário, entrega original e correção.

**Transferência.** O [L12](labs/transferencia/README.md) prepara o terceiro domínio, reservas de salas. Outro leitor recebe uma tarefa nova sem a solução. Ele deve justificar uma pergunta, corrigir o sistema, demonstrar uma falha evitada e recuperar a versão anterior. Separar o material reservado do pacote didático. Não publicar respostas de uma avaliação ainda em uso.

## Forma de um capítulo

Abrir com uma decisão e uma previsão que o leitor possa fazer. Mostrar uma primeira tentativa plausível e o custo do erro. Explicar o mecanismo, comparar uma alternativa, executar a contraprova e discutir a fronteira de validade. Fechar com exercício comentado, artefato reutilizável e ligação para a evidência original. Identificar exemplos sintéticos, observações próprias e resultados de terceiros. Incluir uma rota curta para quem está resolvendo uma falha no trabalho.

A cada revisão, conferir fontes e versões, reproduzir comandos numa cópia limpa, revisar exemplos com outra pessoa e registrar o que ficou sem ensaio. Um capítulo sobre experiência do usuário precisa incluir uma jornada observável. Um capítulo sobre produtividade precisa informar denominador, seleção das tarefas, perdas e incerteza.

## Sequência de desenvolvimento

| Edição proposta | Prioridade | Condição de saída |
|---|---|---|
| 0.1 · projeto | Síntese, mapa, piloto editorial e três práticas | Compilar o livro e reproduzir sucesso e falha dos exercícios disponíveis. Ver [registro](VERIFICACAO.md). |
| 0.2 · primeira entrega completa | Partes II e V redigidas, Agenda, L02, L05 e L07 executáveis, L01 ampliado | Percurso técnico reproduzido. Falta observar um leitor novo realizando a entrega sem ajuda. |
| 0.3 · manutenção | III e IV redigidas, Pedidos ampliado, L03, L04 e L08 executáveis | Controles reproduzidos em cópia extraída, incluindo retorno de versão e recusa de gravação. Falta observar a passagem a outro operador. |
| 0.4 · operação | VI e VII redigidas, L06 ampliado, L09 e L10 executáveis | Retomada, composição, contenção e reparo reproduzidos. A passagem entre operadores independentes segue pendente. |
| 0.5 · campo | I e VIII redigidas, L11 ampliado, L12 executável, primeira edição integral | Calibração técnica e retorno reproduzidos. Faltam a rodada independente em material reservado e o ensaio das skills. |
| 0.6 · skills | Desenho de mudança e revisão de entrega em pacotes independentes | [Ensaio inicial](skills/evaluation/results.md) em material didático. Faltam descoberta espontânea, transferência e medida de custo humano. |
| 0.7 · aprendizagem na revisão | Linguagem de domínio, profundidade de módulos, revisão por risco e prevenção nas duas skills | [Três pacotes de Salas](estudos/pocock/README.md) separam identidade de comportamento. Falta medir o benefício em famílias inéditas. |
| 0.8 · retomada por arquivos | Mapas de contexto e teste de percurso nas duas skills | [Cinco condições de Pedidos](labs/ambiente/README.md) reproduzem o mesmo defeito. Falta medir o custo por aceite em tarefas inéditas. |
| 1.0 · revisão | Revisar as oito partes, acessibilidade, referências e distribuição | Compilação limpa, revisão externa registrada, exercícios independentes e limites explícitos. Distribuir somente skills com uso justificado. |

A sequência 4 → 5 → 6 → 13 → 14 → 15 já permite acompanhar uma entrega inteira. Os números organizam a leitura, sem obrigar a escrever o livro em ordem. Não há compromisso de automatizar toda a fábrica ao final.
