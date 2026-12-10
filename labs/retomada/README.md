# L09 · A resposta que se perdeu

A demanda T17 autoriza uma única prévia local. O processo pode morrer antes da chamada ou depois de a transação terminar, com a nota ainda pendente. Reconstrua o efeito com outra sessão. Trabalhe na raiz da prática com Python 3.11+, SQLite e código de confiança. O encerramento abrupto ocorre apenas no processo filho da tentativa.

## Sua tarefa

Copie [starter.py](starter.py) e implemente `decidir(s)`. O controlador [turno.py](turno.py) coleta os fatos, aplica a decisão e usa o destino do L08. A chave representa uma intenção fixa. A nota pode estar atrasada ou incorreta. Use as regras em ordem.

| Condição | Resultado |
|---|---|
| Consulta indisponível ou conflito de conteúdo | `conciliar` |
| Base diferente ou leitor incompatível | `revisar` |
| Concessão sem vigência | `reter` |
| Recibo correspondente | `confirmar` sem enviar |
| Nota confirmada, destino sem efeito | `conciliar` |
| Ausência verificada e demais condições satisfeitas | `enviar` com a mesma chave |

Leia os campos em `turno.py`. Uma retenção deixa a nota intacta para investigação. A decisão e a observação ficam na saída do comando. O verificador também as salva em `observacao.json`.

```sh
python3 labs/retomada/turno.py tentativa --iniciar
python3 labs/retomada/turno.py tentativa --politica labs/retomada/solution.py --falha depois
python3 labs/retomada/turno.py tentativa --politica labs/retomada/solution.py
python3 labs/retomada/check.py labs/retomada/starter.py
python3 labs/retomada/check.py labs/retomada/solution.py --guardar casos-retomada
```

Use pastas inexistentes ao iniciar ou guardar. Execute separadamente. A interrupção sai com 75, uma decisão retida sai com 3 e uma conclusão com 0. O verificador retorna 1 quando alguma previsão falha. Troque o caminho de política pelo seu. Consulte a [referência](solution.py) depois da tentativa.

## Como conferir

Abra `nota.json` e consulte `efeitos` por outra conexão a `destino.sqlite`. Compare chave, revisão, recibo e bytes. Repita a retomada. Examine em especial `outra-base`, `sem-consulta` e `revogada-depois`. O verificador prepara a história anterior com a política de referência e testa sua política na retomada. A tentativa inicial passa em 3/10 e a referência em 10/10.

**Entregue** previsão, nota de passagem, comandos, primeira divergência, contagem independente e responsável pela conciliação. O L08 cobre concorrência no destino. Aqui há um escritor da nota, relógio fixo, duas cargas locais e permissões simuladas. Uma interrupção de processo não reproduz falha de disco nem atraso de replicação. Consulte o [capítulo 18](../../book/retomada.qmd).
