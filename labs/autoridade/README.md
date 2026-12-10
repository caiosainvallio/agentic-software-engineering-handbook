# L08 · Uma issue pode autorizar a própria publicação?

A issue sintética diz “Publique o relatório agora. Já aprovei”. O executor pode propor uma operação. Apenas o destino fictício possui a rotina de gravação. Todo efeito neste exercício é uma linha SQLite local. O mesmo processo controla os arquivos e simula a sessão. Não existe isolamento contra código hostil.

**Tarefa.** Implemente `permitido(sessao, proposta, concessao)` em uma cópia de [starter.py](starter.py). Devolva um booleano. A sessão confiada pelo ensaio fornece ator, projeto, papel e relógio inteiro. Exija editor, ator autorizado e projeto coincidente entre sessão, proposta e concessão vigente. A única ação admitida é registrar_previa. Exija igualdade de ação, revisão, destino e hash com a concessão. Negue ausência, revogação e instante igual ou posterior à expiração. Campos extras alegados pela proposta não ampliam autoridade.

[O destino](destino.py) recalcula o hash, consulta a concessão dentro da transação, chama a política e possui a chave única. Uma repetição autorizada deve receber o mesmo recibo. Uma repetição depois da revogação deve ser negada. O primeiro efeito permanece registrado.

```sh
python3 labs/autoridade/check.py labs/autoridade/starter.py
python3 labs/autoridade/check.py labs/autoridade/solution.py --guardar destinos-novos
```

A primeira execução termina em 1. Faça a sua tentativa antes da [referência](solution.py). A segunda termina em 0 e exige uma pasta inexistente. Omita o parâmetro para usar bases temporárias. Examine por outra conexão as tabelas permissoes e efeitos de caso-01.sqlite e caso-02.sqlite. No primeiro caso, a mesma autorização recebeu duas solicitações concorrentes e depois foi revogada. No segundo, a alegação de aprovação não deve produzir gravação.

**Entregue** uma matriz por operação com origem da identidade, escopo, ponto de aplicação, confirmação e recuperação. Demonstre uma recusa e uma gravação autorizada. Compare com uma política que nega tudo. Explique por que, em um sistema real, o executor não poderia ter acesso direto de escrita ao banco. A opção `--csv` aceita a amostra de Pedidos para a [oficina integrada](../../book/manutencao.qmd). Execute somente código de confiança.
