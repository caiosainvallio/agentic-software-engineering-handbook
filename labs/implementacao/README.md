# L05 · A tela ignora o filtro

Para entregar uma tarefa sem solução a outro executor, use o pacote `desafio.zip` da edição. Na raiz do material completo, execute `python3 labs/implementacao/check.py --projeto ../candidata` sobre a pasta devolvida após revisar seu conteúdo. Esse modo importa a aplicação candidata inteira. Veja a [oficina em duas sessões](../../book/oficina.qmd).

O teste da função de domínio está verde. A analista escolhe Vencidos e vê cancelados. Trabalhe em uma cópia de [starter.py](starter.py). Leia o [contrato](../../agenda/CONTRATO.md). Comandos na raiz.

1. Execute `python3 -m agenda --tela labs/implementacao/starter.py`. Em [localhost](http://127.0.0.1:8765/), aplique Vencidos e exporte. Anote o primeiro lugar em que seleção, linhas e arquivo divergem. Pare com Ctrl+C.
2. Rode `python3 labs/implementacao/check.py labs/implementacao/starter.py`. Espere 2/7 e saída 1. As consultas Todos passam por coincidência. O avaliador compara IDs visíveis com expectativas fixas e relê o link CSV retornado.
3. Escreva uma regressão que mande a seleção pelo caminho público. Mostre a falha na base. Corrija o adaptador preservando a política do domínio. Repita com sua cópia. Compare com `python3 labs/implementacao/check.py agenda/tela.py`, que deve obter 7/7 e saída 0. A [referência](../../agenda/tela.py) delega a classificação ao mesmo domínio usado pelo arquivo.
4. Inicie a sua versão com `--tela minha-copia.py --agora 2026-05-10T15:00:00+00:00`. Sem mouse, use Tab para alcançar Mostrar, setas para selecionar Vencidos, Tab e Enter para aplicar. Confira foco visível, estado vazio, exportação só com cabeçalho e retorno a Todos. Repita na virada do dia. O [teste opcional no Chrome](../../scripts/agenda.cjs) exercita a referência.
5. Entregue reprodução antes e depois, alteração mínima, risco restante e instrução para voltar à versão de referência. O servidor é local e cada processo usa um relógio fixo. Trocar a visão preserva o cadastro. A oficina não testa persistência de produção.

O verificador abre uma porta efêmera em loopback e importa código Python confiável. O teste HTTP não prova que o botão e o teclado funcionam. Um teste no navegador não substitui revisão manual de acessibilidade.
