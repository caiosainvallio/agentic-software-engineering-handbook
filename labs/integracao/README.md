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

**Limite.** É uma simulação de combinações de funções. Um ensaio de integração real deve testar a revisão combinada, a serialização, os consumidores e a reversão com registros novos já gravados. Uma solução que apenas desliga o exportador A ainda precisa ler o histórico.
