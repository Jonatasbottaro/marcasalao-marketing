# I-015 — Homologação Operacional Ponta a Ponta, Diagnóstico e Correções Controladas

> Relatório de execução da missão autônoma I-015 (projeto Marca Salão Marketing).
> Evidências brutas em `.workspace/logs/i015/` e `.workspace/tmp/i015/` desta estação.
> `.workspace/` é local por desenho e **não sincroniza por Git**; o que precisa existir em
> outra estação está versionado na branch `codex/i015-homologacao-operacional` (PR Draft).

---

## 14.1 Identificação

| Campo | Valor |
| --- | --- |
| Missão | I-015 — Homologação operacional ponta a ponta |
| `<RAIZ>` desta estação | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing` |
| Worktree isolada | `<RAIZ>/.workspace/worktrees/i015` |
| Branch | `codex/i015-homologacao-operacional` |
| HEAD base | `1e8ef73a2cffad170df147023f4e6bf19f409e2b` (`origin/main`, merge do PR #52) |
| Data da execução | 04/12/2026 |
| Perfil de memória | `workspace=marketing`, `project=marcasalao` (não utilizado nesta execução) |
| Publicação | `autoPublish: false` em todo o trabalho; nenhum post criado, agendado ou publicado |
| Pull request | **não aberta**: `gh` não existe nesta estação e o navegador não tem sessão GitHub; a branch foi enviada e a URL de comparação é `https://github.com/Jonatasbottaro/marcasalao-marketing/compare/main...codex/i015-homologacao-operacional?expand=1` |

O checkout principal está atrasado 230 commits em relação a `origin/main` e **não foi tocado**;
toda a execução ocorreu na worktree criada a partir do tip real do remoto, conforme §4 da missão.

## 14.2 Inventário

Documentação lida antes de agir: `docs/contexto/README.md`, `docs/decisoes/MKT-VIDEO-002`
(VIDEO CLEAN), `docs/decisoes/MKT-VIDEO-003` (HyperFrames como motor principal, pins
`hyperframes@0.9.103`/`@producer@0.9.103`), `docs/guia-painel-video-studio.md`,
`docs/governanca/CI-E-PRS.md` (via digest), além dos digests de estado atual, próximos passos
e handoff.

Ambiente preparado e verificado (logs `setup-*.log`):

**Delegação (reconciliação).** Dois subagentes em contexto isolado leram, em paralelo, a
documentação extensa que não caberia nesta sessão. Ambos concluíram com conteúdo utilizável —
0 falhas, 0 paradas, 0 recibos vazios:

| Digest | Tamanho | Escopo coberto | Onde foi usado |
| --- | --- | --- | --- |
| `.workspace/tmp/i015/digest-governanca.md` | 27,7 KB | gates locais (`release_check`, `run_tests --fast`, `tenant_validator`, `workspace_doctor`, `release_audit`), `CI-E-PRS` e política de PR | §14.5/§14.6 e decisão de manter PR Draft sem merge |
| `.workspace/tmp/i015/digest-contexto.md` | 32,1 KB | estado operacional, caminho oficial das ferramentas e bloqueios reais | §14.3 e §14.9 |

Limite declarado: os digests são **leitura de documento**, não execução. Nenhum teste, build,
render ou chamada de API foi feita por subagente; toda evidência de execução deste relatório foi
produzida nesta sessão. Nenhum escopo delegado ficou sem cobertura.

| Item | Resultado |
| --- | --- |
| Python | 3.13.15 (vendor do harness, isolado) |
| Node / npm | v24.20.0 / 11.19.0 |
| FFmpeg / FFprobe | 9.1-essentials (resolvidos de `<RAIZ>/.workspace/tools/ffmpeg`, sem cópia) |
| `platform` | `npm ci && npm run build` → exit 0 |
| `renderers/hyperframes` | `npm install` → exit 0 (127 pacotes) |
| `tools/studio/frontend` | `npm ci && npm run build` → exit 0 |
| `python tools/video_studio.py --check --json` | `ready: true`, 5/5 itens OK |

Observação de ambiente: o `npm` desta estação (11.19) não executa `postinstall` de
`esbuild`/`puppeteer`; o Chrome usado veio do cache de usuário pré-existente
(`C:/Users/Usuario/.cache/puppeteer/...`, somente leitura, fora de `<RAIZ>`). Exceção declarada.

## 14.3 Fluxo executado

Campanha piloto: **Demonstração guiada — Marca Salão** (fixture versionada; cria tudo em
`.workspace/studio/works/demo-marca-salao`, sem tocar entregas históricas).

