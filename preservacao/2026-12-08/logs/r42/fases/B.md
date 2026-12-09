# R4.2 Fase B — recuperação do contexto técnico

- Data: 2026-12-06 (run iniciado 17:31Z)
- `sessionId`: `dbb94887-de43-4a0d-999c-05cb340554de`
- `runId`: `06e86846-1df1-44c8-8d1e-04bec7d9509c`
- Item: T-042 (`attemptId` `86ec672f-f8b2-407f-b376-7c10df0c418a`)
- Base desta estação: `<RAIZ>` = checkout principal; worktree `.workspace/worktrees/r42`,
  branch `feat/r42-presets-comerciais`, HEAD `1634bd6`.
- Promovido para versionado: `docs/planejamento/R42-CONTEXTO-TECNICO.md` (mesmo commit).

## 1. Documentos lidos

Ver `docs/planejamento/R42-CONTEXTO-TECNICO.md` §1 — 17 entradas com caminho e o que cada
um forneceu. Resumo dos grupos:

- Raiz e governança: `AGENTS.md`, `docs/README.md`, `docs/governanca/{DOCUMENTACAO,MAPA-DOCUMENTAL,CI-E-PRS}.md`.
- Contexto: `docs/contexto/{README,ESTADO-ATUAL,PROXIMOS-PASSOS,HANDOFF}.md`.
  `docs/contexto/ARQUITETURA.md` não existe na árvore (confirmado por listagem; a §6 pede
  leitura apenas "se existente").
- Operação: `docs/guia-painel-video-studio.md`, `docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md`.
- Decisões: `docs/decisoes/MKT-VIDEO-002-...md`, `MKT-VIDEO-003-...md`, `MKT-BRAND-001-...md`.
- Contratos e validadores: `platform/schemas/video-request.schema.json`,
  `platform/src/{video-request-contract,compile-video-request,validate-video-request}.ts`,
  `platform/schemas/composition.schema.json` + `composition-contract.ts`,
  `platform/schemas/motion-plan.schema.json` (MotionPlan v1, distinto do sidecar
  `.motion.json`), `platform/schemas/asset-manifest.schema.json`,
  `platform/src/output-profiles/*` (12 perfis, sem JSON Schema de output-profiles),
  `tools/studio_queue.py`, `tools/studio_templates.py`, `tools/studio_media.py`,
  `tools/preset_runner.py` (legado congelado), `tenants/marca-salao/guardrails.json`,
  `tools/tests/test_tenant_contracts.py`, `renderers/hyperframes/adapter/{tenant,native-project}.mjs`.

## 2. Artefatos R4.1 verificados

| Artefato | Caminho verificado | Constatação |
| --- | --- | --- |
| Projeto nativo | `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/index.html` | `data-duration=25`; clipes 0-4, 4-10, 10-15, 15-21, 21-25 s, contíguos. |
| 5 composições | `.../compositions/c1-hook.html` ... `c5-cta.html` | 12/10/10/12/9 chamadas GSAP; todas com `gsap.timeline({paused:true})`, `tl.seek(0)` e `window.__timelines[<id>]`. |
| Sidecars motion | `index.motion.json` + 5 em `compositions/` | `duration` e `assertions` (`appearsBy`/`before`/`staysInFrame`); sem schema versionado. |
| Assets derivados | `.../assets/*.png` (6) | regiões e sha256 em `provenance.json`. |
| Proveniência | `.../assets/provenance.json` | `sources` (CAP-02 665x605 `52424a3d...`; CAP-03 1080x1920 `455505b4...`), `derived`, `fixes`, `editorialSpec`. |
| VideoRequest | `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/pedido-r41-candidato-c.video-request.json` | 3 perfis, 6 mídias, 5 cenas somando 25 000 ms; cena 5 reusa `r41-m2-agenda`. |
| Narração | `04-legendas/r41_candidato_c_narracao.txt` | 5 falas, sem menção a "Mariana Silva". |
| Allowlist | `tenants/marca-salao/guardrails.json:72-77` | 5 hashes; candidato C = `5496f905...fee924d9`. |
| Pino do teste | `tools/tests/test_tenant_contracts.py:174-184` | mesmo hash pino, com comentário de origem. |
| `.gitattributes` | `text eol=lf` para JSON/txt de entrega | commits `dad2141`, `920e6ee`, `b92c6e1` estabilizam bytes para hash igual entre estações. |

