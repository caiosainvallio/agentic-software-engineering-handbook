# Agenda de editais

Aplicação de referência das partes II e V. Na raiz do pacote, execute `python3 -m agenda` e abra [a consulta local](http://127.0.0.1:8765/). Pare com Ctrl+C. Para mudar o relógio, reinicie com `python3 -m agenda --agora 2026-05-13T03:00:00+00:00`. Para outra porta, use `--porta 8766`.

A tela inicia em Acompanhar. Use Mostrar, Aplicar e Exportar. Antes da meia-noite local, espere Z, S e F. Depois, S e F. Em Todos, os cinco registros originais continuam disponíveis. A exportação vazia preserva o cabeçalho. O relógio é fixo durante a sessão. Voltar a uma data passada recalcula prazos sobre o mesmo cadastro. Não há reconstrução de versões anteriores.

Consulte o [contrato](CONTRATO.md), a [entrevista](../labs/descoberta/README.md), o [defeito na tela](../labs/implementacao/README.md) e a [oficina de revisão](../labs/revisao/README.md). Execute `python3 -m unittest discover -s tests -v` na raiz. Para o teste opcional no Chrome, com Node e Playwright disponíveis, execute `node scripts/agenda.cjs`.

O servidor aceita apenas a demonstração local com dados fictícios e identificadores controlados. Não há autenticação, armazenamento persistente, integração com editais reais ou tratamento de planilhas com conteúdo arbitrário. Não use dados reais. A opção `--tela` executa código com a autoridade da sessão. Forneça apenas arquivos de confiança.
