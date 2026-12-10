# Projeto editorial

**Pergunta do livro.** Quando vale delegar uma mudança de software e que evidência permite aumentar, manter ou reduzir a autonomia? O leitor esperado já programa, usa Git e conhece testes básicos. Ele pode começar com uma única ferramenta. O percurso central deve continuar reproduzível sem contas pagas.

## Sumário proposto

Cada parte tem uma página de projeto com as três sinopses, uma decisão aplicada, leituras e critérios de conclusão. A edição final deverá separar os capítulos em páginas completas. O [capítulo 14](book/piloto.qmd) é a amostra de redação.

| Parte | Capítulos | Prática associada |
|---|---|---|
| [I. Trabalho e delegação](book/trabalho.qmd) | 1. Da sugestão à entrega · 2. Modelos de fábrica · 3. Economia da delegação | L01 e L11 |
| [II. Produto e especificação](book/produto.qmd) | 4. Descoberta · 5. Contratos por exemplos · 6. Fatias e dependências | L02 |
| [III. Arquitetura e evolução](book/arquitetura.qmd) | 7. Leitura de legado · 8. Fronteiras e decisões · 9. Compatibilidade e migrações | L03 e L06 |
| [IV. Ambiente e contexto](book/ambiente.qmd) | 10. Conhecimento do repositório · 11. Ambiente reproduzível · 12. Ferramentas, identidade e isolamento | L04 e L08 |
| [V. Implementação e verificação](book/verificacao.qmd) | 13. Implementação incremental · 14. Aceite independente · 15. Revisão e diagnóstico | L01, L05 e L07 |
| [VI. Coordenação e autonomia](book/coordenacao.qmd) | 16. Fluxos e agentes · 17. Concorrência e integração · 18. Interrupção e retomada | L06 e L09 |
| [VII. Entrega e operação](book/operacao.qmd) | 19. Integridade da entrega · 20. Exposição gradual e recuperação · 21. Incidentes e aprendizagem | L08 e L10 |
| [VIII. Evidência e adoção](book/adocao.qmd) | 22. Avaliar o processo · 23. Medir valor e manutenção · 24. Projetar a fábrica local | L11 e L12 |

Apêndices vivos reunirão mapa temático, glossário, fichas de pesquisa e repositórios, correspondência com aulas, guias de laboratório, protocolos de campo, referências e versões das skills. A [navegação](book/_quarto.yml) distingue os materiais atuais.

## Dois projetos e uma prova de transferência

**Agenda de editais.** Evoluir o filtro existente até uma aplicação pequena com consulta, histórico e exportação. O mesmo caso acompanha descoberta, teste, alteração compatível e observação. A primeira entrega é uma função. Interface, persistência e implantação simulada são etapas futuras. O domínio familiar permite comparar este livro com o anterior sem importar o runtime do assistente.

**Pedidos e faturamento.** Estudar manutenção em um sistema existente que tem consumidores em versões diferentes. O núcleo inicial reproduz um erro de unidade na integração. Evoluir para fila local, diário de execução e implantação gradual simulada. Uma alteração deve continuar verificável depois da interrupção de quem a iniciou.

**Transferência.** Em um terceiro domínio, reservas de salas, outro leitor recebe uma tarefa nova sem a solução. Ele deve justificar uma pergunta, corrigir o sistema, demonstrar uma falha evitada e recuperar a versão anterior. Separar o material reservado do pacote didático. Não publicar respostas de uma avaliação ainda em uso.

## Forma de um capítulo

Abrir com uma decisão e uma previsão que o leitor possa fazer. Mostrar uma primeira tentativa plausível e o custo do erro. Explicar o mecanismo, comparar uma alternativa, executar a contraprova e discutir a fronteira de validade. Fechar com exercício comentado, artefato reutilizável e ligação para a evidência original. Identificar exemplos sintéticos, observações próprias e resultados de terceiros. Incluir uma rota curta para quem está resolvendo uma falha no trabalho.

A cada revisão, conferir fontes e versões, reproduzir comandos numa cópia limpa, revisar exemplos com outra pessoa e registrar o que ficou sem ensaio. Um capítulo sobre experiência do usuário precisa incluir uma jornada observável. Um capítulo sobre produtividade precisa informar denominador, seleção das tarefas, perdas e incerteza.

## Sequência de desenvolvimento

| Edição proposta | Prioridade | Condição de saída |
|---|---|---|
| 0.1 · projeto | Síntese, mapa, piloto editorial e três práticas | Compilar o livro e reproduzir sucesso e falha dos exercícios disponíveis. Ver [registro](VERIFICACAO.md). |
| 0.2 · primeira entrega completa | Redigir II e V, completar Agenda e L02, L05 e L07 | Um leitor novo sai de uma demanda ambígua e demonstra a correção por uma interface pública. |
| 0.3 · manutenção | Redigir III e IV, ampliar Pedidos e concluir L03, L04 e L08 | Reproduzir em cópia limpa, migrar um consumidor antigo e bloquear um efeito indevido. |
| 0.4 · operação | Redigir VI e VII, concluir L09 e L10 | Retomar em outro processo, integrar alterações concorrentes e reverter uma falha observável. |
| 0.5 · campo | Consolidar I e VIII, executar L12 e experimentar as skills | Outro operador reproduz o percurso. Publicar ganhos, perdas e resultados inconclusivos por condição. |
| 1.0 · revisão | Revisar as oito partes, acessibilidade, referências e distribuição | Compilação limpa, revisão externa registrada, exercícios independentes e limites explícitos. Distribuir somente skills com uso justificado. |

Começar pela sequência 4 → 5 → 6 → 13 → 14 → 15 dá ao leitor uma entrega inteira cedo. Os números organizam a leitura, sem obrigar a escrever o livro em ordem. Não há compromisso de automatizar toda a fábrica ao final.
