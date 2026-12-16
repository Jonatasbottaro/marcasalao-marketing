# HF-FIRST-05H.1R — B49.2 zoom real do navegador (16/12/2026)

Base: `origin/main` @ `1978852c` (merge da PR #76) · Branch:
`fix/hf-first-05h1r-zoom-proof` · **zero renders** · **zero chamadas reais de IA** ·
nenhuma publicação, agendamento ou deploy.

## Resultado

**B49.2 = BLOCKED.** Nenhum mecanismo de zoom real de navegador é aplicável nesta
estação. A cobertura da matriz **não muda**: 137 PASS / 142 (96,5%). BLOCKED não
conta como aprovação; o critério deixou de ser "não exercitado" e passou a ter
causa medida e reproduzível.

Isto é bloqueio de ambiente, não defeito do Studio. Não houve reclassificação
para PASS e nenhuma emulação de viewport foi usada como substituto.

## Mecanismos testados e medidos

Cada tentativa foi medida por `window.devicePixelRatio` e `window.innerWidth`.
Zoom de página real exige que o dpr suba **e** o viewport CSS encolha na mesma
proporção; viewport emulado sozinho não conta, conforme a 05H.1R.

| Mecanismo | Resultado medido | Veredito |
|---|---|---|
| Chromium `--force-device-scale-factor` sob Playwright | dpr 1,0 em 100/125/150/175/200%; `innerWidth` 1280 fixo | não aplica: o Playwright fixa as métricas do dispositivo por CDP |
| Chromium Ctrl+Plus em headless | dpr 1,0 e `innerWidth` 1280 antes e depois de 3 acionamentos | não aplica: headless não tem camada de UI |
| Chromium `per_host_zoom_levels` no perfil + `connect_over_cdp` | dpr 1,0 e `innerWidth` 1424 em 100/150/200% | não aplica: a preferência é ignorada no primeiro arranque |
| Chromium `--force-device-scale-factor` fora do Playwright + CDP | dpr **1,5** e **2,0** corretos, `innerWidth` 1424 inalterado | escala de dispositivo (UI), **sem reflow de layout** — não é zoom de página |
| Chromium Ctrl+Plus via `SendInput` com foco forçado | foco confirmado (`match: true`), `SendInput` retorna **0**, nenhum caractere chega a um `<input>` focado | não aplica: injeção de entrada do sistema bloqueada nesta sessão |
| Firefox `layout.css.devPixelsPerPx` | `BrowserType.launch` falha (exit 1) e depois `Timeout 180000ms` | não aplica: Firefox não inicia nesta estação |
| WebKit | inicia, sem knob de zoom de página | não aplica |

A prova de que a entrada está bloqueada é direta: `SendInput` devolve 0 e o texto
enviado a um campo focado não aparece. Sem entrada de sistema não há acelerador
de zoom; sem acelerador, o zoom real do Chrome não é acionável por automação.

## Gate permanente

`tools/ci_studio_hf05h1_zoom_proof.py` transforma a lacuna em gate reproduzível:

- tenta os três mecanismos e **só prossegue** se a medição confirmar o zoom;
- com zoom aplicado, varre os modos do Studio (home, conexões, comparação, saúde)
  em 100–200% e exige overflow horizontal 0;
- sem zoom aplicável, grava `status: BLOCKED` com a causa medida e sai com
  **código 2** — nunca 0;
- saída em `.workspace/logs/hf05h1/zoom-proof.json` (local, não versionada).

Execução desta rodada (contra o checkout principal construído, via
`ZOOM_PROOF_ROOT`, porque a worktree não tem `platform/dist` nem `node_modules`):

```
python tools/ci_studio_hf05h1_zoom_proof.py
exit=2
[mecanismo] chromium Ctrl+Plus (SendInput): aplicado=False motivo=SendInput retornou 0 e o zoom nao mudou: injecao de entrada do sistema bloqueada nesta sessao
[mecanismo] chromium --force-device-scale-factor: aplicado=False motivo=Playwright fixa as metricas do dispositivo por CDP; o fator de escala nao altera dpr nem viewport CSS
[mecanismo] firefox layout.css.devPixelsPerPx: aplicado=False motivo=Firefox nao inicia nesta estacao: TimeoutError
[B49.2] BLOCKED: nenhum mecanismo de zoom real aplicavel nesta estacao
```

## O que destrava B49.2

1. Sessão desktop interativa com injeção de entrada permitida (o `SendInput`
   precisa retornar 1), ou
2. Firefox funcional nesta estação, ou
3. decisão explícita do titular aceitando a transformação de métricas
   equivalente ao zoom (viewport CSS dividido e dpr multiplicado pelo mesmo
   fator) como evidência de B49.2 — hoje isso é recusado pela própria 05H.1R.

Nenhuma dessas três condições foi satisfeita nesta rodada, e nenhuma foi
contornada por conta própria.

## Handoff

- Worktree: `.workspace/worktrees/hf05h1zoom` (branch `fix/hf-first-05h1r-zoom-proof`).
- Evidências brutas das sondas: `.workspace/tmp/hf05h1zoom/` (local, descartável).
- Sem push, sem PR, sem merge nesta etapa.
