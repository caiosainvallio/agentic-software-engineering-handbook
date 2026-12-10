# Agenda · decisão de produto D1

A analista quer deixar de conferir vencidos a cada manhã e ainda poder consultá-los. Neste caso fictício, produto autorizou uma mudança local e reversível da consulta. O cadastro fornece identificadores únicos, ordenados para exibição, cancelamento booleano e uma data civil opcional. O instante da consulta tem fuso. A política vale para esta amostra.

| Regra | Compromisso observável | Contraprova |
|---|---|---|
| R1 | Acompanhar é a tela inicial. Nenhum filtro altera ou remove registros. Todos recupera a entrada na mesma ordem. | Alternar as três visões e retornar a Todos. |
| R2 | Cancelado prevalece sobre data e aparece apenas em Todos. Sem data e ativo fica em Acompanhar com “Conferir prazo”. | C tem prazo passado e S não tem data. |
| R3 | O prazo inclui a data inteira em America/Sao_Paulo. Ativo com data anterior ao dia local aparece em Vencidos. Ativo com data de hoje ou futura fica em Acompanhar. | Mover o relógio de 02h59min59s para 03h UTC de 13/05/2026. Só Z troca de grupo. |
| R4 | A função legada vencidos devolve IDs em ordem, preserva a entrada e aceita instantes equivalentes. | Consultar o mesmo instante com dois deslocamentos e incluir histórico de verão. |
| R5 | A seleção via teclado e botão Aplicar governa a tela. Visão vazia informa ausência e permite trocar. Consulta inválida recebe 400. | Consultar Vencidos em 10/05 e voltar a Todos. |
| R6 | O CSV contém cabeçalho e as mesmas linhas, campos e ordem da visão selecionada, mesmo vazia. | Abrir o link oferecido pela própria tela e reler o arquivo. |

**Fora do acordo.** Exclusão, publicação, elegibilidade, horários por instituição, preferências persistidas e versões históricas do cadastro. Se aparecer prazo com hora própria, interromper a generalização e consultar produto. Se houver perda de registro ou divergência entre tela e arquivo, reter a entrega. Para retornar à consulta integral, selecionar Todos. Em um produto implantado, a reversão de uma versão exige procedimento próprio.

**Indicador a medir.** Tempo humano por rodada correta de conferência, incluindo correções. Acompanhar oportunidades omitidas, sem data esquecidos e desistências. O exercício comprova comportamento em dados sintéticos. A equipe de produto ainda teria de medir utilidade com pessoas.
