# HF-005.5 — CI readiness e preparação de integração

**Data:** 29/11/2026. **Branch:** `codex/hyperframes-hardening-hf005`.
**Worktree:** `<RAIZ>/.workspace/worktrees/hf005`. **Runtime:** HyperFrames 0.9.103.
**HEAD de auditoria:** `16e62214bd09cd84b81a994c6ea18f60c2ff2919`.
**Natureza:** auditoria, validação Windows, preparação de CI/PR e documentação. **Sem
merge, deploy, publicação, agendamento, force push, abertura de PR ou ativação de novo
gatilho de CI.**

A proposta de PR está em [HF-005-5-PROPOSTA-PR.md](HF-005-5-PROPOSTA-PR.md). Este
relatório é a fonte canônica dos resultados da HF-005.5.

## 1. Resultado executivo

| Item | Resultado |
|---|---|
| Git | `HEAD` de auditoria `16e6221`; árvore limpa no início; `main` é ancestral, 0 commits atrás; 69 commits à frente; após o commit documental, push normal e local = `origin` |
| Workflow HyperFrames | Estrutura coerente por inspeção, runtime e versões corretos; **só `workflow_dispatch`** e arquivo ausente de `origin/main`; **não executável** nesta configuração |
| Linux/Ubuntu | **NÃO EXECUTADO**: WSL não instalado, sem distro, Docker ou Podman; Node 22 e Python 3.12 também ausentes. Nada foi instalado |
| Windows | Guarda **5/5**; Chrome 158.0.8127.89 iniciado com sandbox; wrapper 0.9.103; precedência de `HYPERFRAMES_BROWSER_PATH` confirmada |
| Baseline Python | **486/486 preservado** por evidência da HF-005.4; nenhuma alteração de código nesta rodada exigiu reexecução dos 398,024 s |
| CI | **NÃO EXECUTADO**: sem `gh`, token, PR autorizada e workflow na branch padrão; nenhum run Windows/Ubuntu |
| PR | **PROPOSTA CRIADA, NÃO ABERTA**: três PRs staged recomendados (A/B/C) + alternativa cumulativa e rollback |
| Cache externo | Inalterado: 324.418.224 + 750.651.223 bytes; **B29** segue como bloqueio de armazenamento declarado |
| Integração | **NÃO CONCLUÍDA**; nenhuma merge, deploy ou publicação |

## 2. Estado Git e preservação

`git fetch origin --prune` terminou com exit 0. `git status --short --branch` mostra
`## codex/hyperframes-hardening-hf005...origin/codex/hyperframes-hardening-hf005`, sem
alterações rastreadas. `git rev-parse HEAD` e `origin/...` retornam o mesmo SHA.

- `main` @ `7f1c7ff` é ancestral do HEAD; `HEAD..origin/main` = 0.
- `origin/main..HEAD` = 69 commits; 540 arquivos, 75.101 inserções, 3.911 remoções.
- A pilha é HF-001 (38 commits contra `main`), HF-004 (8 contra HF-001) e HF-005
  (23 contra HF-004). `git merge-tree --write-tree HEAD origin/main` terminou exit 0,
  sem conflitos.
- Worktrees preservadas: `main` `7f1c7ff`, `hf001` `75f8ca9`, `hf004` `845b7b5`,
  `hf005` `16e6221`, `ns001v2` `1efecbb`, `op24` `2bb1414`, `op26` `3cf2fdc`.
- Nenhuma worktree externa; nenhuma branch trocada no checkout principal.

## 3. Auditoria do workflow

Arquivo: `.github/workflows/hyperframes-validation.yml` (143 linhas). A inspeção foi
estrutural e manual: não há `actionlint`, `yq`, `yamllint`, PyYAML ou parser YAML
instalado nesta estação. **O YAML não foi submetido ao parser do GitHub Actions**, porque
o workflow não pode ser disparado. A execução real continua sendo a única prova válida.

