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

## S2 · Quando comunicar P2

Use Python na raiz da prática. Guarde o relato fora da árvore de trabalho. A segunda linha refaz apenas as duas comparações planejadas. Para repetir os mesmos dados, passe ao primeiro comando `--semente` com o valor registrado em `plano.semente`.

```sh
python3 -B -m labs.integracao.piloto > ../s2.json
python3 -B labs/campo/pares.py --s2 ../s2.json
python3 -B -m unittest discover -s tests -p test_quadro.py -v
```

São três lotes sintéticos com ordens ABC, BCA e CAB. Em A uma rotina faz os dois trabalhos em sequência. B e C separam produção e leitura em duas cópias temporárias. Em B o produtor comunica P2 após conferir a exportação completa. Em C comunica o registro persistido antes de concluir essa conferência. O leitor termina a verificação do legado e usa a evidência disponível para reproduzir P2. Em todas as condições o integrador espera as duas entregas, refaz a matriz e confere o retorno. O aceite cronometrado é o da ponte restaurada.

O [quadro](quadro.py) usa uma conexão SQLite por operação. A reserva devolve uma chave privada ao responsável. Após interrupção, libere a reserva sem publicação pela chave e refaça o trabalho. Um achado publicado só admite correção vinculada à última sequência. Consulte `novidades` com um identificador por participante e `historico` para recuperar leituras antigas. Antes de decidir, confira a sequência e a base. A troca de base abre outra versão, mesmo quando o nome antigo volta. O quadro é descartado junto com as cópias.

O teto por condição e tarefa é de 30 segundos de ocupação agregada, incluindo preparo, espera e revisão. O relatório retém o custo de uma tentativa acima do teto e deixa seu aceite vazio. Cronometre o relógio da tarefa separadamente. Espera é o tempo bloqueado pelo registro de P2. Duplicação conta publicações adicionais da mesma tarefa. Reaberturas e falsos aceites abrangem apenas esta rodada, sem seguimento posterior. As sessões são rotinas programadas sem modelos, tokens ou custo de API.

No [relato de pares](../campo/pares.py), compare B menos C até detectar P2 e A menos C até o aceite. Preserve a chave e a base em cada trio. Uma diferença positiva favorece C. Para revisão humana de casos realmente inéditos, use `tipo` igual a `inéditos` no plano de campo, mantendo os casos públicos como simulação. Exija as duas somas positivas, todos os aceites no teto e nenhum falso aceite adicional em cada tarefa. Se qualquer condição falhar, preserve o L06. Dados ausentes não contam como zero.
