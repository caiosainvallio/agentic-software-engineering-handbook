# Agentic Software Engineering Handbook

**Engenharia de software com agentes · Edição 0.2 · 10 de dezembro de 2026**

Uma analista quer tirar os editais vencidos da lista. Como transformar a frase em uma tarefa delegável? Como verificar que a mudança resolveu o problema e preservou o acesso aos registros? As partes II e V acompanham a mesma entrega desde a primeira pergunta até a revisão do código.

**[Livro em HTML](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.2.0/handbook-html.zip)** · [Prática completa](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.2.0/pratica.zip) · [Desafio sem solução](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.2.0/desafio.zip) · [Verificações](VERIFICACAO.md)

## Capítulos desenvolvidos

| Parte II · Produto e especificação | Parte V · Implementação e verificação |
|---|---|
| [4. Descoberta e linguagem de domínio](book/produto.qmd) | [13. Implementação incremental](book/verificacao.qmd) |
| [5. Especificação por exemplos](book/contratos.qmd) | [14. Quem verifica a entrega?](book/piloto.qmd) |
| [6. Fatias, dependências e delegação](book/fatias.qmd) | [15. Revisão, diagnóstico e decisão de entrega](book/revisao.qmd) |

A [oficina integrada](book/oficina.qmd) inclui uma entrevista simulada, um contrato, uma aplicação local, uma correção pela interface e três propostas de código para revisar. O [programa editorial](ESTRUTURA.md) prevê oito partes e 24 capítulos. Seis capítulos estão redigidos e os outros 18 têm sinopses. Dos [12 laboratórios](labs/README.md), seis são executáveis. As [duas skills](skills/README.md) permanecem propostas.

## Experimentar a Agenda

Extraia o pacote completo ou use o repositório. Na raiz, com Python 3.11+, base IANA e acesso a portas de loopback, execute `python3 -m agenda`. Abra [a consulta local](http://127.0.0.1:8765/). Para encerrar o processo, use Ctrl+C. Veja a [aplicação](agenda/README.md) e o [contrato](agenda/CONTRATO.md). Para uma tentativa sem gabarito, entregue apenas o desafio a quem vai implementar. Os verificadores executam código local de confiança.

## Ler e reproduzir

Extraia o ZIP do livro inteiro e abra `index.html`. Para usar a busca, sirva a pasta extraída com `python3 -m http.server 8000 --bind 127.0.0.1` e abra [localhost](http://127.0.0.1:8000/).

Com Make, `make check` monta e testa os pacotes de prática. `make build` também renderiza com Quarto CLI (testado com 1.6.40), confere o HTML e gera `dist/handbook-html.zip`. `make preview` compila e abre um servidor local na porta 8000. Os ensaios opcionais de navegador estão no [registro](VERIFICACAO.md). A integração contínua compila o livro no GitHub. Não há publicação pública automática.

## Pesquisa e relação com os outros projetos

O `vallio-work-agents` fornece o ambiente de trabalho e a separação de contextos. O [Agent Engineering Handbook](https://github.com/caiosainvallio/agent-engineering-handbook) trata dos agentes como produto. Aqui estudamos a equipe que entrega a mudança. A síntese é independente, sem vínculo editorial com as instituições estudadas.

Consulte a [pesquisa](book/pesquisa.qmd), os [modelos de fábrica](book/fabricas.qmd), a [leitura dos cinco repositórios](book/leitura.qmd), as [referências](book/referencias.qmd) e o [caderno inicial](caderno-inicial.md).
