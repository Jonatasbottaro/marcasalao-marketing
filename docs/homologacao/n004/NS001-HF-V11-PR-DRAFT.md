# Draft PR — NS-001 HF v1.1 (refinamento visual nativo)

Corpo pronto para abrir a PR quando houver credencial de `gh` nesta estação.
**Não abrir contra `main`.** Base: `codex/hf006-hyperframes-production-consolidation` (PR #47).
Head: `codex/ns001-hf-v11-visual-refinement`. Marcar como **Draft**. Sem merge.

---

## Título

`feat(ns001): HF v1.1 — refinamento visual nativo (hierarquia, evidência, endcard)`

## Base e dependência

- Base: `codex/hf006-hyperframes-production-consolidation` @ `68761d8` (PR #47, Trilha B).
- Branch rebaseada sobre o tip atual da base, que já contém `58b3baf` e o fix `b92c6e1` de bytes
  canônicos do vendor.
- Depende da Trilha B: sem ela, a allowlist nativa e o pedido de produção não têm o runtime esperado.
- PRs #46 e #47 não são alteradas por esta branch.

## O que muda

- Nova composição `renderers/hyperframes/compositions/marca-salao/ns001-hf-v11/` (4 cenas, 22 s,
  1080×1920, 30 fps, zero áudio), derivada da HF v1 sem alterar motor, contratos ou arquitetura.
- Painel-superfície de 940 px como janela da captura real nas cenas 1–3; rolagem real da agenda;
  comparação simultânea dos dois status; dois enquadramentos do filtro com derivado LANCZOS 2,2×;
  CTA mais próximo do monograma.
- Novo pedido `tools/produce/examples/marca-salao-ns-001-hf-v11.video-request.json`
  (`autoPublish: false`, `allowSyntheticMedia: false`).
- `tenants/marca-salao/guardrails.json`: um hash novo na allowlist (`58e39301…`), sem remover os
  anteriores.
- `.gitattributes`: regra `-text` para `ns001-hf-v11/vendor/*.js` e blob com os bytes revisados, para
  o hash nativo não mudar entre estações (mesmo defeito ACH-01 corrigido em `b92c6e1` na HF v1).
- **Cena 3:** o ajuste do painel parcialmente vazio foi **adiado para a v1.2** por decisão do titular
  em 02/12/2026 — não faz parte desta PR.

## Evidência

- Master: SHA-256 `74176ab1e700e511cc57b0fba380700d5ed46980243121c964b8bfd9d230b4c9` (959.411 bytes),
  H.264/yuv420p, 1080×1920, 30 fps, 22,000 s, 660 quadros, **0 faixas de áudio**.
- Baseline v1 preservada e reproduzida: `ba79633b…dee6`.
- `hyperframes check`: 0 erros, 1 aviso de lint, 3 avisos de safe zone TikTok (peça entregue para
  Reels), 9/9 contrastes WCAG AA, `film_silent` esperado.
- Testes: `security.test.mjs` 18/18; `network-guard.test.mjs` 5/5; `adapter-smoke.sh` PASS;
  `test_tenant_contracts.py` 10/10; `test_produce_video.py` 21 pass e 4 falhas de ambiente no
  checkout local (fluxos Multitrack/exportação, sem caminho da NS-001) — ver relatório §13.
- CI (head `79fe146`): 6/6 checks verdes em ubuntu e windows, incluindo `test_tenant_contracts` e
  a suíte Python com render obrigatório, em que as 4 falhas locais não se reproduzem.
- Determinismo: conteúdo determinístico (hashes de snapshot idênticos); container não bit a bit nesta
  estação — investigação e números no relatório §11. **Não há alegação de igualdade binária.**

## Fora de escopo

Sem merge, sem publicação, sem agendamento, sem Postiz, sem alteração de motor/contratos, sem
mudança de roteiro ou de claims.

## Checklist

- [x] Composição produzida pelo HyperFrames e empacotada com manifesto de entrega
- [x] Master sem áudio e sem legenda queimada; narração separada em TXT
- [x] `hyperframes check` sem erros
- [x] Allowlist nativa atualizada e guardrails intactos
- [x] Baseline v1 preservada
- [x] Comparação antes/depois e galeria local
- [x] Revisão editorial do titular (aprovada em 02/12/2026; cena 3 fica para a v1.2)
- [ ] Verificação de determinismo em CI limpa

## Relatório

`docs/homologacao/n004/NS001-HF-V11-REVISAO-VISUAL.md`
