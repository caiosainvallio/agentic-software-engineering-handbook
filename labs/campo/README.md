# L11 · O custo que desapareceu

Dados inteiramente fictícios. Em três tarefas pareadas, A e B usam procedimentos diferentes. Cada linha de [amostra.json](amostra.json) inclui todos os minutos humanos daquela tarefa na condição, até o aceite ou abandono.

**Tarefa.** Antes de calcular, escolha um denominador. Corrija uma cópia de [starter.py](starter.py) para retornar número de entregas aceitas, minutos humanos totais e minutos por aceita. Se não houver aceita, preserve o gasto e devolva `None` na razão. Os dados do exercício são completos. Em campo, sinalize medições ausentes separadamente.

```sh
python3 labs/campo/check.py labs/campo/starter.py
python3 labs/campo/check.py labs/campo/solution.py
```

O primeiro comando deve terminar em 1 e o segundo em 0. Execute só código confiável. O verificador tem respostas específicas desta amostra e serve para ensinar o cálculo.

**Discussão após a tentativa.** A aceita 3/3 e usa 90 minutos, ou 30 por aceita. B aceita 2/3 e usa 80 minutos, ou 40 por aceita. Se a tentativa abandonada for descartada, B parece custar apenas 12,5 minutos por aceita. B ganha nas duas tarefas concluídas. A decisão para demandas ambíguas merece um ensaio próprio. A amostra não sustenta uma política geral de adoção.

**Extensão.** Varie o tempo da tentativa abandonada. Com 35 minutos ocorre empate na razão, mas a diferença de cobertura permanece. Compare o resultado com a [solução](solution.py).

## Segunda experiência · Manutenção em quatorze dias

Execute `python3 labs/campo/pares.py` para analisar [outro conjunto sintético](pares.json). O [capítulo 23](../../book/valor.qmd) explicita a prioridade de julgamento. O programa aceita um caminho alternativo para um arquivo de mesma estrutura. A lista de tarefas é o plano inicial. Cada condição A ou B tem no máximo uma linha por demanda. Os minutos são inteiros não negativos ou `null` quando ausentes. O campo `reaberta` admite `null` para seguimento pendente. Uma ocorrência crítica exige retenção mesmo na referência.

Antes de executar, preveja a diferença entre esforço inicial e esforço acompanhado. Em uma cópia, complete a exportação de B com quinze minutos posteriores e sem reabertura. O par empata, B passa a 45 minutos por aceite e a decisão fica disponível para revisão humana. Retire uma linha do arquivo e explique por que o plano precisa continuar registrando a demanda.
