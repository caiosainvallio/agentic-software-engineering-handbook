# L03 · A data ganhou hora e fuso

A Agenda original permanece em D1. O ensaio cria uma cópia SQLite com os mesmos cinco registros. A decisão fictícia D2 autoriza um horário por instituição. O instante de encerramento é exclusivo. Às 17h exatas já venceu. A data civil antiga continua inclusiva em São Paulo.

**Tarefa.** Corrija uma cópia de [starter.py](starter.py). Preserve as duas funções. Leia o [contrato de transição](D2.md). Preveja os resultados antes de abrir a [solução](solution.py).

```sh
python3 labs/migracao/check.py labs/migracao/starter.py
python3 labs/migracao/check.py labs/migracao/solution.py --guardar ensaio-novo
```

Na raiz do pacote, a primeira tentativa termina em 1. A segunda termina em 0. A pasta precisa ser nova. Sem a opção, as bases são temporárias. O [ensaio](check.py) aplica duas vezes a expansão, confirma os registros antigos, grava H em `agenda.sqlite` e reabre as cópias `antes.sqlite` e `depois.sqlite`. Confira também `restaurada.sqlite`, recuperada de `depois.sqlite`. Ela conserva H e permite testar a ponte no instante crítico. Execute apenas módulos de confiança.

**Entregue** a matriz de leitores e dados, o primeiro instante que demonstra quebra, o que pode ser restaurado e a condição para retirar o leitor antigo. Consulte as cópias com Python. Não edite o acervo da Agenda. A migração didática pressupõe um único escritor durante a transição e não mede indisponibilidade em carga real.

```sh
python3 -c "import sqlite3; print(sqlite3.connect('file:ensaio-novo/depois.sqlite?mode=ro',uri=True).execute('select * from editais order by rowid').fetchall())"
```

**Contraprova.** Tente classificar H pela projeção antiga. Ela responde que ainda há prazo no instante em que a instituição já fechou. Desligar a escrita nova e preservar a ponte de leitura permite consultar todos os seis registros. Restaurar apenas a cópia anterior deixa H de fora. A janela de retorno depende dos dados gravados.
