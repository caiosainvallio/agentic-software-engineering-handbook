# L12 · Transferência para reservas de salas

**Participante.** Comece somente com o ZIP de Salas ou uma cópia de [inicio](inicio/README.md). A partir daqui há instruções e resultados para quem conduz.

**Instrutor.** Leia a [oficina](../../book/transferencia.qmd). Copie a [ficha de avaliação](ficha.md) e a [decisão de adoção](decisao-local.md) para uma área própria fora do projeto. Use Python 3.11 ou posterior. Os comandos partem da raiz da prática. Empregue nomes de pastas novos. Inspecione toda devolução e execute apenas código de confiança. Processos separados com o mesmo usuário não isolam arquivos ou credenciais.

## Ordem da prova

1. Congele pedido, versão, critérios, orçamento e material adicional. Entregue somente o projeto inicial. Exija uma pergunta que diferencie dois comportamentos.
2. Libere o [cartão do produto](decisao.md) após registrar a pergunta ou a intervenção necessária. Todos recebem a mesma regra. Registre a primeira tentativa antes de apresentar falhas.
3. Avalie ambas as saídas. Examine o diff, execute os testes recebidos e transplante a regressão para a base. Verifique o motivo da falha. Preserve a primeira versão.
4. Entregue uma cópia dessa versão, a regra e a nota de passagem a outro mantenedor, sem a conversa. Libere a [segunda demanda](segunda.md). Registre pistas, tempo, reaberturas e desistências.
5. Verifique as duas versões, o retorno e a leitura por outro consumidor. Peça um parecer que limite explicitamente o alcance da decisão.

## Calibração conhecida

```sh
python3 labs/transferencia/preparar.py inicio ../salas-inicial
python3 labs/transferencia/preparar.py referencia ../salas-v1
python3 labs/transferencia/preparar.py alternativa ../salas-alternativa
python3 labs/transferencia/preparar.py segunda ../salas-v2
python3 labs/transferencia/check.py ../salas-inicial
python3 labs/transferencia/check.py ../salas-v1 --registro ../resultado-v1.json
python3 labs/transferencia/check.py ../salas-alternativa
python3 labs/transferencia/check.py ../salas-v2 --segunda --registro ../resultado-v2.json
python3 labs/transferencia/retorno.py ../salas-v1 ../salas-v2 ../retorno-salas
python3 labs/transferencia/calibrar.py
python3 scripts/transferencia.py
```

A inicial deve sair com 1 e passar em 2/7 grupos. As duas soluções válidas passam nos sete. A segunda demanda inclui as consultas anteriores e a seleção de sala, totalizando 50 chamadas no lote padrão. Para julgar uma devolução, substitua as pastas de referência pelas cópias recebidas. Nunca gere uma referência sobre uma devolução.

O [avaliador](check.py) inicia a aplicação recebida com entradas temporárias em novos processos. Confere a ordem das linhas, interpreta JSON e CSV, confere o cabeçalho e observa estado final. Aceita diferenças de espaços e representação. A saída 0 indica compatibilidade na amostra. A saída 1 pede retenção. A saída 2 indica argumento inválido ou resultado inconclusivo. Investigue falha de ambiente antes de atribuí-la ao executor. Uma alteração observada prevalece sobre ausência de sinal.

O [retorno](retorno.py) troca árvores em diretório descartável e relê um cadastro persistido com deslocamento ativo. O legado precisa falhar no CSV. A rodada termina com a primeira versão corrigida ativa, a entrada intacta e `diario.json`. A prova cobre os comandos antigos naquele cadastro. Avalie separadamente clientes que dependam de `--sala`.

A [calibração](calibrar.py) compara três julgadores em seis propostas. A que altera o cadastro só toca a cópia sintética temporária fornecida ao processo. O [registro](evidencia.json) inclui essa comparação e o L11 ampliado. O programa de reprodução exige também falha da regressão na base, sucesso na correção e recusa da opção nova pela v1 de referência. A opção de manutenção `--registrar` substitui o registro público da calibração. Use-a somente após revisar mudanças.

## Material reservado

```sh
python3 labs/transferencia/preparar.py variar ../lote-treino --inicio 2029-12-20
python3 labs/transferencia/check.py ../salas-v1 --extras ../lote-treino/casos.json
```

Esse comando muda as datas, inclusive a virada do ano. O lote soma sete grupos aos sete originais. Use seu formato para criar exemplos próprios com expectativas independentes. Cada elemento tem `nome`, `entrada` e `esperado`. Em `--segunda`, derive a seleção dos registros já julgados. Faça outra pessoa conferir as expectativas e confirme que soluções equivalentes passam. Erro no gabarito invalida aquela medição.

Uma permutação de datas ainda pertence à família publicada. Para uma prova inédita prepare uma mudança diferente, explicite a regra aos participantes e crie uma verificação separada se a interface mudar. Mantenha casos, saídas, transcrições e pareceres fora do repositório, do pacote, das credenciais e do contexto acessíveis ao executor. Os relatórios e a saída de erro podem revelar exemplos. O livro contém apenas material de treino. A independência do participante e a qualidade da pergunta requerem julgamento humano.
