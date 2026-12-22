# Política de manutenção documental

Regras obrigatórias para criar, editar e aposentar documentação neste repositório.
Aplicam-se a qualquer agente ou pessoa, em qualquer estação. O contrato operacional geral
continua em [AGENTS.md](../../AGENTS.md); esta política trata apenas de documentação.

## 1. Fontes de verdade por assunto

| Assunto | Fonte de verdade | Documentos derivados |
| --- | --- | --- |
| Regras de operação, autorização, armazenamento | `AGENTS.md` | resumos em `README.md`, `WORKFLOW.md`, `CLAUDE.md`, templates |
| Comportamento executável | código + schemas + testes do commit consultado | guias e READMEs técnicos |
| Retomada entre IDEs e estações | `docs/contexto/CONTINUIDADE-ENTRE-IDES.md` | `docs/INICIO-AQUI.md`, entradas de IDE (`CLAUDE.md`, etc.) |
| Estado técnico consolidado | `docs/contexto/ESTADO-ATUAL.md` (topo vigente; abaixo do marcador é histórico) | `contexto_projeto*.md`, devlogs, aceites |
| Prioridades e aceite | `docs/contexto/PROXIMOS-PASSOS.md` (topo vigente) | checklists operacionais |
| Estados das missões | `docs/governanca/GESTAO-DE-MISSOES.md` | `docs/contexto/HANDOFF.md` e tops de contexto |
| Inventário documental | `docs/governanca/MAPA-DOCUMENTAL.md` (inclui Apêndice A da AUD-01) | este documento |
| Arquitetura da fábrica | `docs/arquitetura-fabrica.md` | `README.md` raiz, guia do titular |
| Operação do Studio | `tools/produce/README.md` | `README.md` raiz |
| Conteúdo editorial de campanha | documentos da própria campanha (`00-briefings/`, `02-hooks/`, `03-roteiros/`, `04-legendas/`) | nenhum resumo externo substitui o registro da campanha |
| Métricas e resultados | execução identificada por data + SHA + comando + fonte | relatórios e portal |

Um documento derivado **nunca** contradiz a fonte de verdade silenciosamente: ou reflete o
valor verificado, ou marca explicitamente a divergência como pendência.

## 2. Antes de escrever

1. Conferir base: branch, HEAD completo, `git status --short`, worktrees e sessões
   concorrentes. Se outra sessão estiver editando o mesmo documento, interromper e pedir
   coordenação — não sobrescrever.
2. Identificar quais documentos a mudança afeta (use
   [MAPA-DOCUMENTAL.md](MAPA-DOCUMENTAL.md) e busca por links/referências em código, testes,
   workflows e templates).
3. Registrar a base de verificação (SHA + data) no cabeçalho do documento alterado.

## 3. Durante a mudança

- Separar rigorosamente: **confirmado por código** · **descrito por documentação** ·
  **resultado histórico de execução** · **hipótese** · **não verificado**.
- Não declarar testes aprovados sem execução; não tratar contagem de `def test` como
  `testsRun`; não assumir que uma ferramenta cumpre um invariante só porque ele está escrito
  em `AGENTS.md`.
- Toda informação dinâmica importante (contagens, gates, lentes, flags, geometrias,
  políticas) carrega: fonte, data de verificação, commit/referência, método de confirmação e
  limitações.
- Preservar evidências: hashes, logs, capturas e manifestos não são reescritos para
  "consertar" um resultado antigo.
- Se a implementação contrariar uma regra: registrar a divergência no backlog
  (`docs/contexto/PROXIMOS-PASSOS.md`), **manter a regra vigente** e não reescrevê-la para
  legitimar o defeito.
- Se houver contradição de autorização entre documentos: documentar os escopos conhecidos,
  não ampliar permissões e pedir decisão ao titular.

## 4. Ao terminar

1. Atualizar `ESTADO-ATUAL.md` e `PROXIMOS-PASSOS.md` quando o estado ou a próxima tarefa
   mudarem; atualizar o guia específico afetado.
2. Registrar testes **executados** e **não executados**, com data/SHA/comando/fonte.
3. Produzir handoff em `docs/contexto/HANDOFF.md` (base, mudanças, validações reais,
   pendências, próxima ação segura).
4. Conferir links relativos e contagens dos documentos tocados; conferir que nenhum caminho
   absoluto de máquina foi introduzido (usar `<RAIZ>` ou formulação estrutural).
5. Rodar `python tools/validate_docs.py` (somente leitura) e `git diff --check`.
6. Não afirmar integração de PR/branch antes de verificá-la no Git (ancestralidade ou merge
   observado); referência local de `origin/main` pode estar desatualizada.
7. Cumprir o handoff de armazenamento de `AGENTS.md`, incluindo a confirmação textual de
   contenção em `<RAIZ>`.

## 5. Histórico, duplicação e aposentadoria

