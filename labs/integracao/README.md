# L06 · Duas mudanças corretas isoladamente

O exportador antigo grava um inteiro em centavos, sem campo de unidade. O leitor da base também entende inteiros em reais quando a unidade aparece. A mudança A usa essa possibilidade para valores inteiros em reais. B introduz um cache no leitor e simplifica a conversão. Os dois conjuntos de testes isolados cobrem somente combinações com a base.

**Tarefa.** Corrija uma cópia de `starter.py`. Preserve `ler(registro) -> int` em centavos e a leitura de registros antigos. Valores negativos representam estornos. Para unidade desconhecida, levante `ValueError`. O exercício admite apenas inteiros. Não use ponto flutuante. Explique se o cache se justifica. Para este exemplo, removê-lo é uma alternativa válida.

Na raiz do pacote, execute cada comando separadamente.

```sh
python3 labs/integracao/check.py labs/integracao/starter.py
python3 labs/integracao/check.py labs/integracao/solution.py
```

O primeiro termina em 1. Base, A e B isoladas passam na matriz. A composição lê 12 reais como 12 centavos. Uma verificação adicional também detecta aceitação de unidade desconhecida. O segundo termina em 0. O verificador carrega código local e não oferece isolamento. Use apenas implementações confiáveis.

**Depois da tentativa.** A [solução](solution.py) mantém a unidade na chave do cache. Outra estratégia é converter sem cache. Compare as duas com os mesmos casos. Troque a ordem de 12 centavos e 12 reais. Um cache indexado apenas pelo numeral pode contaminar a segunda consulta.

## Segunda rodada · dados persistidos

Execute `python3 labs/integracao/matriz.py` na raiz. O comando combina dois formatos gravados em SQLite com dois leitores executados em processos separados. A saída esperada contém três saldos de 1.387 centavos e uma divergência de 397. O controle volta à ponte de leitura sobre a mesma base mista e confere as quatro linhas. A saída zero significa que o programa demonstrou a incompatibilidade prevista e a recuperação.

Para investigar o incidente, use o [L04](../ambiente/README.md). Compare a consulta direta ao acervo, o rastro por pedido e os bytes do CSV. Escreva uma recomendação de integração que indique qual leitor deve continuar disponível depois da primeira gravação nova.

**Limite.** A primeira rodada combina funções. A segunda acrescenta persistência, serialização e troca de versão. Nenhuma reproduz consumidores externos ou implantação em produção. Desligar o exportador novo ainda deixa o problema de ler o histórico.

Na [troca de plantão](../../book/plantao.qmd), execute `python3 labs/integracao/concorrencia.py` na raiz. Duas tarefas usam cópias separadas. O integrador testa a composição e o retorno. Explique por que o sucesso do ensaio exige reter a combinação.