| Critério | Situação encontrada | Avaliação |
|---|---|---|
| Gatilho | `on: workflow_dispatch` apenas | Bloqueia PR; dispatch só existe na branch padrão |
| Presença na padrão | ausente em `origin/main`; presente no HEAD | Bloqueio estrutural confirmado |
| YAML | `on`, `permissions`, `jobs`, matriz e passos com indentação coerente | Inspeção ok; parser/Actions não executados |
| Node | `node-version: '22'`; `engines.node >=22` | Correto; não validado localmente (Node 26.13.1) |
| Python | `python-version: '3.12'` | Correto; não validado localmente (Python 3.15.2) |
| HyperFrames | `package.json` e `package-lock.json` fixam `0.9.103` | Correto e reproduzível |
| Instalação | `npm ci` em `renderers/hyperframes` e `platform`; checagem de binários | Adequada ao lockfile |
| Chrome | runner Windows depende do Chrome instalado; `env.sh` o detecta; Ubuntu usa o shell baixado | **Não provado em runner**; B28 é específico do shell Windows |
| FFmpeg | `FedericoCarboni/setup-ffmpeg@v2` | Fornece `ffmpeg`/`ffprobe`; ação de terceiro por tag |
| Smoke | `smoke.sh` (init, check, render draft, ffprobe 1 vídeo/0 áudio) | Coberto |
| Adaptador | `adapter-smoke.sh` (compose, check, render, guardrails negativo) | Coberto |
| Rede | guarda fail-closed usada no adaptador/wrapper, mas **sem passo dedicado** da matriz `network-guard.test.mjs` | **Lacuna**: o workflow não roda os 5 testes A/B |
| Confinamento | natural no adaptador e nos caminhos; testes de symlink não são passo próprio | Coberto indiretamente; sem prova Linux |
| Determinismo | `determinism.sh` (dois renders + frames-chave) | Coberto |
| Stills | dois pedidos do piloto, PNG 1080×1350 e 1080×1080, contagem e codec | Coberto |
| Studio/fila | `ci_hyperframes_queue_proof.py --port 8813` | Coberto; porta fixa |
| VIDEO CLEAN | ffprobe 0 áudio nos smokes; stills; invariante de mídia | Parcial: o comentário fala `.mp4/.png`, o código verifica `.mp4/.wav` |
| Timeout | **ausente** no job/passos | Risco: padrão de 360 min |
| Concorrência | **ausente** | Risco de execuções duplicadas |
| Permissões | `permissions: contents: read` | Mínimas e adequadas; sem segredos |
| Actions | tags (`@v4`, `@v5`, `@v2`) | Sem pin por SHA; risco de supply chain aceito no rascunho |
| Custo | Ubuntu + Windows; vários renders/FFmpeg | Aceitável para gate, mas timeout explícito é necessário |

### 3.1 Por que o workflow não pode ser executado hoje

1. O único gatilho é `workflow_dispatch`.
2. O arquivo só existe no HEAD da branch HF-005; `git cat-file -e
   origin/main:.github/workflows/hyperframes-validation.yml` falhou, e
   `git ls-tree origin/main -- .github/workflows` não lista HyperFrames.
3. O GitHub só oferece dispatch de um workflow que existe na branch padrão.
4. Não há `gh`, token ou PR autorizada nesta estação; a API pública não foi usada para
   disparar nada.

### 3.2 Menor alteração proposta (não aplicada)

```yaml
on:
  pull_request:
  workflow_dispatch:
```

Sem filtro de `paths` na primeira versão, para não produzir falso verde em arquivos
consumidos pelo gate. Recomenda-se também `timeout-minutes: 45`, passo dedicado
`node --test renderers/hyperframes/tests/network-guard.test.mjs` e correção do comentário
`.mp4/.png` → `.mp4/.wav`. O gatilho **não foi ativado**; a aplicação depende de
autorização específica e de uma PR (ou commit mínimo de CI) autorizada.

## 4. Linux, WSL e containers

Não foi possível executar nenhum teste Linux:

- `wsl.exe --status` retornou exit 50 e a mensagem de que o Subsistema Windows para Linux
  **não está instalado**; `wsl.exe -l -v` e `wsl.exe -e uname -a` falharam.