- **Classificação oficial:** todo `.md` próprio versionado tem classe no Apêndice A do
  [MAPA-DOCUMENTAL.md](MAPA-DOCUMENTAL.md): `CANONICO`, `COMPLEMENTAR`, `HISTORICO`,
  `DESATUALIZADO`, `DUPLICADO`, `CONFLITANTE`, `REFERENCIA_TECNICA` ou
  `PENDENTE_DE_REVISAO`. Documento duvidoso não é apagado nem declarado canônico por
  suposição: fica marcado como pendência.
- **Não apagar** documentos históricos. Marcar como histórico no cabeçalho, indicar período
  / branch / commit a que se referem e apontar para a fonte vigente.
- Resultados históricos (contagens de testes, runs de CI, aceites) permanecem com sua data
  e SHA originais; correções vão em nota aditiva, nunca por reescrita retroativa.
- Duplicação desnecessária vira **resumo + link** para a fonte canônica; decisões e contexto
  exclusivos são preservados no documento original ou movidos com rastreabilidade.
- Antes de mover um documento: localizar links Markdown, referências em código/testes/
  workflows/templates, links relativos internos e âncoras. **Se houver consumidor de código
  dependente do caminho, manter o arquivo no caminho atual** e documentar a dependência;
  não editar o consumidor sem autorização própria.
- Não mover evidências nem materiais de campanha apenas para limpeza visual.
- Arquivos gerados (`05-review-portal/*`, `04-legendas/calendario-editorial.*`,
  `04-legendas/matriz-utm-consolidada.csv`, `02-reels-shorts/deliveries/factory-report.json`,
  manifests de entrega) só mudam pelo seu gerador; editar à mão cria divergência de hash.
- Bundles de terceiros em `.agents/` não são reorganizados por tarefas de documentação.

## 6. Verificação documental contínua (validador local implementado na AUD-01)

A AUD-01 (22/12/2026) implementou o verificador **somente leitura**
[`tools/validate_docs.py`](../../tools/validate_docs.py), executável por
`python tools/validate_docs.py` (opcionalmente `--json`). Ele verifica:

- links Markdown relativos de todos os documentos próprios versionados e referências
  operacionais a arquivos com caminho (`caminho/arquivo`) nos documentos canônicos e pontos
  de entrada, ignorando URLs externas, âncoras e bundles de terceiros (`.agents/`,
  `node_modules/`); exemplos ilustrativos de guias complementares e páginas geradas ficam
  fora dessa checagem de caminho, mas seus links Markdown continuam validados;
- existência dos pontos de entrada obrigatórios (`AGENTS.md`, `CLAUDE.md`, `README.md`,
  `WORKFLOW.md`, `docs/README.md`, `docs/contexto/{README,ESTADO-ATUAL,HANDOFF,PROXIMOS-PASSOS,CONTINUIDADE-ENTRE-IDES}.md`,
  `docs/governanca/{DOCUMENTACAO,MAPA-DOCUMENTAL,GESTAO-DE-MISSOES}.md`,
  `docs/designs/{README,SITEMAP,GUIA-EGM}.md`);
- integridade do inventário: toda seção numerada do mapa é única, todas as classes
  obrigatórias aparecem e todo `.md` próprio versionado aparece exatamente uma vez no
  Apêndice A com classe válida;
- ausência de autorreferência e de ciclo no grafo fonte → derivado declarado na seção 1;
- ausência de caminho absoluto de máquina nas zonas vivas dos pontos de entrada/estado
  (`AGENTS.md` é isento por documentar exemplos históricos da própria regra) e de segredos
  óbvios nos documentos vivos;
- afirmações vivas conhecidas como superadas (por exemplo, PR #80 tratada como Draft, PR #79
  como não mesclada, MASTER 03A marcada como ativa em zona vigente, `execution-state.json`
  como ponto de retomada ou protocolo HF-004 antigo apresentado como atual). Zonas
  históricas são isentas: seções abaixo do marcador `<!-- AUD-01: FIM-DO-ESTADO-VIGENTE -->`
  e documentos classificados como `HISTORICO`/`DESATUALIZADO`/`CONFLITANTE`/`DUPLICADO` no
  Apêndice A, e adendos datados preservados.

O validador **não** faz parte de workflow de CI (decisão futura do titular), **não**
reproduz/executa render, suíte audiovisual ou chamada externa, e **não** grava hashes
próprios nem altera arquivos. A verificação de formatação (`git diff --check`) continua
obrigatória. Contagens publicadas (tenants, campanhas, módulos, gates) continuam conferidas
manualmente contra o código na base indicada, conforme a seção 4.

## 7. Estações e sincronização

- Alinhamento entre estações exclusivamente por Git (fetch/pull autorizados por tarefa;
  commit/push exigem autorização própria).
- `.workspace/`, aprovações (`aprovacoes-titular.json`), bundles e mídia local são **por
  estação**; documentos que dependem deles devem declarar essa limitação.
- Não prometer sincronização automática de nada que viva fora da árvore versionada.