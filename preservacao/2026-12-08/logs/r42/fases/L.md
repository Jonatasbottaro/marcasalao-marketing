# R4.2 Fase L — evidências da execução (T-052)

Execução de 07/12/2026, das 03:10 às 04:35 UTC. Sessão do driver (hook)
`9b475a48-a824-4250-90a1-07ad824b06f9`, runId `c0d770ab-3d5f-4126-adff-8af8bda51ec4`, attemptId
`d37bb479-52ca-4a94-87b8-27ecaff2e96e`, plano `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c` (attach pelo
`rootSessionId` desta estação). Worktree `.workspace/worktrees/r42`, branch
`feat/r42-presets-comerciais`, HEAD inicial `364f499` (ponta da Fase K). Especificação e gates no
documento versionado `docs/planejamento/R42-FASE-L.md` (commits `52a0912` código, `04cd3ed` provas,
`dbd3fc5` docs, mais `6c7b4f2` no fechamento marcando o que a L supersede na tabela do doc da K;
push `364f499..6c7b4f2` — **sem PR, sem merge**).

## O que foi feito

- **Identidade do vínculo no próprio trabalho** (`tools/studio_presets.py`, +420/−38): `work.json`
  passa a carregar `preset.{id, version, tenantId, state, revision, savedAt, manifestSha256,
  lastValidation, history}`. `state`, `revision`, `savedAt`, `manifestSha256` e `lastValidation` são
  **derivados** na leitura (`work_preset_state`); o que se grava é só o que não se pode recalcular.
  Histórico limitado a `PRESET_HISTORY_LIMIT = 20` entradas.
- **Salvamento transacional** `save_instance`: validação compartilhada com a criação
  (`check_submission`) → stage em `preset-instance.next.json` → conferência pela CLI TypeScript →
  `os.replace` → regrava narração (JSON + TXT) → recalcula digest → carimba identidade → grava
  `work.json`. Recusa em qualquer etapa **descarta o stage e deixa o arquivo anterior byte a byte**.
- **Uma rota nova** (`tools/video_studio.py`, +6/−1): `POST /api/presets/save`, com `http_status`
  agora mapeando 409 para `PRESET_INSTANCE_STALE` e `PRESET_WORK_TENANT_CONFLICT`.
- **Interface de reedição** (`tools/studio/presets.js`, +220/−10): bloco "Continuar edição da
  instância", `savePanel` com `coveredScenes`, caixa de erro `.preset-save-error` que afirma que a
  instância gravada continua a mesma, cartão de identidade (estado, revisão, arquivo conforme o
  registro, tenant, validador, histórico) e botão "Revalidar".
- **Cobertura parcial** (`_merge_submission`): o que a tela mostrou é o que a tela responde. Valores,
  mídias **e narração** das cenas fora da cobertura vêm do disco. Foi o segundo defeito real
  encontrado pela prova HTTP (narração aprovada sendo apagada por edição parcial) e está corrigido.
- **Guarda de tenant** (`_work_tenant_guard`): edição não adota trabalho de outro tenant; o
  pedido que atravessa o tenant devolve `PRESET_WORK_TENANT_CONFLICT` sem mover arquivo.
- `maxlength` propagado do contrato para o `<input>` (e para `<textarea>` acima de 60), para o
  formulário não submeter valor que o validador recusaria.

## Verificação do ciclo L.2 (critério da fase)

Critério do item: *"Ciclo L.2 executado e evidenciado passo a passo na worktree da missão, com
trabalho criado pela interface sobrevivendo a reinício do servidor."* O reinício foi **de processo**,
não de aba: o primeiro servidor é fechado, um segundo `make_server` sobe na mesma porta e o
navegador reabre do zero.

