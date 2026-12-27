# Agentic Software Engineering Handbook

[Verificações do lote](VERIFICACAO.md) · [Coordenação](book/coordenacao.qmd) · [Ensaio de integração](labs/integracao/README.md)

**[Ler o handbook online](https://caiosainvallio.github.io/agentic-software-engineering-handbook/)** · [Escolher um tema](https://caiosainvallio.github.io/agentic-software-engineering-handbook/temas.html) · [Laboratórios](https://caiosainvallio.github.io/agentic-software-engineering-handbook/laboratorios.html) · [Skills](https://caiosainvallio.github.io/agentic-software-engineering-handbook/habilidades.html)

**Engenharia de software com agentes · Edição 0.8 · 13 de dezembro de 2026**

Quando vale delegar uma mudança de software? Como verificar a entrega e saber se outra pessoa conseguirá mantê-la? O livro acompanha três projetos em oito partes, da sugestão no editor à decisão de adoção pela equipe.

**[Livro em HTML](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest/download/handbook-html.zip)** · [Prática completa](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest/download/pratica.zip) · [Desafio de Pedidos](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest/download/pedidos.zip) · [Desafio da Agenda](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest/download/desafio.zip) · [Desafio de Salas](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest/download/salas.zip) · [Verificações](VERIFICACAO.md)

Para começar do início, leia [Da sugestão à entrega](book/trabalho.qmd). Se você vai participar do L12 sem pistas, abra somente o desafio de Salas antes de consultar a parte VIII ou o pacote completo.

## O que muda na edição 0.8

Uma sessão nova consegue localizar a regra vigente mesmo quando um link aponta para uma instrução antiga? O [capítulo 10](book/ambiente.qmd#icm) apresenta a metodologia ICM. O [L04](labs/ambiente/README.md) compara cinco condições de contexto e inclui uma ficha para testar a retomada. As duas skills ajudam a conferir a regra e a evidência da entrega em outra sessão.

### Da descoberta à revisão

Como fazer uma revisão melhorar a próxima entrega? Acompanhe um termo da [descoberta](book/produto.qmd) à [passagem de contexto](book/ambiente.qmd), teste a interface de um [módulo profundo](book/fronteiras.qmd) e use a [revisão por risco](book/revisao.qmd) para escolher uma regressão. A [oficina de Salas com três pacotes](book/habilidades.qmd) e as duas skills foram preparadas a partir do [estudo da entrevista de Matt Pocock](estudos/pocock/README.md). O estudo contém pistas do L12.

## Quatro percursos

- **[Transferência e adoção](book/transferencia.qmd)** reúne as partes I e VIII. O [L12](labs/transferencia/README.md) propõe uma mudança em reservas recorrentes, manutenção por outro leitor e retorno de versão. Quem conduz dispõe de uma [rubrica](labs/transferencia/ficha.md) e de um [modelo de decisão local](labs/transferencia/decisao-local.md).

- **[Troca de plantão](book/plantao.qmd)** reúne as partes VI e VII. Use a prática completa, incluindo a [ficha de passagem](labs/operacao/ficha.md). Interrompa um processo, recupere o recibo, limite a exposição e comprove o reparo com o cliente CSV.
- **[Manutenção de um sistema existente](book/manutencao.qmd)** reúne as partes III e IV. Para investigar sem conhecer a solução, entregue apenas o desafio de Pedidos a quem vai corrigir. Reserve o pacote completo para quem conduz. A oficina passa por uma migração em cópia da Agenda e termina conferindo a gravação de uma prévia em um destino simulado.
- **[Primeira entrega](book/oficina.qmd)** reúne as partes II e V. Comece com uma entrevista simulada, escreva um contrato, corrija a consulta da Agenda e revise três propostas de código.

| Parte desenvolvida | Capítulos |
|---|---|
| I · Trabalho e delegação | [1. Da sugestão à entrega](book/trabalho.qmd) · [2. Modelos de fábrica](book/modelos.qmd) · [3. Economia](book/economia.qmd) |
| II · Produto e especificação | [4. Descoberta](book/produto.qmd) · [5. Exemplos](book/contratos.qmd) · [6. Fatias](book/fatias.qmd) |
| III · Arquitetura e evolução | [7. Leitura de legado](book/arquitetura.qmd) · [8. Fronteiras e decisões](book/fronteiras.qmd) · [9. Migração e retorno](book/migracao.qmd) |
| IV · Ambiente e contexto | [10. Conhecimento do repositório](book/ambiente.qmd) · [11. Reprodução](book/reproducao.qmd) · [12. Ferramentas e autoridade](book/autoridade.qmd) |
| V · Implementação e verificação | [13. Implementação](book/verificacao.qmd) · [14. Aceite](book/piloto.qmd) · [15. Revisão](book/revisao.qmd) |
| VI · Coordenação e autonomia | [16. Delegação](book/coordenacao.qmd) · [17. Integração](book/integracao.qmd) · [18. Retomada](book/retomada.qmd) |
| VII · Entrega e operação | [19. Integridade](book/integridade.qmd) · [20. Exposição gradual](book/operacao.qmd) · [21. Incidentes](book/incidentes.qmd) |
| VIII · Evidência e adoção | [22. Avaliar o processo](book/adocao.qmd) · [23. Valor e manutenção](book/valor.qmd) · [24. Fábrica local](book/fabrica-local.qmd) |

O [programa editorial](ESTRUTURA.md) tem 24 capítulos, [12 laboratórios executáveis](labs/README.md) e 13 experimentos interativos. A edição 0.8 está publicada e a revisão externa continua em aberto. A avaliação com operadores independentes permanece pendente.

## Duas skills experimentais

- [Desenhar a mudança](skills/software-change-design/SKILL.md) · [Baixar software-change-design](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest/download/software-change-design.zip)
- [Revisar a entrega](skills/software-delivery-review/SKILL.md) · [Baixar software-delivery-review](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest/download/software-delivery-review.zip)

Consulte a [instalação e os exemplos](skills/README.md). Os pacotes são independentes. O [ensaio inicial](skills/evaluation/results.md) registra as decisões observadas e os limites da comparação.

## Reproduzir os exercícios

Na raiz do pacote completo ou do repositório, use Python 3.11+ com SQLite e dados de fusos IANA. Os verificadores executam código local de confiança. Comece pela calibração do L12 e pela análise de pares do L11. Os demais comandos reproduzem a troca de plantão e a manutenção de [Pedidos](pedidos/README.md).

```sh
python3 scripts/transferencia.py
python3 labs/campo/pares.py
python3 scripts/operacao.py
python3 labs/integracao/matriz.py
python3 scripts/manutencao.py
```

## Experimentar a Agenda

Extraia o pacote completo ou use o repositório. Na raiz, com Python 3.11+, base IANA e acesso a portas de loopback, execute `python3 -m agenda`. Abra [a consulta local](http://127.0.0.1:8765/). Para encerrar o processo, use Ctrl+C. Veja a [aplicação](agenda/README.md) e o [contrato](agenda/CONTRATO.md). Para uma tentativa sem gabarito, entregue apenas o desafio a quem vai implementar. Os verificadores executam código local de confiança.

## Ler e reproduzir

Extraia o ZIP do livro inteiro e abra `index.html`. Para usar a busca, sirva a pasta extraída com `python3 -m http.server 8000 --bind 127.0.0.1` e abra [localhost](http://127.0.0.1:8000/).

Com Make, `make check` monta e testa os pacotes de prática. `make build` também renderiza com Quarto CLI (testado com 1.6.40), confere o HTML e gera `dist/handbook-html.zip`. `make preview` compila e abre um servidor local na porta 8000. Os ensaios opcionais de navegador estão no [registro](VERIFICACAO.md).

## Publicar uma versão

O [workflow Livro e publicação](https://github.com/caiosainvallio/agentic-software-engineering-handbook/actions/workflows/book.yml) compila o livro, executa os testes e verifica os downloads em cada pull request e push na `main`. O artefato de conferência fica disponível no Actions. A publicação no Pages e no histórico de versões exige uma execução manual.

1. Revise o commit da `main` e consulte as [versões anteriores](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases).
2. Em **Actions → Livro e publicação → Run workflow**, selecione `main`, informe uma versão estável inédita no formato `vX.Y.Z` e marque **Publicar site e release**. Deixe a opção desmarcada para ensaiar a compilação. Incremente o último número para correções, o segundo para acréscimos compatíveis e o primeiro para mudanças incompatíveis.
3. Confira os jobs de implantação e publicação. O site e os ZIPs vêm da mesma compilação. O fluxo confere o commit e os arquivos no Pages antes de criar a release, depois verifica a tag e os hashes dos downloads.

Para conferir um download, obtenha `SHA256SUMS` e os ZIPs da mesma release e execute `shasum -a 256 -c SHA256SUMS` na pasta dos arquivos. O ZIP `handbook-html.zip` contém o livro e os materiais da edição. As versões dos dois handbooks são independentes.

Se a publicação parar depois da implantação, confira o site, a tag e a lista de releases, inclusive rascunhos. Se o commit ainda for o atual e a versão estiver livre, repita os jobs que falharam. Preserve tags publicadas. Para reverter conteúdo, restaure a versão desejada em uma mudança revisada na `main` e publique com versão superior. A branch `gh-pages`, quando presente, é somente histórica.

## Pesquisa e relação com os outros projetos

O `vallio-work-agents` fornece o ambiente de trabalho e a separação de contextos. O [Agent Engineering Handbook](https://github.com/caiosainvallio/agent-engineering-handbook) trata dos agentes como produto. Aqui estudamos a equipe que entrega a mudança. A síntese é independente, sem vínculo editorial com as instituições estudadas.

Consulte a [pesquisa](book/pesquisa.qmd), os [modelos de fábrica](book/fabricas.qmd), a [leitura dos cinco repositórios](book/leitura.qmd), as [referências](book/referencias.qmd) e o [caderno inicial](caderno-inicial.md).

## Reprodução técnica

O [ensaio offline](evaluation/README.md) fixa as entradas antes de executar as verificações sintéticas e preserva resultados incompletos.
