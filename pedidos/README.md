# Pedidos e faturamento

Na raiz do pacote completo, escolha nomes novos para base e rastro. Use Python 3.11+.

```sh
python3 -m pedidos criar carteira.sqlite --formato misto
python3 -m pedidos inspecionar carteira.sqlite
python3 -m pedidos exportar carteira.sqlite --execucao rodada-1 --rastro rodada-1.json
```

A referência produz 12, 1200, 375 e −200 centavos nessa ordem. O mesmo cadastro em formato antigo representa os mesmos valores. O programa grava a amostra em SQLite e lê a base em modo somente leitura nas consultas. Use caminhos descartáveis. Não há serviço externo. O rastro contém valores fictícios e serve para comparar a primeira conversão divergente.

O [contrato](CONTRATO.md) fixa a fronteira. Veja a [decisão arquitetural](ADR-001.md), a [matriz do L06](../labs/integracao/README.md), o [ensaio de contexto](../labs/ambiente/README.md) e a [oficina de autoridade](../labs/autoridade/README.md).
