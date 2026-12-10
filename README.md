# Agentic Software Engineering Handbook

**Engenharia de software com agentes · Edição 0.4 · 10 de dezembro de 2026**

Uma sessão foi interrompida. O destino já recebeu a entrega? Duas propostas passaram nos testes. Podem entrar juntas? A versão anterior voltou a atender pedidos. Quem corrige os relatórios emitidos durante o incidente?

**[Livro em HTML](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.4.0/handbook-html.zip)** · [Prática completa](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.4.0/pratica.zip) · [Desafio de Pedidos](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.4.0/pedidos.zip) · [Desafio da Agenda](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/download/v0.4.0/desafio.zip) · [Verificações](VERIFICACAO.md)

## Três percursos

- **[Troca de plantão](book/plantao.qmd)** reúne as partes VI e VII. Use a prática completa, incluindo a [ficha de passagem](labs/operacao/ficha.md). Interrompa um processo, recupere o recibo, limite a exposição e comprove o reparo com o cliente CSV.
- **[Manutenção de um sistema existente](book/manutencao.qmd)** reúne as partes III e IV. Para investigar sem conhecer a solução, entregue apenas o desafio de Pedidos a quem vai corrigir. Reserve o pacote completo para quem conduz. A oficina passa por uma migração em cópia da Agenda e termina conferindo a gravação de uma prévia em um destino simulado.
- **[Primeira entrega](book/oficina.qmd)** reúne as partes II e V. Comece com uma entrevista simulada, escreva um contrato, corrija a consulta da Agenda e revise três propostas de código.

| Parte desenvolvida | Capítulos |
|---|---|
| II · Produto e especificação | [4. Descoberta](book/produto.qmd) · [5. Exemplos](book/contratos.qmd) · [6. Fatias](book/fatias.qmd) |
| III · Arquitetura e evolução | [7. Leitura de legado](book/arquitetura.qmd) · [8. Fronteiras e decisões](book/fronteiras.qmd) · [9. Migração e retorno](book/migracao.qmd) |
| IV · Ambiente e contexto | [10. Conhecimento do repositório](book/ambiente.qmd) · [11. Reprodução](book/reproducao.qmd) · [12. Ferramentas e autoridade](book/autoridade.qmd) |
| V · Implementação e verificação | [13. Implementação](book/verificacao.qmd) · [14. Aceite](book/piloto.qmd) · [15. Revisão](book/revisao.qmd) |
| VI · Coordenação e autonomia | [16. Delegação](book/coordenacao.qmd) · [17. Integração](book/integracao.qmd) · [18. Retomada](book/retomada.qmd) |
| VII · Entrega e operação | [19. Integridade](book/integridade.qmd) · [20. Exposição gradual](book/operacao.qmd) · [21. Incidentes](book/incidentes.qmd) |

O [programa editorial](ESTRUTURA.md) tem 18 de 24 capítulos desenvolvidos e [11 de 12 laboratórios](labs/README.md) executáveis. As [duas skills](skills/README.md) seguem em estudo.

## Reproduzir os exercícios

Na raiz do pacote completo ou do repositório, use Python 3.11+ com SQLite e dados de fusos IANA. Os verificadores executam código local de confiança. O primeiro comando reproduz os nove controles da troca de plantão, incluindo falhas esperadas. Os seguintes cruzam versões de [Pedidos](pedidos/README.md) e reproduzem os 16 controles da oficina de manutenção.

```sh
python3 scripts/operacao.py
python3 labs/integracao/matriz.py
python3 scripts/manutencao.py
```

## Experimentar a Agenda

Extraia o pacote completo ou use o repositório. Na raiz, com Python 3.11+, base IANA e acesso a portas de loopback, execute `python3 -m agenda`. Abra [a consulta local](http://127.0.0.1:8765/). Para encerrar o processo, use Ctrl+C. Veja a [aplicação](agenda/README.md) e o [contrato](agenda/CONTRATO.md). Para uma tentativa sem gabarito, entregue apenas o desafio a quem vai implementar. Os verificadores executam código local de confiança.

## Ler e reproduzir

Extraia o ZIP do livro inteiro e abra `index.html`. Para usar a busca, sirva a pasta extraída com `python3 -m http.server 8000 --bind 127.0.0.1` e abra [localhost](http://127.0.0.1:8000/).

Com Make, `make check` monta e testa os pacotes de prática. `make build` também renderiza com Quarto CLI (testado com 1.6.40), confere o HTML e gera `dist/handbook-html.zip`. `make preview` compila e abre um servidor local na porta 8000. Os ensaios opcionais de navegador estão no [registro](VERIFICACAO.md). A integração contínua compila o livro no GitHub. Não há publicação pública automática.

## Pesquisa e relação com os outros projetos

O `vallio-work-agents` fornece o ambiente de trabalho e a separação de contextos. O [Agent Engineering Handbook](https://github.com/caiosainvallio/agent-engineering-handbook) trata dos agentes como produto. Aqui estudamos a equipe que entrega a mudança. A síntese é independente, sem vínculo editorial com as instituições estudadas.

Consulte a [pesquisa](book/pesquisa.qmd), os [modelos de fábrica](book/fabricas.qmd), a [leitura dos cinco repositórios](book/leitura.qmd), as [referências](book/referencias.qmd) e o [caderno inicial](caderno-inicial.md).
