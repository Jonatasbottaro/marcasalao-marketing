# Pull Request — marcasalao-marketing

Missão **N-003 — Consolidação e Preparação Operacional**, fechamento definitivo. PR **Draft**,
empilhada sobre a base da PR #40 (`codex/nightly-consolidation-20261130` @ `577f63ab`, aberta,
Draft, `mergeable_state: clean`). Nada aqui altera o estado da #40 nem executa merge.

## 1. Resumo e objetivo

- O que muda e por quê: a N-003 **não adiciona funcionalidade** — ela fecha trabalho aberto com
  evidência medida. Seis defeitos técnicos localizados e comprovados foram corrigidos (piso de
  grade em px fixo no Studio, medição da faixa de áudio no arquivo em vez do manifesto, schemas
  amplos demais no vocabulário executado, `permissions:`/`timeout-minutes` ausentes em workflows,
  falso positivo na asserção de isolamento do Studio e **o teto de 45 min que cancelava o próprio
  gate de render**, elevado a 90 com regressão). O resto do diff é auditoria: relatório final A–T,
  matriz de prontidão de 23 áreas, parecer de integração da #40 e o pacote de decisões NS-001.
- Frente afetada: [ ] Editorial (00–06) · [x] Fábrica/Tools · [x] Video Studio ·
  [ ] Platform (núcleo TS) · [ ] Temporal · [x] Documentação/Governança · [ ] Integrações de marca
- Issue/autorização: PROMPT MASTER N-003 (janela 01–02/12/2026). **A integração da #40 não está
  autorizada por esta missão** — o parecer é insumo de decisão do titular.

## 2. Conformidade com regras permanentes

- [x] Nenhum arquivo criado ou mantido fora de `<RAIZ>`; worktree da missão em
      `<RAIZ>/.workspace/worktrees/n003`, árvore limpa de validação em
      `.workspace/worktrees/n003-clean`, evidências em `.workspace/logs/n003/`, temporário
      redirecionado para `.workspace/tmp/` durante os runs.
- [x] Vídeo **VIDEO CLEAN** (MKT-VIDEO-002): **nenhuma mídia entra nesta PR** — 0 arquivos
      `mp4/srt/png/jpg/webp/wav/mp3` em `git diff --name-only 577f63ab..HEAD`. A mudança vai na
      direção do cumprimento: `release_audit` passou a **medir a faixa de áudio no MP4** e reprova
      divergência entre manifesto e arquivo (`AUDIO_DECLARADO_DIVERGE_DO_ARQUIVO`), com aviso não
      bloqueante quando falta `ffprobe` (`AUDIO_NAO_MEDIDO`).
- [x] `autoPublish: false` em toda a cadeia: nenhuma rota de publicação foi tocada. O gate de
      empacotamento devolve `{"ok": true, "autoPublish": false, "checkedCount": 0}` — **`checkedCount: 0`
      significa zero pacotes conferidos, não um pacote validado** (política de bundling mantida).
- [x] Isolamento multi-tenant: `tenant_validator --all --json` → `ok: true` (5 tenants, 0 inválidos);
      nenhuma comparação entre nichos introduzida.
- [x] Nenhum caminho absoluto de estação em arquivo versionado: as três ocorrências que este diff
      havia introduzido (`mainRoot` do `workspace_doctor`, a raiz do §T e a frase de fechamento)
      foram reescritas para `<RAIZ>` / formulação estrutural.
- [x] Nenhuma credencial, token, cookie ou dado pessoal adicionado.
- [x] Conteúdo editorial intocado; **as 8 mídias órfãs e os arquivos históricos de
      `.workspace/archives/operacao-resultado-23/-24` permanecem** — limpeza exige autorização
      explícita e segue pendente.
- [x] **Trabalho de outra sessão preservado:** a worktree da missão carrega 13 arquivos `tools/`
      modificados **sem commit** por outra sessão (+283/−71). Nada foi staged, revertido, movido ou
      stashed; todos os commits desta PR usaram pathspec explícito (`git commit -- docs/...`).
      Verificação em árvore limpa foi feita **fora** dessa worktree, justamente por isso.

## 3. Sincronização documental obrigatória

- [x] `docs/contexto/ESTADO-ATUAL.md`: base, head, gates medidos e o fato de que **nenhum CI verde
      é declarado para a pilha** (head técnico verde, runs documentais em aberto, zero
      `pull_request`).
- [x] `docs/contexto/PROXIMOS-PASSOS.md`: itens técnicos 1–9 e fila humana 10–13, com o item 7
      reescrito após a medição do teto de 90 min.
- [x] `docs/contexto/HANDOFF.md`: estado de CI, co-tenância da worktree e como retomar.
- [x] `docs/governanca/CI-E-PRS.md` §7.10–§7.12: tabela de durações por SHA, a lacuna de cobertura
      de `paths`, e a nova §7.12 sobre orçamento de cota REST (incluindo a armadilha de `total
      None` = ausência de medição).
- [x] `docs/governanca/MAPA-DOCUMENTAL.md` e `docs/README.md`: as 6 auditorias novas + o relatório
      final indexados e classificados.
- [x] `docs/arquitetura-fabrica.md` §2.8: domínio 2 declara a medição no arquivo e o erro novo.
- [x] Schemas/fixtures: `cb4f1c5` restringe **testes** ao vocabulário executado; nenhum arquivo em
      `schemas/` mudou, logo não há contrato pendente de espelho.
- [x] Links relativos conferidos por script nos documentos tocados (0 quebrados); `git diff --check`
      limpo em toda a pilha (a linha em branco no EOF de `CI-E-PRS.md` foi corrigida em `5eb105c`).

## 4. Verificações executadas (evidência literal)

