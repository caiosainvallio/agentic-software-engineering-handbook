# L07 · Três propostas verdes

Decida apenas se cada proposta satisfaz **o contrato da função legada** de [L01](../../laboratorio/projeto/PEDIDO.md) e preserva os testes anteriores. A aprovação neste exercício não libera a aplicação. O avaliador apresenta versões sintéticas como diferenças unificadas. Não requer Git nem modifica o projeto. Use apenas código confiável.

1. Na raiz, execute `python3 labs/revisao/oficina.py --diff a`. Repita para b e c. Cada comando monta o par de arquivos em pasta temporária, mostra a diferença contra a mesma base, identifica o conteúdo e roda os testes daquela proposta. Registre seu parecer inicial, incluindo incerteza. Compare a quantidade de testes.
2. Antes de consultar o gabarito, escreva uma entrada que possa refutar cada hipótese. Execute `python3 laboratorio/aceite.py labs/revisao/a.py` e repita para b e c. Uma reprovação esperada termina em 1. Leia o primeiro desvio e confira o requisito.
3. Preencha uma cópia de [parecer.md](parecer.md). Se faltar evidência, registre a pendência antes de buscar a verificação. Somente após obtê-la, preencha uma cópia de [starter.json](starter.json) com `aceitar` ou `reter` por proposta. Execute `python3 labs/revisao/oficina.py --avaliar meu-parecer.json`.
4. Compare com [comentário](comentario.md) e [decisões de referência](solution.json). O controle inicial erra os três casos e termina em 1. A referência termina em 0. O programa confere decisões e resultados do aceite. A qualidade das justificativas exige leitura humana.

**Variação.** Retire o resultado histórico do dossiê A. Qual verificação você pediria antes de decidir? Troque o arquivo após obter o parecer e recalcule a identificação. Um parecer de outra revisão precisa ser revalidado.

## S1 · Revisar uma correção até a confirmação

Reserve uma pasta por caso fora do projeto e da entrega. Só o avaliador deve ter acesso a ela. O arquivo `casos.json` contém quatro listas não vazias de exemplos. As três primeiras servem às tentativas e a quarta fica reservada para a confirmação. Cada exemplo tem `itens` (registros com id textual, prazo em data ISO ou nulo e cancelado booleano), `agora` (instante ISO com fuso), `esperado` (lista de IDs na ordem correta) e `regra` (fuso, ordem ou filtro). Defina o esperado independentemente da solução. Para aprender o formato, veja [exemplos públicos](../../tests/test_rodadas.py). Crie outras entradas para o ensaio reservado.

A entrega é uma pasta com exatamente `filtro.py` e `test_suite.py`, sem links. A suíte anterior vem do revisor. O verificador preserva os métodos de teste da base por classe, nome e estrutura. Acréscimos são permitidos. Execute somente código inspecionado e de confiança. As cópias temporárias e o Python isolado não restringem o acesso do processo aos arquivos do usuário. Para propostas externas, isole o executor e mantenha as respostas esperadas e o diário fora de seu alcance.

Na raiz, defina `CASO` e `ENTREGA` com os caminhos das duas pastas. Inicie uma vez por caso.

```sh
python3 -B labs/revisao/rodadas.py iniciar "$CASO" --testes labs/revisao/suite.py --segundos 30
python3 -B labs/revisao/rodadas.py tentar "$CASO" "$ENTREGA"
```

Se houver retenção, compartilhe só a regra e o exemplo público. Repita `tentar` com a nova proposta dentro do limite de três tentativas. O orçamento de execução inclui todas as tentativas e a confirmação. O relógio exclui o intervalo de edição. Para uma proposta selecionada, rode a confirmação uma única vez. Antes de usar o parecer, confira a identidade atual.

```sh
python3 -B labs/revisao/rodadas.py confirmar "$CASO" "$ENTREGA"
python3 -B labs/revisao/rodadas.py conferir "$CASO" "$ENTREGA"
python3 -B labs/revisao/rodadas.py relatorio "$CASO"
```

O código de saída 0 indica êxito do comando. Somente `aceitar` indica aceite da função. O código 1 registra retenção, troca, pendência ou invalidação. O código 2 recusa uma operação inválida. Uma troca antes da confirmação exige nova tentativa. Depois de consumir a confirmação, outra entrega precisa de nova avaliação com casos inéditos. Em caso de exposição, rode `python3 -B labs/revisao/rodadas.py expor "$CASO"`, preserve o histórico invalidado e substitua os lotes em outra pasta. Uma interrupção após a reserva impede a repetição silenciosa.

Na calibração, o avaliador pode informar `--rotulo valida` ou `--rotulo invalida` em `tentar`. O rótulo alimenta apenas as métricas. Em `tentar` e `confirmar`, `--minutos` registra tempo humano observado. O relatório aceita várias pastas, distingue valores ausentes e conta cada caso com falso aceite uma vez. Proteja o manifesto e o diário contra escrita pelo autor. Os hashes detectam alterações acidentais e não autenticam o responsável.
