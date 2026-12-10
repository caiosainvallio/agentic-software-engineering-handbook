# L07 · Três propostas verdes

Decida apenas se cada proposta satisfaz **o contrato da função legada** de [L01](../../laboratorio/projeto/PEDIDO.md) e preserva os testes anteriores. A aprovação neste exercício não libera a aplicação. O avaliador apresenta versões sintéticas como diferenças unificadas. Não requer Git nem modifica o projeto. Use apenas código confiável.

1. Na raiz, execute `python3 labs/revisao/oficina.py --diff a`. Repita para b e c. Cada comando monta o par de arquivos em pasta temporária, mostra a diferença contra a mesma base, identifica o conteúdo e roda os testes daquela proposta. Registre seu parecer inicial, incluindo incerteza. Compare a quantidade de testes.
2. Antes de consultar o gabarito, escreva uma entrada que possa refutar cada hipótese. Execute `python3 laboratorio/aceite.py labs/revisao/a.py` e repita para b e c. Uma reprovação esperada termina em 1. Leia o primeiro desvio e confira o requisito.
3. Preencha uma cópia de [parecer.md](parecer.md). Se faltar evidência, registre a pendência antes de buscar a verificação. Somente após obtê-la, preencha uma cópia de [starter.json](starter.json) com `aceitar` ou `reter` por proposta. Execute `python3 labs/revisao/oficina.py --avaliar meu-parecer.json`.
4. Compare com [comentário](comentario.md) e [decisões de referência](solution.json). O controle inicial erra os três casos e termina em 1. A referência termina em 0. O programa confere decisões e resultados do aceite. A qualidade das justificativas exige leitura humana.

**Variação.** Retire o resultado histórico do dossiê A. Qual verificação você pediria antes de decidir? Troque o arquivo após obter o parecer e recalcule a identificação. Um parecer de outra revisão precisa ser revalidado.
