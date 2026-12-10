# Registro de verificação · edição 0.4

10 de dezembro de 2026. Python 3.14.3 e Quarto 1.6.40 na máquina de referência. Todos os dados e propostas de código dos laboratórios são sintéticos. Veja também o [registro da edição 0.3](https://github.com/caiosainvallio/agentic-software-engineering-handbook/blob/v0.3.0/VERIFICACAO.md).

## Parte II · Descoberta, contrato e fatias

- L02 apresenta sete tópicos de entrevista. O controle inicial coincide com D1 em 1/8 previsões. A ficha estruturada de referência coincide em 8/8. A rubrica de entrevista e a passagem a outro leitor requerem julgamento humano.
- O contrato liga R1 a R6 ao cadastro, calendário, ordem, consulta e arquivo. Os testes incluem cancelado sem data, mesma hora em representações diferentes, fronteira de um microssegundo, preservação da entrada, histórico de verão e recusa de consulta ambígua.
- O mapa das fatias e as durações usadas para comparar sequência e concorrência são exercícios de planejamento. Os tempos são hipóteses.

## Partes III e IV · Manutenção

O [registro dos 16 controles](labs/evidencia.json) relaciona códigos de saída, sinais conferidos e hash do CSV sintético. Execute `python3 scripts/manutencao.py` na raiz do pacote completo. A compilação também usa a cópia curta extraída do desafio distribuído.

| Ensaio | Observação e alcance |
|---|---|
| L06 · Leitores e acervos | Três combinações preservam 1.387 centavos. O leitor parcial na carga mista produz 397. Reabrir a mesma carga com a ponte recupera as linhas corretas. |
| L03 · Retorno | A tentativa inicial passa em 6/18 verificações e a referência em 18/18. A projeção antiga lê H e erra a classificação. Restaurar a cópia anterior perde H. A mudança D2 ocorre só na cópia. |
| L04 · Reprodução | Nas três condições de instrução, a cópia inicial passa em 1/3 grupos e a corrigida em 3/3. Alterar o sinal no exportador volta a produzir falha. A mesma conta lê a base vizinha mesmo com diretórios distintos. |
| L08 · Efeito | A política inicial acerta 2/15 casos e permite 12 gravações indevidas. Negar tudo acerta 14/15. A referência acerta 15/15, sem gravação indevida, e produz um único recibo sob repetição concorrente. |

Esses números descrevem casos construídos. L04 testa se as condições estão preparadas para comparar sessões. Ainda falta medir o desempenho de operadores ou modelos em tarefas novas. L08 simula identidade, autorização e destino localmente. A resistência a um processo hostil com acesso direto à base fica fora do ensaio.

## Parte V · Implementação, aceite e revisão

| Verificação | Resultado reproduzível |
|---|---|
| L05 · Desafio extraído | O teste inicial de domínio passa. A cópia com defeito acerta 2/7 consultas HTTP. Acrescentar a regressão gera uma falha pelo motivo esperado. A correção passa nos testes e em 7/7 consultas. |
| L05 · Contraprova | Alterar apenas o link para exportar Todos na cópia corrigida faz o aceite cair para 2/7. |
| L01 · Exemplos | Primeira entrega 3/5, referência 5/5, deslocamento fixo 4/5, lista vazia 0/5, laço alternativo 5/5. A função equivalente da Agenda passa em 5/5. |
| L01 · Relações | Na malha construída, a versão inicial preserva 60/100 representações equivalentes. O deslocamento fixo passa em todas as relações e falha no exemplo histórico. A ordenação alfabética preserva 28/50 inversões. |
| L07 · Propostas | A, B e C passam nas próprias suítes com 2, 2 e 1 testes. No aceite externo atingem 4/5, 5/5 e 2/5. O parecer inicial erra as três decisões. A referência evita 2/2 falsas aprovações possíveis e 1/1 falsa rejeição possível. |

Também foram preservados L06, em que duas mudanças isoladas passam e a composição inicial falha, e L11, em que descartar 55 minutos de abandono distorce o custo por aceite. A referência encontra 40 minutos em B.

## Partes VI e VII · Troca de plantão

Execute `python3 scripts/operacao.py` na raiz da prática extraída. O [registro](labs/evidencia-operacao.json) congela códigos e sinais de nove controles. A opção de manutenção `--registrar` substitui o registro após revisão. Os resultados descrevem cenários construídos, sem agentes reais ou promoção de software em produção.

| Ensaio | Resultado e contraprova |
|---|---|
| L06 e L08 | Dois processos testam árvores separadas. Ambas preservam a carteira. A junção altera P2 e E4. O retorno recupera ambas as linhas. O destino do L08 continua recusando gravações indevidas nos 15 casos de autorização. |
| L09 | A política inicial passa em 3/10 e a referência em 10/10. O processo termina com 75 antes ou depois da transação. Outro processo consulta o destino. O verificador exige a decisão, a nota e o efeito. Mudança de base invalida o aceite apesar do recibo válido. |
| L10 | A política inicial passa em 4/11, interromper sempre em 7/11 e a referência em 11/11. Três casos exercitam o controle anterior à política. A mudança de conteúdo, revisão ou ambiente impede iniciar. |
| Incidente | Uma entre quatro entregas expostas diverge, em dezesseis atendidas. A sonda posterior acerta antes do reparo. Duas recuperações criam uma única correção. O cliente CSV lê as dezesseis linhas antes e depois. O original permanece consultável. |
| Regressão | A candidata que passou nas três vendas iniciais acerta 2/4 conversões na nova prova. A estável acerta 4/4. |

A suíte de 16 testes unitários inclui recusa de retorno adulterado, investigação obrigatória sem sinal e detecção de nova divergência após a conferência. A observação do destino usa SQLite local. Os tempos da exposição são lógicos. A execução não avalia serviços distribuídos, autenticidade de um manifesto assinado ou comunicação humana.

Na revisão local da edição, 49 comandos dos novos capítulos e da oficina foram executados a partir da prática extraída, incluindo saídas 1 e 75 deliberadas. O capítulo 21 reutilizou a pasta do capítulo 20. Esse percurso manual complementa os controles automatizados.

## Repetir a verificação

- `make check` verifica numeração, navegação e destinos locais nos textos, gera os três pacotes de prática, extrai em diretórios temporários e executa controles positivos e negativos. O teste HTTP usa portas efêmeras em 127.0.0.1. Os avaliadores executam código de confiança.
- `make build` também renderiza o livro, verifica as 32 páginas, links e âncoras locais, índice de busca, ausência de scripts externos carregados diretamente e igualdade dos ZIPs incorporados. A integração contínua executa esse comando. A distribuição reúne o livro e os três pacotes também disponíveis separadamente.
- Com Node.js, Playwright e Chrome disponíveis, `node scripts/browser.cjs` percorre o livro em larguras de 390 e 1.280 pixels, testa o mapa e os nove experimentos interativos. `node scripts/agenda.cjs` inicia servidores temporários, testa o teclado, lê o download e retorna a Todos em três instantes e nas duas larguras. Para capturas, defina `SHOTS` com uma pasta existente. Esses testes locais são separados da compilação no GitHub.

## Limites

O exercício de descoberta é roteirizado. A calibração da cópia devolvida aplica uma correção conhecida. Não houve ensaio com leitor independente nem comparação de produtividade de agentes reais. Um conjunto público não serve como amostra reservada. A verificação no Chrome não é auditoria completa de acessibilidade. A Agenda não inclui persistência de revisões, autenticação nem implantação. As duas skills continuam propostas.