1. **Briefing (Etapa 1)** — preenchido pela UI em modo Manual (8 dimensões: produto, público,
   objetivo, mensagem, evidência, CTA, tom, canais), sem alegações comerciais inventadas.
   Salvo: `planning.json` com `currentStage: "apply"`, `gaps: []`, 8 perguntas registradas.
2. **Planejamento — aplicação aos editores (Etapa 3)** — primeira tentativa: `POST
   /api/works/planning/apply` → **HTTP 400** com `Nenhuma cena no roteiro de planejamento para
   aplicar ao editor de Video.` A tela não mostrou nada além de "Planejamento salvo no trabalho."
   (erro engolido). Diagnóstico e correção em §14.6 (C2/C3).
3. **Mídias** — 5 ativos com proveniência (`synthetic-demo` / `owned-synthetic`), SHA-256,
   dimensões e consumo por cena registrados em `media-library.json`.
4. **Vídeo limpo** — marcado "Vídeo limpo (sem legendas/SRT)" e salvo: `work.json` passou a
   `captionsMode: "clean"` (MKT-VIDEO-002), motor `renderer.adapter: "hyperframes"`.
5. **Fila de produção** — peça `hyperframes` + `instagram-reels-video`, pré-voo `ready: true`,
   lote `batch-bf5df9b4fa` / item `item-3ea479e28e` enfileirado. O job **falhou em 1 s**
   (`EXPORT_FAILED`, `Erro: entrada invalida (FileNotFoundError)`) — causa e correção em §14.6 (C1).
6. **Revisão e entrega** — não exercitáveis de ponta a ponta porque não houve artefato de vídeo
   (§14.7). As telas, o `delivery_verify` e o `approval_cli` continuam disponíveis; o bloqueio é
   de ambiente, não de fluxo.

## 14.4 Artefatos gerados

| Artefato | Caminho | Situação |
| --- | --- | --- |
| Trabalho piloto | `<worktree>/.workspace/studio/works/demo-marca-salao/` | criado pela UI |
| Planejamento | `.../planning.json` | briefing aplicado; `lastApplied` registrado |
| Ficha editorial | `.../editorial.json` | criada pela aplicação (antes inexistente) |
| Pedido de vídeo | `.../drafts/video.request.json` | 3 cenas, 14 s, 4 perfis |
| Plano de motion | `.../drafts/motion.plan.json` | efeito na cena `abertura` |
| Fila | `.../production-queue.sqlite` | lote + 1 tentativa falha |
| Baseline de testes | `<RAIZ>/.workspace/logs/i015/baseline-smoke.log` | 444 testes |
| Smoke pós-correção | `<RAIZ>/.workspace/logs/i015/pos-fix-smoke.log` | ver §14.5 |
| Fila (acompanhamento) | `<RAIZ>/.workspace/logs/i015/queue-hyperframes.log` | estado final do item |
| Sondas de diagnóstico | `<RAIZ>/.workspace/tmp/i015/*.py, *.ps1` | apoio, não versionadas |

Nenhum vídeo MP4 foi produzido nesta estação (§14.7, D1).

## 14.5 Testes

| Momento | Comando | Resultado |
| --- | --- | --- |
| Baseline (antes de qualquer alteração) | `python tools/run_tests.py --smoke --json` | 29 módulos, **444 testes, 443 ok, 1 skip, 0 falhas**, 124,9 s, `ok: true` |
| Pós-correção | `python tools/run_tests.py --smoke --json` | 29 módulos, **447 testes, 446 ok, 1 skip, 0 falhas**, 138,7 s, `ok: true` |
| Alvo — renderizador | `python tools/tests/test_render_hyperframes.py -v` | 9 testes, 8 ok, 1 skip (symlink sem privilégio) |
| Alvo — pré-voo da fila | `python tools/tests/test_studio_queue.py -v PreflightBashTest` | 2 testes, 2 ok |

O modo `--smoke` não executa `test_studio_queue` (grupo `render`); os dois testes novos do
pré-voo foram rodados à parte, com resultado verde. O aumento de 444 → 447 no smoke corresponde
aos três testes novos do renderizador.

O skip é o mesmo da baseline: `test_rejects_symlink_escape` não pode criar symlink no Windows
sem privilégio. O vetor equivalente por *junction* foi validado manualmente em
`.workspace/tmp/i015/jtest/` (o `os.path.realpath` resolve a junction para fora e o
`contained()` rejeita), mas **não** foi convertido em teste nesta missão.

