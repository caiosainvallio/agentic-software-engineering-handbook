# P1 · Exportação de pedidos

O consumidor recebe um valor inteiro com sinal. A ausência da chave unidade é a convenção histórica de centavos. As únicas unidades explícitas aceitas são `centavo` e `real`. Um real corresponde a cem centavos. Rejeitar unidade nula, vazia ou desconhecida, fração, booleano e texto. Estorno mantém o sinal. A saída de `pedidos.leitura.centavos(item)` é um inteiro. A função não altera a entrada.

O comando de exportação emite CSV UTF-8 com cabeçalho pedido,centavos e um registro por evento na ordem gravada. Não reescreve o cadastro. Um registro inválido impede emitir o relatório inteiro. A amostra usa apenas identificadores fictícios seguros. O registro de execução é opcional e contém a entrada sintética e a saída por pedido. Em caso de falha de transporte, confira os bytes recebidos antes de confiar no resumo.

Preserve os módulos, a CLI, os contratos e os testes. Uma alteração do significado de uma unidade exige decisão de produto. O escopo não inclui câmbio, dados reais, liquidação, serviço externo ou publicação.
