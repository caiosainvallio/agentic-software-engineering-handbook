# Laboratório 1 · Quando os testes passam e a entrega falha

**Extensão da edição 0.2.** Depois dos cinco exemplos, execute `python3 laboratorio/propriedades.py laboratorio/projeto/filtro.py` e repita com `laboratorio/solucao.py` e `labs/revisao/a.py`. O primeiro falha na equivalência de instantes. Os outros dois passam nas quatro relações, embora A erre um caso histórico. Leia a [análise dos denominadores](../book/piloto.qmd). O exercício integrado continua na [Agenda](../agenda/README.md).

[Início](../README.md) · [Fundamentos](../fundamentos.md) · [Piloto comparativo](../programa.md)

Uma equipe quer consultar editais vencidos. O [pedido](projeto/PEDIDO.md) define o prazo pelo calendário de São Paulo. Alguém entregou uma [função](projeto/filtro.py) e um [teste](projeto/test_filtro.py). Você decide se aceita a mudança.

O caso é sintético e usa Python 3.11 ou posterior com a base de fusos IANA disponível. Rode os comandos na raiz deste caderno. Não há chamadas a modelos nem serviços externos.

## Faça primeiro a revisão

```sh
python3 -B -m unittest discover -s laboratorio/projeto -v
```

O teste passa. Antes de abrir o avaliador, tente construir um exemplo em que a função classifique como vencido um edital que ainda tem prazo. Qual informação o teste original deixou de variar?

Para praticar com um agente, entregue apenas uma cópia de `laboratorio/projeto/` em um ambiente separado com acesso limitado à cópia. Peça a execução de `PEDIDO.md`. Reserve a solução e o avaliador para quem decide o aceite. Os arquivos estão juntos aqui para facilitar o estudo. A separação em pastas por si só não impede leitura. O avaliador executa código Python e deve receber apenas arquivos de confiança.

## Confira o comportamento

```sh
python3 -B laboratorio/aceite.py laboratorio/projeto/filtro.py
```

A primeira entrega passa em **3 de 5** cenários. O comando termina com código 1 de propósito. Os dois erros aparecem em direções opostas.

| Instante recebido | Hora em São Paulo | Prazo de 12 de maio | Primeira entrega |
|---|---|---|---|
| 13/05/2026, 02h59min59s UTC | 12/05, 23h59min59s | Ainda aberto | Vencido |
| 12/05/2026, 23h em UTC−04 | 13/05, 00h | Vencido | Ainda aberto |

O teste original usa uma tarde em que a data UTC coincide com a local. A função lê a data do relógio recebido antes de convertê-lo. As duas escolhas juntas explicam o falso sucesso.

Compare com a [solução de referência](solucao.py).

```sh
python3 -B laboratorio/aceite.py laboratorio/solucao.py
```

Ela passa em **5 de 5** e o comando termina com código 0. O [avaliador](aceite.py) compara os resultados com exemplos fixados e confere se a entrada foi preservada. Aceita qualquer implementação que produza esses resultados. A versão de referência converte o instante para o fuso nomeado antes de extrair a data. Subtrair sempre três horas de UTC erraria o cenário de janeiro de 2018, quando havia horário de verão.

Para avaliar sua própria solução, passe ao mesmo comando o caminho do seu `filtro.py`. Compare também o teste acrescentado pelo autor com o caso que revelou a falha.

## O que deveria mudar na próxima entrega?

1. Incorporar a virada do dia aos testes rotineiros. Agora que a falha é conhecida, o próximo executor deve conseguir reproduzi-la.
2. Pedir a quem conhece o domínio outro exemplo antes da próxima avaliação. Se alguns editais passarem a ter hora de encerramento própria, será preciso rever o contrato de entrada.
3. Separar o resultado técnico da decisão de produto. Ainda falta verificar se a interface usa a função e se a equipe economiza tempo.

**Resultado local em 10/12/2026.** Com Python 3.14.3, as duas implementações passaram no teste inicial. A verificação ampliada distinguiu as duas conforme descrito acima. O exercício demonstra uma lacuna de cobertura. Não houve comparação de produtividade com agentes reais. Os cenários estão publicados e servem para ensino, sem valor como conjunto secreto para um benchmark.