Base `577f63ab`. Ambiente: Windows 10.0.26200 x64, Python 3.15.2, Node 26.13.1 (`platform/` **não**
compilado nesta estação), FFmpeg/FFprobe 9.1 portáteis da raiz principal. Data: 2026-12-02.
Evidências brutas em `<RAIZ>/.workspace/logs/n003/` (fora do Git por regra).

**Árvore limpa** (`.workspace/worktrees/n003-clean`, detached no SHA publicado, `git status` vazio,
`git diff --check` limpo):

| Suíte | Executado | Resultado |
|---|---|---|
| `run_tests.py --smoke --json` | sim | exit 0, 90 s |
| `run_tests.py --fast --json` | em execução no momento do Submit | números no comentário seguinte |
| `test_ci_workflows` / `tests/e2e` / `release_audit --strict` / `publish_bundler verify` / `workspace_doctor --check` / `tenant_validator --all` | em execução | idem |

**Suítes já medidas no head técnico `6e8c125`** (execução local na worktree da missão, com os 13
arquivos de outra sessão presentes — por isso a reexecução em árvore limpa acima): `--render`
**365 testes / 0 falhas / 2 skips nomeados / 2.596,4 s / `ok: true`**; `--fast` **33 módulos / 512 /
511 / 0 falhas / 1 skip**; `--smoke` **443 / 442 / 1 skip**; `python -m unittest discover -s tests/e2e`
→ `Ran 5 ... OK`; `release_audit --strict` idêntico ao baseline (mesmo SHA-256 em três corridas);
`publish_bundler verify --all` `ok: true` com `checkedCount: 0`.

**CI real do SHA final (REST não autenticada, leituras de 12:54Z–12:58Z):**

| SHA | evento | resultado |
|---|---|---|
| `577f63ab` (base) | push + pull_request | **8/8 `success`** |
| `ebc07da` | push | 7 `success` + render Windows **`cancelled`** (45m13s) |
| `86157c5` | push | render Ubuntu **`cancelled`** (45m17s) e Windows **`cancelled`** (45m13s) |
| **`6e8c125`** | push | **2/2 `success`** — Ubuntu 40m21s, Windows 58m18s (run `46873317521`) |
| `1e03673`/`07ff395`/`ccc91cd`/`44e140b`/`b685e37`/`5eb105c` | push | **2 jobs de render cada, `in_progress`** na leitura |
| qualquer | pull_request | **ainda não existe** — a PR nasce com este Submit; sem leitura, sem afirmação |

O teto de 90 min está em `.github/workflows/local-render-validation.yml:54`, com regressão em
`tools/tests/test_ci_workflows.py` que trava teto ≥ duração medida do próprio job; ela falha para a
configuração de 45 min. **Nenhum CI verde é declarado aqui**: os runs documentais e todos os
`pull_request` permanecem por ler.

## 5. Riscos e limitações

- O que esta PR **não** verifica: build/typecheck de `platform/` (não compilado na estação), render
  em Linux nativo fora do runner, macOS (nunca executado), e a validação de um pacote de publicação
  real (o bundler não tem pacotes para conferir).
- `release_check --skip-ts` **aborta no 5º gate** por estado de disco da estação
  (`workspace_doctor`, 8 `MIDIA_ORFA` + 84 `MIDIA_AUSENTE` em `.workspace/archives/` da raiz
  principal). É condição da máquina e do histórico de operações, **não regressão da N-003**; os
  gates 6–9 foram executados individualmente para não deixar o fechamento sem evidência.
- Descoberta de custo, agora medida: `docs/**` está no filtro `paths` do gate de render, então
  **cada push só-documental dispara 2 jobs de ~40–60 min**. Cinco commits de texto custaram dez
  jobs. Remover `docs/**` do gatilho é decisão do titular, não foi feita aqui.
- Pendências do titular: merge da #40; 5 decisões de licença/escopo da NS-001; `REQUIRE_RENDER` no
  runner; `failureCode` estável em `produce_video`; `skipReasons` no payload; paridade do guard de
  FFmpeg em `test_factory_cli`; pin de 21 `uses:` por SHA; required checks na `main`. Nenhuma
  campanha foi publicada ou agendada.

## 6. Handoff

- **Base:** `codex/nightly-consolidation-20261130` @ `577f63ab7cf7249ae35c531dec872d4c03aed101`
  (head da #40).
- **Head:** `codex/n003-operational-readiness` @ `5eb105c6bdf462119eaf9052a16af2ab54ad45a1` —
  **16 commits / 31 arquivos / +2.891 / −65**. Head técnica `6e8c125`; os commits seguintes são só
  `docs/**`. Se este corpo for lido após novos pushes, o head efetivo é o da branch no momento da
  leitura.
- **Worktree/isolamento:** `.workspace/worktrees/n003` (coabitada com 13 arquivos `tools/` de outra
  sessão, preservados) e `.workspace/worktrees/n003-clean` (detached, só para validação).
- **Arquivos:** 15 em `docs/**` (8 auditorias, 3 contexto, 2 governança, 2 índice/arquitetura),
  6 em `tools/tests`, 4 em `.github/workflows` e 6 de produto
  (`tools/release_audit.py`, `tools/run_tests.py`, `tools/video_studio.py`,
  `tools/studio/frontend/src/components/WorksAndProjectsTab.jsx`,
  `tools/studio/frontend/src/styles/studio-astryx.css`, `tools/studio/style.css`).
- **Documentos-canône:** `docs/auditorias/RELATORIO-FINAL-N003-2026-12-02.md` (A–T + matriz de 23
  áreas + plano de homologação de 9 etapas em §R).
- **Próxima ação segura:** ler os checks `pull_request` deste head e a conclusão dos runs de push
  documentais; depois disso, decidir o merge da #40 **antes** de qualquer merge desta.