## 14.6 Correções

Todas com causa confirmada, escopo restrito e teste de regressão; reversíveis por commit.

**C1 — P2 — HyperFrames falhava com erro opaco quando não há bash na estação.**
Arquivos: `tools/render_hyperframes.py`, `tools/studio_queue.py`.
Causa: `_resolve_bash()` só procurava `C:/Program Files/Git/...` e o `bash` do PATH. Nesta
estação o Git é o MinGit empacotado com o harness (`.../vendor/git`, sem `bash.exe`) e não há
WSL; a função devolvia `'bash'` e o `subprocess` estourava `FileNotFoundError`, que caía no
`except (OSError, ValueError, KeyError)` genérico e virava "entrada invalida".
Correção: (a) novos candidatos derivados do `git` do PATH (`<Git>/bin/bash.exe`,
`<Git>/usr/bin/bash.exe`); (b) sem bash, `InputFileError` com instrução explícita em vez de
`FileNotFoundError`; (c) `bash_check()` e novo check `env:bash` (`ENV_MISSING_BASH`) no pré-voo
de `hyperframes`, para o destino deixar de ser anunciado como "pronto".
Evidência antes: item `item-3ea479e28e` / tentativa `att-0db411d4a142` → `EXPORT_FAILED`.
Evidência depois: `render_hyperframes.py` imprime a causa e sai com código 2; pré-voo retorna
`ready: false`, `status: blocked`, `ENV_MISSING_BASH`.

**C2 — P3 — erro da aplicação aos editores era invisível.**
Arquivo: `tools/studio/planning.js`.
Causa: `applyPlanningSelected()` não tratava erro e o listener chamava
`applyPlanningSelected().catch(() => {})`; a única mensagem na tela era o toast do save.
Correção: `applyPlanningSelected()` virou wrapper com `try/catch` que escreve
`alert-box err` em `#p-apply-result` e emite toast; a implementação passou a
`applyPlanningSelectedInner()`.
Evidência: conflito forçado (409) agora aparece como
"Aplicacao aos editores falhou: O planejamento, o briefing ou um editor mudou enquanto voce
editava...".

**C3 — P3 — opções de aplicar cenas/cards vinham marcadas sem conteúdo.**
Arquivo: `tools/studio/planning.js`.
Causa: `#p-apply-video` e `#p-apply-carousel` nascem `checked` em `index.html`; sem cenas no
roteiro (briefing recém-preenchido), o clique gerava 400 garantido.
Correção: `syncStage3Availability()` desabilita e desmarca a opção quando
`editorsDiff.video.hasScenes`/`carousel.hasCards` é `false`, com motivo no `title`.
Evidência: no painel, `videoDisabled: true`, `videoChecked: false`, título
"Sem cenas no roteiro de planejamento para aplicar ao editor de Video."; aplicação do briefing
passou a retornar 200.

## 14.7 Falhas restantes

**D1 — P1 (ambiente, não código) — sem bash não há render HyperFrames.**
O motor HyperFrames executa o adaptador por um shell POSIX (`hf-adapter.sh`). Esta estação não
tem Git Bash nem WSL. Depois de C1 o produto **bloqueia com causa clara**, mas continua sem
produzir MP4 aqui. Consequência: entrega, revisão de artefato e `delivery_verify` não foram
comprovados ponta a ponta.

**D2 — P3 — salvar a partir da Etapa 3 apaga a "Ideia".**
Com o painel na Etapa 3, `syncPlanningFromDOM()` enviou `ideaText: ""` (campo não presente no
DOM naquele estágio) e o texto foi perdido no `planning.json`. Reproduzido nesta execução e
restaurado por API. Correção recomendada: só enviar campos presentes no DOM (ou semear o
formulário com o valor atual antes de sincronizar).

**D3 — P3 — cabeçalho mostra o tenant do seletor, não o do trabalho.**
Com o trabalho `demo-marca-salao` aberto, o seletor "Conta" permanece em "Clínica Vital" e o
cabeçalho anuncia "Motor HyperFrames: não configurado — tenant clinica-vital ... faltam
frame.md", o que é falso para o trabalho aberto. Risco de decisão errada por quem opera.

**D4 — P3 — `--check` não cobre o bash.**
`check_readiness()` valida python/node/platformBuild/ffmpeg/ffprobe e continua dizendo
"Ambiente pronto" nesta estação. O bloqueio só aparece no pré-voo da peça `hyperframes`
(C1c). Recomendação: incluir `bash` no check quando o adaptador HyperFrames estiver instalado.

