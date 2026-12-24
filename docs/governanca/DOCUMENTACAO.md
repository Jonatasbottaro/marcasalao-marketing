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
| Estado técnico consolidado | `docs/contexto/ESTADO-ATUAL.md` (arquivo vigente; histórico em `ESTADO-ATUAL-HISTORICO.md`) | `contexto_projeto*.md`, devlogs, aceites |
| Prioridades e aceite | `docs/contexto/PROXIMOS-PASSOS.md` (arquivo vigente; histórico em `PROXIMOS-PASSOS-HISTORICO.md`) | checklists operacionais |
| Estados das missões | `docs/governanca/GESTAO-DE-MISSOES.md` | `docs/contexto/HANDOFF.md` e documentos de contexto |
| Inventário documental | `docs/governanca/MAPA-DOCUMENTAL.md` (§19 e Apêndice A da AUD-01/AUD-01.1; histórico em `MAPA-DOCUMENTAL-HISTORICO.md`) | este documento |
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
5. Rodar `python tools/validate_docs.py` (somente leitura), `python tools/tests/test_validate_docs.py`
   e `git diff --check`.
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

## 6. Verificação documental contínua (validador local AUD-01, desacoplado na AUD-01.1)

A AUD-01 (22/12/2026) implementou e a AUD-01.1 desacoplou o verificador **somente leitura**
[`tools/validate_docs.py`](../../tools/validate_docs.py), executável por
`python tools/validate_docs.py` (opcionalmente `--json` e `--root <caminho>`). Ele verifica
regras permanentes, sem depender de número de PR, SHA, data, ID de missão, documento
específico de auditoria ou contagem fixa:

- links Markdown relativos de todos os documentos próprios versionados e referências
  operacionais a arquivos com caminho (`caminho/arquivo`) nos documentos canônicos e pontos
  de entrada, ignorando URLs externas, âncoras e bundles de terceiros (`.agents/`,
  `node_modules/`); exemplos ilustrativos de guias complementares e páginas geradas ficam
  fora dessa checagem de caminho, mas seus links Markdown continuam validados;
- existência e conteúdo mínimo dos pontos de entrada obrigatórios (`AGENTS.md`, `CLAUDE.md`,
  `README.md`, `WORKFLOW.md`, `docs/README.md`, `docs/INICIO-AQUI.md`,
  `docs/contexto/{README,ESTADO-ATUAL,HANDOFF,PROXIMOS-PASSOS,CONTINUIDADE-ENTRE-IDES}.md`,
  `docs/governanca/{DOCUMENTACAO,MAPA-DOCUMENTAL,GESTAO-DE-MISSOES,CI-E-PRS}.md`,
  `docs/designs/{README,SITEMAP,GUIA-EGM}.md`) e referência ao protocolo de continuidade a
  partir das entradas de IDE e hubs;
- integridade do inventário: toda seção numerada do mapa é única, todas as classes
  obrigatórias aparecem, as contagens da seção 19.2 batem com o Apêndice A e todo `.md`
  próprio versionado aparece exatamente uma vez no Apêndice A com classe válida — divergência
  entre inventário e arquivos reais (documento novo não inventariado ou linha para arquivo
  inexistente) reprova;
- ausência de autorreferência e de ciclo no grafo fonte → derivado declarado na seção 1 de
  `DOCUMENTACAO.md`;
- ausência de caminho absoluto de máquina nas zonas vivas dos pontos de entrada/estado
  (`AGENTS.md` é isento por documentar exemplos históricos da própria regra), de segredos
  óbvios nos documentos vivos e de retomada por `execution-state.json` (que não é aceito
  como ponto de partida);
- coerência do registro de missões de `GESTAO-DE-MISSOES.md` §3: estados válidos, sem linhas
  duplicadas conflitantes e sem missão que não esteja `EM_EXECUCAO` sendo apresentada como
  ativa/em execução nos documentos vivos. Novas missões, mudanças legítimas de estado, novos
  PRs, novos SHAs e novas datas são aceitos sem alteração do validador;
- isenção histórica por classe (`HISTORICO`, `DESATUALIZADO`, `CONFLITANTE`, `DUPLICADO`) ou
  por um marcador genérico opcional `<!-- FIM-DO-ESTADO-VIGENTE -->` (qualquer comentário
  HTML que contenha `FIM-DO-ESTADO-VIGENTE`); o marcador não é obrigatório e os arquivos
  vivos atuais já contêm apenas a zona vigente.

Os testes sintéticos em [`tools/tests/test_validate_docs.py`](../../tools/tests/test_validate_docs.py)
cobrem dez cenários (documento vivo válido, documento obrigatório ausente, link quebrado,
missão encerrada mostrada como ativa, referência histórica legítima, mudança legítima de
missão, atualização legítima de SHA, PR novo após os existentes, documento novo
inventariado e divergência inventário × arquivos reais). Rodar:
`python tools/tests/test_validate_docs.py`.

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