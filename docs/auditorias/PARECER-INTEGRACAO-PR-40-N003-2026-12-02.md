# Pacote de decisão de integração — PR #40 (N-003A)

Data: 2026-12-02. Branch desta missão: `codex/n003-operational-readiness` (empilhada na head da
#40). Este documento **não** mescla, **não** desemrascada o Draft, **não** faz push na `main` e
**não** autoriza nada dessas ações: ele reúne os fatos necessários para que o titular decida.
Estado do GitHub lido **nesta sessão pela API**, não de memória de sessão anterior.

## 1. Estado verificado

| Campo | Valor lido em 02/12/2026 |
| --- | --- |
| PR | [#40](https://github.com/Jonatasbottaro/marcasalao-marketing/pull/40) — `open`, **`draft: true`**, `merged: false` |
| Head | `577f63ab7cf7249ae35c531dec872d4c03aed101` (`codex/nightly-consolidation-20261130`) |
| Base | `main` @ `f07c1c9aceb3f9f453147dd854c47973b088ba50` |
| `origin/main` atual | `f07c1c9a` — igual à base: **não precisa de rebase** (conferido por `git fetch --prune` + `git rev-parse`) |
| `mergeable_state` | `clean` |
| Dimensão | 18 commits, 28 arquivos, **+2062 / −74** |
| Revisões | **0** (`get_reviews` vazio); 1 comentário; CodeRabbit não revisa Drafts |
| Última atualização | 2026-12-02T03:12:14Z |

## 2. CI no SHA exato da head (não em SHA anterior)

`get_check_runs` para a head `577f63ab` devolve **8 check-runs, todos `completed` / `success`**,
concluídos entre 02:03Z e 03:11Z de 2026-12-02. A leitura foi repetida no fechamento desta missão
(04:53Z) e devolveu os mesmos oito run/job ids, conclusões e horários — não houve novo push na
head da #40 entre as duas consultas:

| Check | Run | Job | Conclusão |
| --- | --- | --- | --- |
| `windows-latest · HyperFrames 0.9.103` | `46791734706` | `143155596628` | success (02:09:33Z) |
| `ubuntu-latest · HyperFrames 0.9.103` | `46791734706` | `143155596103` | success (02:03:13Z) |
| `windows-latest · Astryx Studio Frontend` | `46791734452` | `143155594269` | success (02:04:56Z) |
| `ubuntu-latest · Astryx Studio Frontend` | `46791734452` | `143155594679` | success (02:03:28Z) |
| `windows-latest · render real` | `46791734440` | `143155595271` | success (03:11:09Z) |
| `ubuntu-latest · render real` | `46791734440` | `143155594648` | success (02:37:34Z) |
| `windows-latest · render real` | `46791726673` | `143155572004` | success (03:10:26Z) |
| `ubuntu-latest · render real` | `46791726673` | `143155572390` | success (03:00:15Z) |

Dois runs distintos de `render real` coexistem porque a matriz foi disparada mais de uma vez sobre
a mesma head; nenhum deles falhou. A consulta anterior (`72c870c`) tinha **2 falhas** de Astryx
corrigidas por `577f63a` (`overflow-wrap: anywhere` no painel de detalhes) — ou seja, o verde atual
não é o verde de um SHA anterior, é o da head.

## 3. O que o diff entrega, medido por camada

| Camada | Arquivos | Natureza |
| --- | --- | --- |
| `docs/auditorias/` | 5 | 4 auditorias N-001 novas (arquitetura/duplicações, terceiros/licenças, mídias órfãs, pipeline/alternativas) + nota aditiva de 2 linhas em `NS-001-PRONTIDAO-COMERCIAL.md` |
| `docs/` (raiz) | 4 | `README.md`, `arquitetura-fabrica.md`, `guia-novo-nicho.md`, `guia-painel-video-studio.md` — runbook de ambiente e alinhamento VIDEO CLEAN |
| `docs/contexto/` | 3 | `ESTADO-ATUAL.md` (+196), `PROXIMOS-PASSOS.md` (+98), `HANDOFF.md` (+56) |
| `docs/governanca/` | 2 | `CI-E-PRS.md` (+163), `MAPA-DOCUMENTAL.md` (+19) |
| `docs/decisoes/` | 2 | `MKT-BRAND-001`, `MKT-VIDEO-003` — adendas de política vigente |
| `tools/` | 3 (+2 em `tools/studio`, +2 em `tools/tests`) | `video_studio.py` (+247, contrato `items`/`advisories`), `render_local.py` (23, FFmpeg resolvido pela raiz principal), `run_tests.py` (1), `studio/app.js` (23), `studio/style.css` (3), `test_studio_readiness.py` (novo, 182), `test_run_tests.py` (8) |
| `.github/`, `README.md`, `00-briefings/`, `02-reels-shorts/` | 5 | templates de PR/release, README raiz e índices de campanha |

Nenhum arquivo de aplicação do `Salao02`, nenhuma migração, nenhum secret, nenhuma mídia binária.
Contrato da suíte alterado: faixas 27/31/24 → **28/32/24** (união 56), fixadas em
`tools/tests/test_run_tests.py`.

## 4. Procedimento de merge recomendado (se o titular aprovar)

1. **Pré-condição zero:** reler os checks no SHA que for mesclado. Se a branch receber qualquer
   commit depois de `577f63ab`, o verde da tabela §2 **deixa de valer** para o novo head.
2. **Ordem com a N-003:** a branch desta missão está **empilhada** sobre `577f63ab`. Mesclar a #40
   primeiro mantém a N-003 como diff incremental limpo; mesclar a N-003 primeiro (base `main`
   atual) criaria um PR com o conteúdo das duas. Recomendação: **#40 → depois N-003**.
3. **Método:** merge commit (não squash), igual aos três merges anteriores da pilha HyperFrames
   (`3235d838`, `a9b49a43`, `f07c1c9a`), preservando a autoria e a numeração dos 18 commits que as
   auditorias citam por SHA. Squash quebraria referências como `72c870c`/`577f63a` que os próprios
   documentos usam como evidência.
4. **Como o Draft é do próprio titular, a ação é dele:** marcar "Ready for review" → merge pela UI.
   Nada aqui exige force-push, rebase ou alteração de proteção — e a proteção vigente da `main` é a
   **opção C** (sem required checks), então o merge é tecnicamente possível mesmo com CI atrasada;
   a checagem da etapa 1 é disciplinada, não imposta pela plataforma.
5. **Rollback:** reverter o merge commit (`git revert -m 1 <merge>`) é o caminho documentado; a
   `main` não permite force-push nem exclusão, então não há atalho destrutivo — e não deve haver.

## 5. Plano pós-merge (o que muda de verdade)

- `docs/contexto/ESTADO-ATUAL.md` e `docs/README.md` passam a descrever a `main` com o contrato
  28/32/24; os índices precisam da base atualizada (hoje citam `f07c1c9a` como "main" e a branch
  como "não integrada").
- A PR N-003 passa a ter base `main` real e diff só do seu próprio trabalho; o empilhamento deixa
  de depender da #40.
- Os gates canônicos (`release_check`, `run_tests --fast`) continuam os mesmos; nada na #40 os
  enfraquece — `test_run_tests.py` **aperto**u o contrato de faixas.
- Pendências **não** resolvidas pelo merge permanecem listadas em `PROXIMOS-PASSOS.md`; o merge da
  #40 não move nenhum item da fila N-001/N-003 para "concluído", exceto os documentais.

## 6. Riscos residuais desta integração

| Risco | Probabilidade | Impacto | Mitigação atual |
| --- | --- | --- | --- |
| Mídia de prova não existe na estação que mescla (nenhum `.mp4` versionado) | alta | o verde da CI não comprova os MP4s arquivados | documentado em `docs/arquitetura-fabrica.md` §2.8 e na auditoria CP-07; validação de mídia é da estação |
| `--render` local pode aprovar sem exportar (`REQUIRE_RENDER` nunca definido pelo runner) | média | falso positivo de QA audiovisual | achado registrado (CP-07 §2) com correção proposta e não aplicada |
| 21 referências `uses:` por tag mutável, nenhuma por SHA | média | supply chain | decisão do titular; `3002bca` só acrescentou `timeout-minutes`/`permissions` |
| Sem required checks na `main` (opção C) | alta | merge possível com CI vermelha | disciplina de leitura de checks na API antes do merge |
| Licenças de `vtake-skills`/LGPL/MPL ainda sem parecer | média | comercial/legal | inventário N-001, seis decisões do titular em aberto |
| Conteúdo da #40 é predominantemente documental (21 de 28 arquivos; os 7 restantes estão em `tools/`) | alta | baixo risco funcional | os 7 arquivos de código/ferramenta têm teste próprio (`test_studio_readiness.py`) e CI verde |

## 7. O que a #40 **não** resolve (para não ler o merge como conclusão)

- **P0 comercial da NS-001:** `/conheca-a-agenda` continua 404 em produção; o `PR #74` do
  `Salao02` segue Draft, `mergeable: clean`, com **0 check-runs** na head `41dd4a08` (commit
  documental com `[skip actions]`). Ver §10 de
  [NS-001-PRONTIDAO-COMERCIAL.md](NS-001-PRONTIDAO-COMERCIAL.md).
- Nenhuma campanha foi homologada, publicada ou agendada; nenhuma aprovação editorial implícita.
- A-09 (paridade **Python** × Ajv), o `failureCode: null` do `produce_video`, o `REQUIRE_RENDER` do
  `run_tests` e as 8 mídias órfãs seguem abertos.
- `renderers/hyperframes/node_modules` continua ausente nesta estação (advisory, não bloqueio).

## 8. Recomendação

**APROVAR COM RESSALVAS**, exatamente como a auditoria N-002 registrou, agora revalidada: CI 8/8 no
SHA exato da head, base em dia com a `main`, `mergeable_state: clean`, diff de risco funcional
baixo e contrato de testes reforçado. A ressalva é de **escopo**, não de qualidade técnica: a #40
prepara o projeto para uma v1 verificável, mas não torna nenhuma campanha publicável. Se o titular
quiser mergear sem discussão adicional, as condições mínimas são as etapas 1–3 da §4.

Nenhuma dessas ações foi executada por esta missão, e nenhuma delas está autorizada por este
documento.