**D5 — P3 — seleção em lote vem toda marcada.**
O modal "Exportar em lote" marca por padrão todas as peças disponíveis, incluindo `video` e
`hyperframes` para o mesmo perfil — há risco de render duplicado do mesmo destino. Não alterado
(escopo/UX a decidir).

**Não verificados nesta estação:** render real, legendas/SRT (modo `clean` dispensa), revisão
com artefato, `delivery_verify` sobre entrega válida, aprovação humana no `approval_cli`.

## 14.8 Experiência operacional

O que funcionou sem intervenção de programação: criar o trabalho pela demonstração guiada,
preencher e salvar o briefing, aplicar o briefing aos editores (depois de C3), marcar vídeo
limpo, escolher motor/perfil, rodar o pré-voo e enfileirar a peça.

Atritos observados, em ordem de impacto: (1) o job morria com erro opaco e o pré-voo dizia
"pronto" (C1); (2) falhas de API não apareciam na tela (C2); (3) opções inválidas já marcadas
(C3); (4) perda do texto da ideia ao salvar da Etapa 3 (D2); (5) cabeçalho com tenant errado
(D3); (6) lote todo pré-selecionado (D5). Nada disso exigiu editar JSON para concluir as etapas
que dependiam só do painel.

## 14.9 Prontidão comercial

Não houve mudança de estado comercial nesta missão. Permanecem os bloqueios já registrados no
contexto do projeto — em especial o P0 do NS-001 (`/conheca-a-agenda` 404, PR #74 em Draft com
0 checks, UTMs que não persistem) e a ausência de campanha homologada ponta a ponta. O vídeo
limpo do Marca Salão não pode ser produzido nesta estação enquanto não houver bash (D1).

## 14.10 Plano de conclusão

1. Instalar Git for Windows (ou definir `BASH`) na estação e repetir o job `hyperframes` do
   `demo-marca-salao`; validar MP4 + narração TXT + `delivery-manifest.json` e `ffprobe` sem
   faixa de áudio.
2. Corrigir D2 (`syncPlanningFromDOM` não deve enviar campo ausente) com teste.
3. Corrigir D3 (cabeçalho lê o tenant do trabalho aberto) e D5 (não pré-selecionar tudo).
4. Incluir `bash` em `check_readiness()` para alinhar "Ambiente pronto" ao pré-voo (D4).
5. Converter o vetor de *junction* em teste de regressão do `diagnostic_path`.
6. Só então revisar/entregar o pacote e retomar o P0 comercial do NS-001.

## 14.11 Parecer final

**GO COM RESSALVAS.** O caminho operacional (briefing → planejamento → mídias → Video Studio →
pré-voo → fila → HyperFrames) funciona e agora falha de forma honesta e diagnosticável; três
defeitos simples foram corrigidos com testes e a suíte subiu de 444 para 447 testes verdes
(446 ok + 1 skip, zero falhas). A
ressalva impeditiva é de ambiente: **sem bash não há MP4**, e por isso a homologação não pode
ser declarada completa nesta máquina.

## 14.12 Handoff

- `<RAIZ>` usada: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Worktree: `<RAIZ>/.workspace/worktrees/i015` (branch `codex/i015-homologacao-operacional`).
- Auxiliares criados: `.workspace/logs/i015/`, `.workspace/tmp/i015/` — todos sob `<RAIZ>`.
- Temporários removidos: `.workspace/tmp/i015-manual/` (tentativa manual de render) e
  `.workspace/tmp/hf-diag-test-*` (diretórios dos testes). Worktree `i015` mantida e limpa
  (`git status` sem alterações pendentes).
- Ferramentas portáteis: nenhuma baixada; FFmpeg reaproveitado de `<RAIZ>/.workspace/tools/ffmpeg`.
- PR: branch `codex/i015-homologacao-operacional` enviada (3 commits: `bf100e2`, `674f701`,
  `e2a4077`); PR Draft **não** criada por falta de `gh` autenticado e de sessão GitHub no
  navegador — pendência para o titular ou para a integração que abriu os PRs #49/#52.
- Exceção declarada (somente leitura): cache de Chrome do usuário em
  `C:/Users/Usuario/.cache/puppeteer/...`, pré-existente.
- `.workspace/` não sincroniza por Git; os arquivos permanentes desta missão são os cinco
  arquivos versionados listados em §14.6.
- Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
  `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