| Passo do ciclo | Onde foi provado |
|---|---|
| criar pela interface | `POST /api/presets/use` pela rota oficial (`seed` do proof de navegador; a criação por clique está provada em `fases/K.md`) |
| preencher e salvar | passo 3: `POST /api/presets/save` 200 → painel re renderizado com `estado regravado · revisão 2` e histórico `criado` + `editado` |
| recusa sem estrago | passo 4: obrigatório vazio → 400 → caixa de erro, formulário preservado com o que o operador digitou, revisão continua 2 e o arquivo no disco mantém o CTA anterior |
| descartar | passo 5: recarrega a instância gravada (título e CTA voltam do disco) |
| revalidar | passo 6: botão chama `POST /api/presets/validate` (200) e o bloco mostra "Preset contract is valid." |
| fechar e reiniciar o servidor | passo 7: servidor fechado e recriado na mesma porta |
| reabrir e localizar o trabalho | passo 8: título, narração e mídia voltam gravados; badge `instância gravada`; `arquivo conforme o registro` |
| continuar a edição | passo 9: novo salvamento sobre a instância reaberta → revisão 3, sem duplicar o trabalho |
| validar exportação | passo 10: bloqueio `TENANT_ALLOWLIST` declarado, saída pela Fila de Produção, nenhum botão de render na área de modelos |
| estado no disco | passo 11: revisão 3, três entradas de histórico (`criado, editado, editado`), digest `eb3fa8a3b51b…` batendo com o arquivo |
| nada de passagem | passo 12: nenhum `preset-instance.next.json` ficou no trabalho |

Capturas (`<RAIZ>/.workspace/logs/r42/runs/shots/`, cada uma autoguardada pelo texto que deve
conter) e o log de console da sessão 8846 (`runs/console-ui-8846.log`, uma linha: o 400 do passo 4
proposital — sem `pageerror`).

## L.3 — o que a fase garante na indisponibilidade

Seis situações mapeadas em código e em mensagem (`R42-FASE-L.md` §6): trabalho inexistente,
trabalho não criado por modelo, definição ausente do caminho versionado, instância ilegível,
instância não persistida e tenant divergente. Em nenhuma delas a edição apaga arquivo, adota
trabalho de outro tenant ou restaura projeto nativo desconhecido — a instância referencia o projeto
pinado pelo catálogo e a exportação passa pela Fila, que revalida allowlist e proveniência.
Recuperação universal de órfãos da R4.1 **não** foi implementada; está registrada como insumo da
R4.3 (§7), junto com o resto do §16.4 que ficou fora da R4.2.

## Gates desta estação (reexecutados no fechamento)

| Gate | Resultado | Evidência |
|---|---|---|
| `python tools/ci_studio_preset_reopen_proof.py` | `studio-preset-reopen CI HTTP proof ok` · 4 revisões · histórico `criado, editado, editado, editado` · as quatro recusas · `exportBlock: TENANT_ALLOWLIST` · **`guardrailsUnchanged: true`** | `runs/2026-12-07T0310Z-T-052-L-reopen-proof.txt` |
| `python tools/ci_studio_preset_reopen_ui_proof.py --port 8846` | `studio-preset-reopen UI proof ok` · 12 passos · chamadas `save 200 · save 400 · validate 200 · save 200` · console sem `pageerror` | `runs/ui-proof-8846.txt`, `runs/l-navegador.json`, `runs/console-ui-8846.log`, 8 PNGs em `runs/shots/` |
| `python tools/ci_studio_presets_proof.py` (regressão K) | `studio-presets CI HTTP proof ok` · `validateExitCode: 0` · `environment: ready` · `guardrailsUnchanged: true` | `runs/2026-12-07T0310Z-T-052-L-k-regressao.txt` |
| `python -m unittest -v test_studio_preset_identity` | **15 testes · 0 falhas** | `runs/2026-12-07T0310Z-T-052-L-unidade.txt` |
| `python tools/run_tests.py --fast` | **545 · 0 falhas · 0 erros · 3 pulados · 323,85 s · 35 módulos** → APROVADO | `runs/fast-l.txt` |
| `npm run typecheck` (platform) | código 0, sem saída | `runs/2026-12-07T0310Z-T-052-L-platform-checks.txt` |
| `npm test` (platform) | **1138 · 1131 pass · 0 fail · 7 skipped** — idêntico às Fases I, J e K | `runs/2026-12-07T0310Z-T-052-L-npm-test.txt` |
| `npm run --silent content:presets` | 1 preset, identidade `c1efc9a4e426…`, projeto nativo `not-allowlisted`, 5 limitações | mesmo arquivo acima |
| `git diff --name-only 364f499..HEAD -- tenants/` | **0 arquivos** | conferido no fechamento |

O contrato de bandas mudou de propósito: `test_studio_preset_identity` entrou em `FAST_MODULES`
(funções puras, sem servidor nem CLI), então `test_run_tests.test_31` passa a esperar **fast 35 /
smoke 31**. É atualização de contrato com a razão datada no comentário do teste, não afrouxamento
de gate — nenhum asserter foi removido nem enfraquecido.

## Defeitos encontrados e corrigidos antes do fechamento

