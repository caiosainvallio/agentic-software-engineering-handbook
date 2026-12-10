# L10 · Expor, interromper, recuperar e aprender

A bancada local grava respostas fictícias. Uma venda e um estorno podem retornar inteiros válidos com consequências econômicas diferentes. Trabalhe na raiz da prática com Python 3.11+ e SQLite. Os programas executam módulos de confiança. Nenhuma ação alcança produção.

## Implemente a decisão

Copie [starter.py](starter.py) e implemente `decidir(s)`. O [controlador](ensaio.py) entrega contagens cumulativas. Interrompa (`interromper`) diante de erro técnico, divergência monetária, controle ruim ou telemetria indisponível. Com menos de quatro pares ou sem estorno explícito em reais, aguarde (`aguardar`). Caso contrário libere somente a avaliação da etapa seguinte (`avancar`). A recusa `reter` por integridade pertence ao controlador e precede a política.

Antes de consultar a [referência](solution.py), faça uma previsão para os onze modos. Registre primeira decisão, número de entregas e ação posterior permitida.

```sh
python3 labs/operacao/check.py labs/operacao/starter.py
python3 labs/operacao/check.py labs/operacao/solution.py --guardar casos-operacao
```

Troque o caminho pela sua política. O [verificador](check.py) termina em 1 para a intenção inicial (4/11) e em 0 para a referência (11/11). Ele confere decisões intermediárias, versões, volumes, sondas e a carteira do incidente após duas recuperações. As três recusas de integridade são comuns às duas políticas.

| Modos | Observação esperada na referência |
|---|---|
| `bytes`, `ambiente`, `revisao` | Reter antes da primeira entrega |
| `curta`, `sem-estorno` | Aguardar com oito ou dezesseis entregas |
| `saudavel` | Avançar após quatro pares válidos |
| `precoce`, `controle-ruim`, `sem-sinal`, `excecao` | Interromper após o primeiro lote |
| `incidente` | Interromper após o quarto lote e investigar a carteira |

## Assuma o incidente antes da recuperação automática do verificador

Use uma pasta inexistente. A primeira linha pode receber `--modo` para variar a história. Execute a recuperação abaixo no modo padrão.

```sh
python3 labs/operacao/ensaio.py turno --politica labs/operacao/solution.py
python3 labs/operacao/ensaio.py turno --ler
python3 labs/operacao/ensaio.py turno --recuperar
python3 labs/operacao/ensaio.py turno --recuperar
python3 labs/operacao/ensaio.py turno --ler
python3 labs/operacao/regressao.py labs/operacao/candidata.py
python3 labs/operacao/regressao.py pedidos/leitura.py
```

Compare o manifesto ao diário. Consulte `entregas`, `reparos` e a visão `carteira` em `operacao.sqlite`. Preserve o original. A recuperação da referência acrescenta um reparo e a repetição acrescenta zero. A [regressão](regressao.py) deve reprovar a candidata e aceitar a estável. O relógio é lógico. A sombra não grava entrega. O teste de retorno usa uma sonda local e a interface de leitura em centavos. Não há servidores, credenciais, replicação ou consumidores externos.

**Entregue** um parecer de exposição, uma comunicação de contenção, a leitura posterior e uma ação preventiva com responsável. Use a [ficha](ficha.md) e a [oficina](../../book/plantao.qmd).

Execute `python3 labs/operacao/consumidor.py turno` antes e depois do reparo. O mesmo [cliente CSV](consumidor.py) conhece apenas a interface original da carteira. Compare cada identificador.