## 3. Correção canônica de F-P1/F-P2/F-P3

Fonte canônica: `02-reels-shorts/r4-agenda-por-profissional/midias-e-licencas.md:84-87` e
`pacote-avaliacao/12-checklist-aprovacao-humana.md:41-43`.

- **F-P1** = texto "Cliente não identificado" no cartão Confirmado.
- **F-P2** = ícone de sino (notificações) no topo da CAP-03.
- **F-P3** = nome fictício "Mariana Silva" aparece como profissional.
- **F-P4** = divergência de faixa de cor, já resolvida em 05/12 nas Fases I+J do R4.

Divergência observada (diferente do que a §6.1 relatou):

1. F-P1 e F-P2 **não** estão com os rótulos trocados nos artefatos versionados da R4.1.
2. F-P2 aparece com escopo ampliado ("menu hambúrguer e sino"), quando o item canônico é só o sino.
3. A renomeação real está em F-P3: o relatório final da R4.1 (só local,
   `.workspace/logs/r41/RELATORIO-R41-REFINAMENTO-CRIATIVO.md:160`) redefine F-P3 como
   "risco de o quadro não deixar claro que é ambiente de demonstração".
4. Inspeção do asset versionado `assets/agenda-filtro-sem-header.png` mostra, no quadro real
   da cena 2: "AGENDA DO SALÃO / Studio Bella - Demonstração", período "23 De Nov - 29 De Nov
   2026", "Exportar CSV", "Buscar cliente" e o seletor de profissional com "Mariana Silva"
   escolhido. Ou seja, o nome fictício continua visível, e a narração do candidato C não o
   menciona: as trilhas visual e verbal divergem.
5. `ressalvas-identidade-r41.md:23` afirma que o dropdown aparece "nas cenas 2 e 3"; na cena 3
   o asset usado é `filtro-detalhe.png` (ampliação do campo de profissional, região 462,205
   400x67), e o quadro largo com o nome está na cena 2.

Consequência registrada para o sistema de presets: IDs canônicos preservados, decisões F-P
expostas como parâmetros do titular (nunca corrigidas presumidamente), proveniência + pixel
como fonte de verdade sobre a mídia, e materiais históricos intocados.

## 4. Comandos e saídas relevantes

- `git rev-parse --show-toplevel`, `git status --short --branch`, `git worktree list --porcelain`
  (preflight do run; worktree r42 limpa antes da escrita).
- `grep -rn "F-P[0-9]" 02-reels-shorts/ docs/ 04-legendas/` -> tabela canônica em
  `midias-e-licencas.md:84-87` e `12-checklist-aprovacao-humana.md:41-43`.
- Leitura de `assets/provenance.json` (`fixes`, `sources`, `derived`) via Python.
- Inspeção visual do PNG derivado da cena 2 (asset versionado) para confirmar o que aparece
  no quadro.
- Extração estrutural de `index.html` (atributos `data-start`/`data-duration`), das 5 cenas
  (contagem de chamadas GSAP, `paused:true`, `__timelines`), dos 6 sidecars e do VideoRequest.

## 5. Escopo e proibições observadas

Nenhum render, nenhuma publicação, nenhum merge, nenhum PR, nenhum force-push, nenhuma
alteração em Salão02, em outras worktrees/branches ou nas PRs #51/#58/#59. Nenhum validador,
guardrail, allowlist ou teste foi enfraquecido. Nenhum arquivo do projeto foi criado fora de
`<RAIZ>`.