- `docker` e `podman`: ausentes.
- Node 22 e Python 3.12: ausentes (somente Node 26.13.1 e Python 3.15.2).
- Nenhuma distribuição, container ou host foi instalado/alterado.

Para validar a lógica de forma limitada, foi executado um teste **simulado no Windows**:
um `uname` falso retornando `Linux` foi colocado no `PATH` e o `env.sh` foi carregado.
`HYPERFRAMES_BROWSER_PATH` permaneceu **UNSET**, provando que o bloco de detecção Windows
não é executado no ramo Linux. Isso é teste de lógica, **não validação Ubuntu**; não há
alegação de paridade Linux.

## 5. Validação Windows desta rodada

| Teste | Resultado | Evidência |
|---|---|---|
| Guarda de rede | **5/5**, 0 fail, 0 skip, exit 0 | `.workspace/logs/hf005/hf0055-network-guard.log` |
| Chrome completo com sandbox | Google Chrome **158.0.8127.89**, headless, `--dump-dom`, exit 0, 41 bytes, sem `--no-sandbox` | `.workspace/logs/hf005/hf0055-chrome-sandbox.log` |
| Wrapper oficial | `hf.sh --version` → `0.9.103`, exit 0 | `.workspace/logs/hf005/hf0055-hf-wrapper.log` |
| Detecção do Chrome | `C:/Program Files/Google/Chrome/Application/chrome.exe` | `.workspace/logs/hf005/hf0055-env-precedence.log` |
| Precedência explícita | `HYPERFRAMES_BROWSER_PATH=C:/custom/chrome.exe` preservado | idem |
| Ramo Linux simulado | nenhum path Windows exportado | idem |
| Studio/fila | não reexecutado nesta rodada; evidência HF-005.4 `status=completed` e teste `OK` em 150,252 s | `.workspace/logs/hf005/hf0054-studio-fixed.log` |
| Regressão Python | não reexecutada; baseline 486/486 em 398,024 s preservado | `.workspace/logs/hf005/hf0054-suite-full.log` |

Não houve alteração de código nesta rodada; por isso a suíte completa não foi repetida.
Os 5 testes da guarda foram repetidos porque são o gate mais sensível a ambiente e usam
processos locais. O Chrome foi iniciado diretamente, não apenas inferido pelo `env.sh`.
A aprovação de sandbox amplo foi usada somente para spawn/processos desta estação; não
alterou a política permanente nem o workflow.

## 6. Segurança e riscos residuais

- **RIP-02 continua coberto no caminho oficial:** proxy de negação por lançamento,
  `--proxy-server`, `--proxy-bypass-list=<-loopback>`, bloqueio de QUIC/DNS/WebRTC/
  background network e allowlist de portas loopback registradas por `page.goto`.
- **Teste A/B:** B recebeu zero requisições; HTTP absoluto, `CONNECT`, WebSocket, iframe,
  redirect, fetch/XHR/CSS/img/script/import/beacon externos foram negados.
- **Teardown:** o teste 5 confirma que `close()` derruba apenas o proxy do próprio
  navegador; proxies não compartilham allowlist.
- **Limite não resolvido:** `npx hyperframes`/CLI direta fora do wrapper e do adaptador
  não instala a guarda. Não há cobertura universal; a afirmação de RIP-02 vale para o
  fluxo oficial.
- **Loopback:** a exceção é por porta registrada, não “todo loopback”; `localhost` pode
  resolver IPv4 ou IPv6 e o desenho não amplia para todas as portas.
- **CLI/adaptação:** o adaptador falha fechado com `NETWORK_GUARD_MISSING`/
  `NETWORK_GUARD_DISABLED`; o workflow não tem passo dedicado para essa matriz.
- **Permissões:** `contents: read`; nenhum segredo, token, deploy ou publicação no YAML.
- **Supply chain:** actions por tag, não SHA; aceitável no rascunho, a revisar antes de
  tornar o gate obrigatório.
