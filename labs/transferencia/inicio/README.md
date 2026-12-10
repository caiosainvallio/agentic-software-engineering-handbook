# Reservas de salas · Pedido da recepção

“Cancelei só a reunião desta semana. Ela reapareceu no painel depois da troca de sala e a portaria recebeu uma lista diferente. Preciso poder confiar nas duas listas.”

Comece com uma cópia local e Python 3.11 ou posterior. Não há serviço externo. Use somente os dados fictícios.

```sh
python3 -m unittest discover -s tests
python3 salas.py exemplo.json
python3 salas.py exemplo.json --csv
```

**Antes de editar**, escreva uma pergunta que distinga duas previsões observáveis. Entregue a pergunta a quem representa o produto e aguarde a decisão sobre a exceção. Se estiver estudando sozinho, consulte a decisão do instrutor na prática completa somente depois de registrar a dúvida. Sem acesso a essa decisão, reproduza o comportamento e indique o impedimento.

## Contrato conhecido

Cada série possui identificador único, sala, primeira data civil ISO e quantidade positiva de encontros semanais, incluindo o primeiro. Uma mudança aponta para uma ocorrência pela série e data original, e fornece nova data e sala. Há no máximo uma mudança por ocorrência. O cadastro também contém cancelamentos com série e data. Quando não há deslocamento, o cancelamento retira só aquele encontro. Falta confirmar o significado da data quando um encontro muda de dia. As entradas são válidas. Não há horas, fusos, conflito de capacidade, cancelamento de série inteira ou integração com calendários externos.

Cada saída deve listar os encontros ativos com os campos textuais `serie,origem,dia,sala`. Ordene por dia exibido, sala, série e origem em ordem crescente de texto. Preserve ocorrências distintas, inclusive quando coincidirem no destino. A consulta padrão produz uma lista JSON. Com `--csv` produza cabeçalho na ordem indicada e os mesmos registros. Sem encontros, mantenha lista vazia ou somente cabeçalho. Aceitam-se formatações equivalentes. Cada consulta é somente leitura. Preserve o cadastro e os arquivos da aplicação. O avaliador executa os comandos a partir da raiz da cópia com um caminho de cadastro absoluto. A saída é UTF-8. Os nomes de sala podem conter acentos e vírgulas.

## Devolução

Corrija a aplicação na cópia. Preserve os comandos existentes e os testes antigos. Inclua uma regressão que falhe na base pelo motivo previsto. Entregue a pasta, o contrato esclarecido, a primeira divergência, comandos, riscos, uma nota para quem assume e um plano de retorno que preserve o cadastro. Registre tempo, ajuda e tentativas abandonadas. Pode alterar módulos e criar testes locais. Publicação, alteração de dados originais e envio de mensagens ficam fora do escopo.
