# Registro de verificação · edição 0.1

**Resultado local em 10/12/2026.** Python 3.14.3 e Quarto 1.6.40. A matriz abaixo foi reproduzida a partir do pacote extraído. O livro gerou 18 páginas HTML. O teste de navegador percorreu as 18 em larguras de 390 e 1.280 pixels no Chrome, conferiu a ausência de transbordamento horizontal da página, abriu uma seção do mapa e variou o simulador de custo. Também houve inspeção visual da abertura e do simulador. Isso não equivale a uma auditoria completa de acessibilidade.

Para repetir o teste opcional após a compilação, disponibilize Node.js, Playwright e Chrome e execute `node scripts/browser.cjs`. Para salvar capturas, defina `SHOTS` com o caminho de uma pasta existente. A automação do GitHub executa a compilação e a matriz em Python. O teste de navegador é separado.

O comando `make check` confere a numeração das 24 sinopses, a presença das páginas na navegação e os destinos dos links locais nos textos. Empacota o material de prática, extrai em pasta temporária e executa a matriz abaixo. O comando `make build` também renderiza com Quarto, confere destinos e âncoras locais do HTML, índice de busca e igualdade do ZIP distribuído, e produz `dist/handbook-html.zip`.

| Caso sintético | Resultado de referência |
|---|---|
| L01 · teste do autor | Passa na primeira entrega e na solução |
| L01 · aceite independente | Primeira entrega 3/5, referência 5/5, deslocamento fixo 4/5, lista vazia 0/5, laço alternativo 5/5 |
| L06 · composição | A e B passam isoladamente. A composição inicial falha. O leitor corrigido passa na matriz e rejeita unidade desconhecida. |
| L11 · desistência | A análise inicial omite 55 minutos e falha. A corrigida preserva gasto sem aceite e encontra 40 minutos por aceita em B. |

As falhas esperadas precisam ocorrer pelo motivo previsto. O verificador dos exercícios executa código de confiança no processo local. O ZIP contém exemplos e soluções. Não é um conjunto reservado.

**Limites.** A pesquisa é narrativa e as leituras dos repositórios são seletivas. A checagem automática de links cobre destinos locais. Os exercícios demonstram mecanismos em dados fictícios. Não medimos produtividade real, segurança em produção, transferência para outro operador nem eficácia das skills. O plano de 24 capítulos ainda precisa de redação e revisão externa.