1. **Narração apagada por edição parcial (L.2/cobertura).** A cobertura parcial valia só para
   valores; salvar uma cena apagava o texto de narração aprovado das demais. `_merge_submission`
   passou a tratar narração como os outros conjuntos: o disco manda no que a tela não mostrou.
2. **Capturas repetidas no proof de navegador.** `shot()` sem seletor fotografava a viewport e três
   imagens saíram idênticas; e um seletor errado (`:has(.preset-card-badges)`) repetia o cartão de
   identidade. Cada captura passou a mirar um seletor específico **e** a afirmar o próprio texto
   (`contains=`), que falha o passo em vez de produzir evidência repetida. Confirmei os 8 PNGs com
   hashes distintos onde o conteúdo difere.
3. **Expectativa irrealista sobre tamanho de campo.** O passo de recusa por comprimento nunca
   disparava: `fill()` respeita `maxlength`, então o valor sai do formulário já cortado em 20
   caracteres. Em vez de contornar, a prova mudou: o passo 4 documenta o clamp (`40 digitados → 20
   submetidos`) e a recusa provada pelo painel é o obrigatório vazio; a recusa por tamanho fica
   provada na prova HTTP. O limite do navegador está declarado no §4 do documento versionado.
4. **`window.StudioApp` não existe.** O bridge é `window.StudioBridge` (`app.js:4827`); a espera
   correta resolveu o timeout de entrada na área. A área ainda era reocultada pelo `init()` do
   Studio, que termina em `setMode('home')` — o proof agora reentra até a seção ficar visível, em vez
   de confiar em tempo de espera.

Nenhum dos quatro toca validador, guardrail, allowlist ou asserção de teste.

## O que **não** foi feito (e por quê)

- **Nenhuma renderização real.** A fase não pede; a preset continua bloqueada para exportação
  enquanto `c1efc9a4…` não estiver na allowlist do tenant — decisão do titular, não contornada.
- **Nenhum áudio gerado.** Narração continua texto separado (`preset-narracao.txt`), VIDEO CLEAN.
- **Nenhuma aprovação declarada.** As capturas provam comportamento, não qualidade do resultado.
- **Nada de PR, merge, sair de Draft, deploy, publicação, redesign do Studio, `frontend/dist`,
  banco paralelo ou alteração de `platform/`, `presets/`, `renderers/`, `tenants/`.**

## Limpeza e estado final

- Servidores desta run encerrados; `netstat` sem `LISTEN` em 8819/8846 (as portas usadas no
  depurador) e em 8807 (a da Fase K). Nenhum processo alheio foi morto.
- Dados de demonstração removidos: `ui-preset-reopen` e a pasta de mídia do run não existem mais em
  `.workspace/worktrees/r42/.workspace/studio/works/`; as provas HTTP limpam os próprios
  `ci-preset-*`.
- Scripts de estação descartáveis removidos (`verify_l.py`, sondas `probe*.py`) depois de o
  comportamento migrar para `tools/ci_studio_preset_reopen_ui_proof.py`, que é versionado e
  resolve `<RAIZ>` a partir do próprio repositório.
- `git status --short` na worktree: **vazio**; branch em parity com `origin/feat/r42-presets-comerciais`.
- Worktree `.workspace/worktrees/r42` **preservada** (remoção é das Fases U/V).
- Trava `RUN.lock` pertencia a esta sessão (conferido pelo `runId` antes de cada heartbeat e antes
  de apagar) e foi liberada ao final.

## Transporte do harness (exceção declarada)

O proof de navegador versionado escreve capturas, `l-navegador.json` e `console-ui-8846.log` no
`<RAIZ>` **a partir do qual roda** — neste run, a worktree
`.workspace/worktrees/r42/.workspace/logs/r42/runs/`, que também está sob a raiz oficial. Os
arquivos foram **copiados** para o diretório de evidências do checkout principal
`<RAIZ>/.workspace/logs/r42/runs/` e os 8 PNGs conferidos por SHA-256 (idênticos entre as duas
cópias). `TEMP`/`TMP` dos runs de fechamento foram redirecionados para
`<RAIZ>/.workspace/tmp/r42-gates/`; os runs anteriores da fase usaram `<RAIZ>/.workspace/tmp/r42-fast/`
e `<RAIZ>/.workspace/tmp/r42-browser/`. Permanecem fora da raiz apenas artefatos internos do
harness (saídas de tarefa em `%TEMP%\qoder-mcp-outputs\...` e arquivos de sessão), que não contêm
material do projeto.
