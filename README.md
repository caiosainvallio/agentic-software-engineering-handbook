# Agentic Software Engineering Handbook

**Engenharia de software com agentes · Edição de projeto 0.1 · 10 de dezembro de 2026**

Como transformar uma demanda em uma mudança que outra pessoa consegue verificar, integrar, operar e modificar depois? Este livro em português brasileiro estuda o processo de desenvolver software com agentes. O produto pode ser inteiramente determinístico.

**[Baixar o livro em HTML](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.1.0/handbook-html.zip)** · [Guia de leitura](book/index.qmd) · [Plano editorial](ESTRUTURA.md) · [Verificações](VERIFICACAO.md)

A edição inicial contém a pesquisa comentada, a proposta de **8 partes e 24 capítulos**, um capítulo piloto, **12 laboratórios propostos, dos quais 3 executáveis**, e o desenho de **2 futuras skills**. As sinopses orientam a redação dos próximos capítulos. As skills ainda não estão instaláveis.

| Para começar | Onde ir |
|---|---|
| Entender a mudança no trabalho do engenheiro | [Capítulo piloto](book/piloto.qmd) e [evidência empírica](book/pesquisa.qmd) |
| Estudar os modelos de fábrica | [Comparação das abordagens](book/fabricas.qmd) e [cinco repositórios](book/leitura.qmd) |
| Praticar sem credenciais | [Guia dos laboratórios](labs/README.md) e [primeiro caso](laboratorio/README.md) |
| Planejar o uso no trabalho | [Propostas de skills](skills/README.md) e [ensaio de campo](book/campo.qmd) |
| Auditar as escolhas editoriais | [Fontes e limites](book/referencias.qmd) e [critérios de evolução](ESTRUTURA.md) |

## Relação com os outros projetos

O `vallio-work-agents` fornece o ambiente de trabalho e a separação de contextos. O [Agent Engineering Handbook](https://github.com/caiosainvallio/agent-engineering-handbook) ensina a construir e avaliar agentes como produto. Aqui estudamos a equipe que entrega a mudança. Quando o produto também contém agentes, as duas avaliações se encontram.

Seguimos a organização do primeiro livro em Quarto, com navegação temática, exercícios locais, contraprovas, material para download e registro de verificação. Esta é uma síntese independente, sem vínculo editorial com os cursos, empresas ou autores estudados.

## Ler e reproduzir

No pacote HTML, extraia o arquivo inteiro e abra `index.html`. Para busca e navegação completas, sirva a pasta extraída com `python3 -m http.server 8000 --bind 127.0.0.1` e abra [localhost](http://127.0.0.1:8000/).

No repositório, use Python 3.11+, base de fusos IANA e Make. A renderização requer também Quarto CLI (testado com 1.6.40).

```sh
make check
make build
make preview
```

O HTML fica em `book/_book/`. A integração contínua compila e empacota o livro. O site público permanece desativado. O material usa dados sintéticos. Consulte o [caderno inicial](caderno-inicial.md) para a exploração que antecedeu a proposta e o [programa original](programa.md) para a trilha curta de seis encontros.