- **Assets:** composição usa assets locais; nenhuma nova dependência de rede foi criada.
- **Não há alegação de segurança universal, paridade Linux ou CI verde.**

## 7. Licenças

| Recurso | Licença/condição | Estado |
|---|---|---|
| Arimo (`vendor/ARIMO-LICENSE.txt`) | SIL Open Font License 1.1 | Verificada; decisão Arial × Arimo continua humana (B06) |
| GSAP 3.15.0 (`vendor/gsap.min.js`) | “No Charge” GSAP License (Webflow); aviso preservado; sem cobrança de acesso e sem uso em ferramenta visual concorrente | Verificada para uso/reprodução; não é parecer jurídico |
| HyperFrames 0.9.103 | Apache-2.0; redistribuição exige licença e avisos | Verificada; pacote npm não traz `LICENSE` na raiz |
| Registry/components | não usados como dependência de runtime nesta composição | Nada novo a auditar; B20 segue para uso comercial de itens do registry |

Licença declarada não é aprovação comercial. A decisão final e eventual parecer jurídico
permanecem humanos.

## 8. Cache, armazenamento e artefatos

- `C:\Users\Usuario\.cache\hyperframes`: 324.418.224 bytes, 2.068 arquivos, newest
  `debug.log` 29/11/2026 02:41:36.
- `C:\Users\Usuario\.cache\puppeteer`: 750.651.223 bytes, 593 arquivos, newest
  `vulkan-1.dll` 05/10/2026 19:05:16.
- Total: 1.075.069.447 bytes. **Nenhuma escrita nova** observada nesta rodada; os caches
  são legados/compartilhados e não foram removidos (B29).
- Artefatos preservados: MP4 5.286.851 bytes, SHA-256
  `0F006EF52F5556509F37F404C78AE4CDB1FDD6807707B8B15D76E3E8C0F9B0A6`; ZIP 5.753.733
  bytes, SHA-256 `8E11253FBDC44ACF122E4E8BEA5990E95FC03FA76E144AD8A2222B6E4D89BCD3`;
  composição `cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3`,
  23 arquivos.
- A pasta temporária `.workspace/tmp/hf0055` contém somente scripts/logs desta auditoria
  e será removida após o fechamento; os logs de evidência ficam em
  `.workspace/logs/hf005/`.

## 9. Proposta de PR

A proposta completa, com título, base, dependências, CI, segurança, limitações, rollback
e critérios humanos, está em [HF-005-5-PROPOSTA-PR.md](HF-005-5-PROPOSTA-PR.md).

Resumo: três PRs staged (HF-001 → HF-004 → HF-005), base `main`, merge commit, sem
squash; o PR C usa o HEAD final desta branch. Alternativa cumulativa de 69 commits é
possível, mas pior para revisão e rollback. **Nenhuma PR foi aberta.**

### 9.1 Push

O primeiro commit documental `3ecb3ba` foi enviado com push normal, sem force, para
`origin/codex/hyperframes-hardening-hf005`; o retorno foi
`16e6221..3ecb3ba` e `PUSH_EXIT=0`. O ajuste de registro foi enviado em seguida, também
sem force (`3ecb3ba..7987480`). O log está em
`.workspace/logs/hf005/hf0055-push.log`. A primeira tentativa falhou no sandbox ao
executar o credential helper (`couldn't create signal pipe`, exit 128) e **não enviou
nada**; a repetição com acesso amplo concluiu. `HEAD` local = `origin` após os pushes.

## 10. Pendências e próximo passo autorizado

1. Autorização do titular para abrir o PR C (e A/B, se for a via staged).
2. Autorização para ativar `pull_request` e/ou rodar `workflow_dispatch`.
3. CI Windows/Ubuntu verde, vinculado ao HEAD; sem isso não declarar prontidão.
4. Aprovação visual, editorial e comercial da versão exata.
5. Decisão Arial × Arimo e revisão comercial de licenças.
6. Definição de required checks/revisores na proteção da `main`.

A integração **não está concluída**. O próximo passo é decisão humana, não novo ciclo de
desenvolvimento.
