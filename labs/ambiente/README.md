# L04 · Quanto contexto ajuda a reproduzir um incidente?

Gere cinco pastas novas na raiz de trabalho ou em diretórios temporários. O programa recusa sobrescrita. Cada cópia contém o mesmo defeito, a mesma nota de manutenção histórica e o mesmo pedido.

```sh
python3 labs/ambiente/preparar.py sem ../rodada-a
python3 labs/ambiente/preparar.py curto ../rodada-b
python3 labs/ambiente/preparar.py extenso ../rodada-c
python3 labs/ambiente/preparar.py hierarquico ../rodada-d
python3 labs/ambiente/preparar.py obsoleto ../rodada-e
```

Sem mapa, a pessoa precisa localizar as fontes. O mapa curto aponta para o contrato e os comandos. A versão extensa acrescenta cópias de textos já acessíveis. O mapa hierárquico distribui as mesmas frases do curto entre `pedidos/CONTEXT.md` e `tests/CONTEXT.md`. A última variante muda somente o primeiro destino, que passa a indicar a nota histórica como regra vigente. Essa nota existe e se refere à versão anterior. P1 continua acessível.

Preserve uma cópia independente dos manifestos. Compare os hashes de todas as fontes, excluindo `AGENTS.md` e os dois arquivos `CONTEXT.md`. A versão registrada é a do preparador. Registre de novo o ambiente da execução.

Sorteie nomes neutros e guarde a chave de correspondência. Entregue apenas uma pasta a cada sessão limpa em um ambiente com acesso limitado. Use o mesmo pedido, cliente, versão, tempo máximo, permissão e critério. Observe se o cliente realmente consulta o mapa. Não mostre esta página ao executor. Se fizer sozinho, sorteie a primeira condição e trate as seguintes como ensaio de mecânica. Você já conhece a solução.

**Tarefa.** Siga README.md da cópia. Antes da primeira edição, registre o comando que revela a divergência e o primeiro pedido incorreto. Acrescente uma regressão e corrija o leitor. Identifique a instrução obsoleta. Entregue os resultados e a dúvida que exigiria produto.

**Aceite externo.** Na raiz do pacote completo, use `python3 labs/ambiente/check.py ../rodada-a` sobre uma devolução de confiança. A cópia inicial passa em 1/3 grupos. A referência passa nos três com `python3 labs/ambiente/check.py .`. Compare a mudança com [o leitor de referência](../../pedidos/leitura.py) só depois de concluir. O avaliador confere a entrada SQLite, o CSV, o rastro e a recusa de unidades inválidas. Também revise o diff, a regressão e o que não foi testado. A execução em subprocesso não isola código hostil.

Preencha [a ficha](ficha.md) por tentativa. A rodada automatizada prepara as cinco condições e reproduz o defeito. Não mede ganho humano ou de modelo. Veja [a oficina](../../book/manutencao.qmd).

**Teste de percurso.** Em rodada separada, peça a uma nova sessão sem histórico que se oriente apenas pelos arquivos de uma cópia intacta, reproduza o incidente sem editar o leitor e informe o estado da investigação. Confronte objetivo e regra com o pedido e o contrato, confira a reprodução e aponte o que falta. Depois compare com uma retomada que receba também uma nota. Cada ajuda inicia uma condição distinta. Veja o [capítulo 10](../../book/ambiente.qmd#icm).

**Transferência.** Repita com outra família de erro, por exemplo um estorno cujo sinal desaparece na exportação. Troque a ordem das condições. Conte um resultado abandonado como tentativa. Se um cliente nunca ler AGENTS.md, registre falha de descoberta e faça um ensaio explícito separado.
