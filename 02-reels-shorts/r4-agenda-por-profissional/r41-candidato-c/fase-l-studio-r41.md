# R4.1 — Fase L: Trabalho R4.1 no Video Studio

Data: 06/12/2026. Worktree `.workspace/worktrees/r41`, servidor `python tools/video_studio.py --port 8795 --root .` (esta worktree; `.workspace/studio/works/r41-candidato-c/`). O trabalho original da R4 (`r4-agenda-por-profissional`, na worktree r4) **não foi aberto nem alterado** — cada worktree tem seu próprio `.workspace/studio/`.

## Criação e associação

- Trabalho **`r41-candidato-c`** ("R4.1 Candidato C - Motion Comercial"), criado por `POST /api/works/create` com `videoRequestPath` apontando ao pedido versionado `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/pedido-r41-candidato-c.video-request.json` (semeadura API-only; a UI não expõe esse campo).
- `work.json`: `renderer: {adapter: hyperframes, mode: native, nativeProject: renderers/hyperframes/compositions/marca-salao/r41-candidato-c}`, `captionsMode: clean` (MKT-VIDEO-002), `tenantId: marca-salao`, `autoPublish: false`.
- Reabertura confirmada: `GET /api/works/open?id=r41-candidato-c` → draft com 5 cenas (4/6/5/6/4 s, soma 25 s), `motionIntent none` em todas, 6 mídias copiadas para `media/` do trabalho (byte-idênticas às do projeto nativo, SHA-256 conferido), narração nova já no draft, `hyperframesReady: true`.
- Pedido original e projeto nativo versionados intocados; o trabalho Studio referencia, não substitui.

## Classificação das etapas (Studio / Skill / Código-CLI)

| # | Etapa | Usada nesta fase | Justificativa |
| --- | --- | --- | --- |
| 1 | Diagnóstico de ambiente | Código-CLI (`video_studio.py --check --json`) | Contrato do runbook §2; retorna `ready:true` item a item, sem UI |
| 2 | Build da platform | Código-CLI (`npm ci && npm run build` em `platform/`) | Build não é versionado; obrigatório por worktree (memória/limitação conhecida) |
| 3 | Iniciar servidor | Código-CLI (`video_studio.py --port 8795 --root .`) | Servidor é processo local; painel (Studio) fica para revisão humana |
| 4 | Criar trabalho R4.1 | Código-CLI/API (`POST /api/works/create`) | Semeadura por VideoRequest versionado é API-only (anexo 14 da R4, §3.3) |
| 5 | Modo nativo + clean | Código-CLI/API (campos `renderer`/`captionsMode`) | UI não expõe `nativeProject`; default da API seria `burned` (anexo 14, §3.4) |
| 6 | Reabertura/estado | Código-CLI/API (`GET /api/works/open`) | Verificação determinística; equivalente ao "Reabrir" da UI |
| 7 | Gates de composição | Skill/Código-CLI (hf-project.sh lint/check; validate-brand.py) | Já executados nas Fases F/K; o Studio roda os mesmos gates no export |
| 8 | Export pelo motor HyperFrames | Fase M (próxima) | `POST /api/export` com `workId` + `captionsMode: clean`; render local gratuito, sandbox ligado |

Não foi usada nenhuma API externa ou serviço pago; nada é publicado ou agendado (`autoPublish: false`).

## Estado deixado

- Servidor do Studio ativo nesta estação (porta 8795, esta worktree) para a Fase M e revisão do titular no painel `http://127.0.0.1:8795/`.
- Trabalho salvo e reabrível; `.workspace/studio/` é local por desenho (não sincroniza por Git) — o versionado (pedido, composição, sidecars, roteiro) está na árvore Git.
