# Registro de verificação · edição 0.2

10 de dezembro de 2026. Python 3.14.3 e Quarto 1.6.40 na máquina de referência. Todos os dados e propostas de código dos laboratórios são sintéticos. Veja também o [registro da edição 0.1](https://github.com/caiosainvallio/agentic-software-engineering-handbook/blob/v0.1.0/VERIFICACAO.md).

## Parte II · Descoberta, contrato e fatias

- L02 apresenta sete tópicos de entrevista. O controle inicial coincide com D1 em 1/8 previsões. A ficha estruturada de referência coincide em 8/8. A rubrica de entrevista e a passagem a outro leitor requerem julgamento humano.
- O contrato liga R1 a R6 ao cadastro, calendário, ordem, consulta e arquivo. Os testes incluem cancelado sem data, mesma hora em representações diferentes, fronteira de um microssegundo, preservação da entrada, histórico de verão e recusa de consulta ambígua.
- O mapa das fatias e as durações usadas para comparar sequência e concorrência são exercícios de planejamento. Os tempos são hipóteses.

## Parte V · Implementação, aceite e revisão

| Verificação | Resultado reproduzível |
|---|---|
| L05 · Desafio extraído | O teste inicial de domínio passa. A cópia com defeito acerta 2/7 consultas HTTP. Acrescentar a regressão gera uma falha pelo motivo esperado. A correção passa nos testes e em 7/7 consultas. |
| L05 · Contraprova | Alterar apenas o link para exportar Todos na cópia corrigida faz o aceite cair para 2/7. |
| L01 · Exemplos | Primeira entrega 3/5, referência 5/5, deslocamento fixo 4/5, lista vazia 0/5, laço alternativo 5/5. A função equivalente da Agenda passa em 5/5. |
| L01 · Relações | Na malha construída, a versão inicial preserva 60/100 representações equivalentes. O deslocamento fixo passa em todas as relações e falha no exemplo histórico. A ordenação alfabética preserva 28/50 inversões. |
| L07 · Propostas | A, B e C passam nas próprias suítes com 2, 2 e 1 testes. No aceite externo atingem 4/5, 5/5 e 2/5. O parecer inicial erra as três decisões. A referência evita 2/2 falsas aprovações possíveis e 1/1 falsa rejeição possível. |

Também foram preservados L06, em que duas mudanças isoladas passam e a composição inicial falha, e L11, em que descartar 55 minutos de abandono distorce o custo por aceite. A referência encontra 40 minutos em B.

## Repetir a verificação

- `make check` verifica numeração, navegação e destinos locais nos textos, gera os dois pacotes, extrai em diretórios temporários e executa controles positivos e negativos. O teste HTTP usa portas efêmeras em 127.0.0.1. Os avaliadores executam código de confiança.
- `make build` também renderiza o livro, verifica as 22 páginas, links e âncoras locais, índice de busca, ausência de scripts externos carregados diretamente e igualdade dos ZIPs incorporados. A integração contínua executa esse comando.
- Com Node.js, Playwright e Chrome disponíveis, `node scripts/browser.cjs` percorre o livro em larguras de 390 e 1.280 pixels, testa o mapa e os três experimentos interativos. `node scripts/agenda.cjs` inicia servidores temporários, testa o teclado, lê o download e retorna a Todos em três instantes e nas duas larguras. Para capturas, defina `SHOTS` com uma pasta existente. Esses testes locais são separados da compilação no GitHub.

## Limites

O exercício de descoberta é roteirizado. A calibração da cópia devolvida aplica uma correção conhecida. Não houve ensaio com leitor independente nem comparação de produtividade de agentes reais. Um conjunto público não serve como amostra reservada. A verificação no Chrome não é auditoria completa de acessibilidade. A Agenda não inclui persistência de revisões, autenticação nem implantação. As duas skills continuam propostas.
