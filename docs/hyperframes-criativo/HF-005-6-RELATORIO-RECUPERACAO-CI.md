# HF-005.6 — Relatório de recuperação de CI

Estado: PRs #36/#37/#38 mantidas em **Draft**. Sem merge, sem deploy, sem publicação.
Branch de trabalho: `codex/hyperframes-hardening-hf005`. Stack: #36 `core-migration`
→ #37 `creative-hf004` → #38 `hardening-hf005`.

## 1. Matriz de falhas (evidência: logs de CI baixados)

| # | PR / branch | Job | Falha | Causa raiz | Correção | Estado |
|---|---|---|---|---|---|---|
| A1 | #36 core-migration | platform win node22 | `output-plan-examples`: allowlist não cobria perfis retrato | `REQUIRED_ALLOWLIST` do teste não listava `*-portrait` (manifesto já os tinha) | `74f6d56` (cherry-pick) | **Enviado** |
| A2 | #36 | studio win | overflow 390px (`docOverflow:true`, `dlgOverflow:false`) | `#works-table` (9 colunas) sem contêiner de rolagem; largura mínima do conteúdo excedia 390px | wrapper `.table-scroll` + `min-width:640px` | **Enviado** |
| B1 | #37 creative-hf004 | render ubuntu | mesma falha de allowlist (test 719) | idêntica A1 | `74f6d56` (cherry-pick) | **Enviado** |
| C1 | #38 hardening | hf win | `ADAPTER_FAILED` exit 1, `adapterStderr` vazio, `adapterVerdict` null | wrapper/node morre antes de emitir veredito; sem try/catch de topo no `hf_adapter.mjs`; só no Windows | — | **Bloqueado (CI)** |
| C2 | #38 | render ubuntu | `test_recording_cuts:527` `'unlinked' != 'pending_review'` | fingerprint de artefatos no export (`studio_review.py:518`) diverge do recomputado no review (`:675`) | — | **Bloqueado (CI)** |
| C3 | #38 | render ubuntu | `test_scene_framing_preview:530` `OTHER(18,21,32) != BLUE` | detector de pixels do enquadramento reels 9:16 | — | **Bloqueado (CI)** |
| C4 | #38 | render win | 17 erros `probe_media` ffprobe falhou | `\\?\` prefix (workaround do ffprobe portátil 4.0.2) aplicado ao ffprobe 6.1 do sistema no CI | retry sem prefixo quando o canônico falha | **Enviado** |

## 2. Correções enviadas (fast-forward, sem force)

- **#36** `codex/hyperframes-core-migration`: `0d7e890` (A1) + `ef9d473` (A2).
- **#37** `codex/hyperframes-creative-hf004`: `16824c4` (A1) + `1bd84f4` (A2).
- **#38** `codex/hyperframes-hardening-hf005`: `14988e4` (A2) + `2333919` (C4).

A1 e A2 propagados por cherry-pick a partir de #36, mantendo a ordem do stack.

## 3. Bloqueios de verificação (C1/C2/C3)

Reprodução local não é fiel ao CI:
- C2 local diverge: export falha com `FileNotFoundError` (status `failed`) em vez de
  concluir e falhar só no review (`unlinked`). Ambiente local (FFmpeg portátil) não
  reproduz o caminho Ubuntu do CI.
- C1 e C3 são Windows/Ubuntu-only e não têm reprodução local confiável.

Hipóteses para a próxima iteração de CI:
- **C1**: adicionar try/catch de topo no `hf_adapter.mjs` emitindo `ADAPTER_FAILED`
  com `detail` do erro (hoje um throw síncrono antes de `emit` produz stderr vazio +
  exit 1). Requer validação no runner Windows.
- **C2**: alinhar o `core_artifacts` hasheado no export com o do review (o manifesto é
  finalizado com `report`/`package` após capturar a versão). Requer reprodução Ubuntu.
- **C3**: revisar o detector `verify_split_framing_pixels` e o pipeline de enquadramento
  reels; `OTHER(18,21,32)` indica pixel escuro (preenchimento/preto) no ponto amostrado.
  Requer reprodução Ubuntu.

## 4. Resultado do CI após os pushes (runs 46294077650 / 46294083427 / 46294093354 / 46294099664)

- **A1 confirmado corrigido**: `Node 22`/`Node 24` (platform) agora **passam** em #36 e #37
  (teste 719 "manifesto tecnico social" = ok).
- **A2 ainda falha**: `Astryx Studio Frontend` (win) segue `docOverflow:True` em 390px.
  O wrapper `.table-scroll` não conteve o overflow — provável pai flex/grid sem `min-width:0`
  ou outro elemento (ex.: `input{min-width:180px}` em `.row`). Requer reprodução em navegador.
- **B1 parcial**: allowlist ok, mas o job `render real` (ubuntu) reprova no gate Python
  `unit_tests` (`run_tests.py --fast`) — mesma família Ubuntu de C2/C3.
- **C4**: `render real` (win) ainda pendente/rodando no fechamento deste relatório.

## 5. Próximos passos

1. Aguardar o CI das três PRs validar A1 (ok) e C4.
2. Iterar A2 (overflow 390px) com reprodução em navegador Chromium; inspecionar
   `documentElement.scrollWidth` e o elemento mais largo.
3. Iterar C1 (Windows adapter), C2/C3 e o gate Python Ubuntu com logs frescos do runner.
4. Manter PRs em Draft até todos os checks verdes.