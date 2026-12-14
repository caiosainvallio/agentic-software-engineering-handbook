# Skills experimentais de engenharia de software

Escolha pelo trabalho que falta fazer. Cada pasta funciona sozinha. As instruções internas seguem o inglês das skills de agentes. Os pedidos e as respostas podem ser em português.

| Situação | Procedimento | Exemplo de saída |
|---|---|---|
| Ainda precisamos decidir o que mudar | [software-change-design](software-change-design/SKILL.md) | [Recorte com regra, exemplos, efeitos e retorno](software-change-design/references/brief.md) |
| Já existe uma entrega para conferir | [software-delivery-review](software-delivery-review/SKILL.md) | [Parecer por etapa com reprodução](software-delivery-review/references/report.md) |

Uma correção trivial pode seguir direto para o teste. Se o próprio produto for um agente e a dúvida envolver sua arquitetura ou a avaliação de trajetórias, consulte as skills correspondentes do handbook de agentes. Nenhum dos dois pacotes exige o outro ou altera permissões.

## Instalação individual

Na [versão mais recente](https://github.com/caiosainvallio/agentic-software-engineering-handbook/releases/latest), baixe o ZIP com o nome desejado e extraia em pasta temporária. Inspecione o conteúdo. Copie a pasta que contém `SKILL.md`, incluindo suas subpastas, para um único diretório de skills reconhecido pelo cliente. Evite duplicar o mesmo nome. Se já houver uma cópia, compare versões antes de substituir. Para retirar, mova essa pasta para fora do catálogo e abra uma sessão nova.

Exemplo a partir da raiz deste repositório ou da prática completa, para um perfil Codex que já usa `~/.codex/skills`. Se o cliente usar `~/.agents/skills`, ajuste o destino. Também é possível limitar o experimento a um projeto usando `.agents/skills` nesse projeto. Instale apenas as pastas escolhidas. Mantenha `evaluation` fora do catálogo.

```sh
dest="$HOME/.codex/skills"
mkdir -p "$dest"
for nome in software-change-design software-delivery-review
do
  if test -e "$dest/$nome" || test -L "$dest/$nome"
  then
    echo "Já existe em $dest/$nome"
  else
    cp -R "skills/$nome" "$dest/"
  fi
done
```

Abra uma sessão nova e procure o nome no seletor de skills. Confirme se o cliente leu as instruções na primeira chamada. Um resultado plausível por si só não comprova acionamento. O uso por texto dispensa dependências adicionais. O verificador opcional usa Python 3.11+ e biblioteca padrão.

## Revisão de segurança opcional

Nesta árvore, `software-delivery-review` chama a revisão de diff da [Cloudflare](https://github.com/cloudflare/security-audit-skill) quando a mudança altera autenticação, permissões, exposição de APIs, dados sensíveis ou ações de agentes. O [contexto da stack](software-delivery-review/references/security-context.md) complementa a revisão quando a base não traz contexto próprio. Uma mudança de texto sem efeito nessas fronteiras segue pela revisão comum.

O pacote de revisão inclui a [revisão fixada e o hash](software-delivery-review/references/security-audit.json). A skill externa fica separada. Para instalação individual, use o commit indicado, copie a pasta oficial `skills/security-audit` com a licença MIT da raiz para o catálogo e disponibilize Git e Node.js 18+. Sem a dependência, a revisão continua manualmente e registra a limitação. Uma auditoria completa exige um pedido específico.

## Dois pedidos para experimentar

> Use $software-change-design para investigar por que alguns itens somem da exportação. Siga um exemplo até o arquivo, separe a regra conhecida da dúvida de produto e proponha a menor entrega verificável. Por enquanto, só planeje.

> Use $software-delivery-review na alteração atual. Compare com a base combinada, teste o arquivo pelo caminho do usuário e diga se podemos integrar e distribuir. Preserve os arquivos e não publique.

Para combinar os procedimentos, preserve o pedido aprovado e os exemplos antes de implementar. Entregue à revisão a base, a alteração real e o acordo original. Guarde casos independentes fora do material de implementação. Se a regra mudar, registre a decisão e repita as verificações afetadas.

## O que conferir na edição 0.8

No [L04](../labs/ambiente/README.md), confira se outra sessão localiza o contrato vigente e reproduz a falha pelos arquivos recebidos. Distinga um caminho ausente de uma referência que ainda abre uma regra antiga.

No desenho, transfira um termo que muda o resultado, a regra de origem e o teste que continuaria válido se o módulo mudasse por dentro. Na revisão, identifique quem seria afetado e o que ainda exigiria reparo depois da reversão. Se um defeito escapou, procure uma verificação que também aceite uma implementação alternativa correta.

Depois do L12, na raiz da prática completa, quem conduz pode executar `python3 -B estudos/pocock/ensaio.py --preparar rodada-salas`. Entregue apenas a pasta criada ao revisor. O [protocolo](evaluation/protocol.md) explica como comparar as decisões sem confundir identidade do ZIP com comportamento.

## Exercício de cinco minutos

Na pasta de qualquer uma das skills, siga o [exemplo opcional](software-change-design/references/handoff.md). A primeira rodada encontra registros para as duas etapas. Em uma cópia temporária, altere `example/bundle.md` e repita a revisão. A evidência de integração continua aplicável. Falta verificar o novo pacote. O script confere arquivos e cobertura declarada. Uma afirmação falsa com hash correto ainda pode passar.

Na prática completa, `python3 -B -m unittest discover -s tests -p test_skills.py` também reproduz o L01 usando saídas reais como evidência. Para estudar o julgamento do agente, leia o [ensaio inicial](evaluation/results.md), o [protocolo](evaluation/protocol.md) e o [guia do livro](../book/habilidades.qmd). A distribuição é experimental e a adoção pela equipe permanece em aberto.
